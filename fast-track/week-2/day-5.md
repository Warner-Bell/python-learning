# Week 2, Day 5: The Requests Library - Talking to APIs

**Goal**: Add remote config fetching and build an API client.

---

## The Concept (5 min)

The `requests` library is Python's standard for HTTP. Install it first:

```bash
pip install requests
```

**Basic usage**:
```python
import requests

# GET request
response = requests.get("https://api.example.com/data")
print(response.status_code)  # 200
print(response.json())       # Parse JSON response

# POST request
response = requests.post(
    "https://api.example.com/items",
    json={"name": "item", "value": 42}
)

# With headers
response = requests.get(
    "https://api.example.com/data",
    headers={"Authorization": "Bearer token123"}
)

# With query parameters
response = requests.get(
    "https://api.example.com/search",
    params={"q": "python", "limit": 10}
)
# Results in: https://api.example.com/search?q=python&limit=10
```

**Response object**:
```python
response.status_code    # HTTP status (200, 404, etc.)
response.ok             # True if status < 400
response.text           # Response body as string
response.json()         # Parse JSON (raises if invalid)
response.headers        # Response headers (dict-like)
response.url            # Final URL (after redirects)
response.elapsed        # Time taken
```

---

## Error Handling with Requests

```python
import requests
from requests.exceptions import (
    RequestException,      # Base exception
    ConnectionError,       # Network problem
    Timeout,              # Request timed out
    HTTPError,            # HTTP error status
)

try:
    response = requests.get(
        "https://api.example.com/data",
        timeout=10  # Always set a timeout!
    )
    response.raise_for_status()  # Raise HTTPError for 4xx/5xx
    data = response.json()
    
except ConnectionError:
    print("Network error - check your connection")
except Timeout:
    print("Request timed out")
except HTTPError as e:
    print(f"HTTP error: {e.response.status_code}")
except RequestException as e:
    print(f"Request failed: {e}")
```

---

## Exercise 1: Basic API Client

Create `week-2/project/api_client.py`:

```python
"""
Basic API Client
Demonstrates requests library usage
"""
import requests
from requests.exceptions import RequestException, Timeout, HTTPError

class APIClient:
    """Simple HTTP API client with error handling."""
    
    def __init__(self, base_url, timeout=30, headers=None):
        """
        Initialize API client.
        
        Args:
            base_url: Base URL for all requests
            timeout: Default timeout in seconds
            headers: Default headers for all requests
        """
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.headers = headers or {}
        self.session = requests.Session()
        self.session.headers.update(self.headers)
    
    def _make_request(self, method, endpoint, **kwargs):
        """
        Make HTTP request with error handling.
        
        Args:
            method: HTTP method (get, post, put, delete)
            endpoint: API endpoint (appended to base_url)
            **kwargs: Additional arguments for requests
            
        Returns:
            Response object
            
        Raises:
            Various request exceptions
        """
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        kwargs.setdefault("timeout", self.timeout)
        
        try:
            response = self.session.request(method, url, **kwargs)
            response.raise_for_status()
            return response
        except Timeout:
            raise TimeoutError(f"Request to {url} timed out after {kwargs['timeout']}s")
        except HTTPError as e:
            # Add more context to HTTP errors
            status = e.response.status_code
            try:
                error_body = e.response.json()
            except:
                error_body = e.response.text
            raise HTTPError(f"HTTP {status}: {error_body}") from e
    
    def get(self, endpoint, params=None, **kwargs):
        """GET request."""
        return self._make_request("get", endpoint, params=params, **kwargs)
    
    def post(self, endpoint, data=None, json=None, **kwargs):
        """POST request."""
        return self._make_request("post", endpoint, data=data, json=json, **kwargs)
    
    def put(self, endpoint, data=None, json=None, **kwargs):
        """PUT request."""
        return self._make_request("put", endpoint, data=data, json=json, **kwargs)
    
    def delete(self, endpoint, **kwargs):
        """DELETE request."""
        return self._make_request("delete", endpoint, **kwargs)
    
    def get_json(self, endpoint, params=None, **kwargs):
        """GET request, return parsed JSON."""
        response = self.get(endpoint, params=params, **kwargs)
        return response.json()
    
    def post_json(self, endpoint, data, **kwargs):
        """POST JSON data, return parsed JSON response."""
        response = self.post(endpoint, json=data, **kwargs)
        return response.json()


# Test with a public API
if __name__ == "__main__":
    print("=== API Client Test ===\n")
    
    # JSONPlaceholder is a free fake API for testing
    client = APIClient("https://jsonplaceholder.typicode.com")
    
    # GET request
    print("1. GET /posts/1:")
    try:
        post = client.get_json("/posts/1")
        print(f"   Title: {post['title'][:50]}...")
        print(f"   User ID: {post['userId']}")
    except Exception as e:
        print(f"   Error: {e}")
    
    # GET with params
    print("\n2. GET /posts with params:")
    try:
        posts = client.get_json("/posts", params={"userId": 1, "_limit": 3})
        print(f"   Found {len(posts)} posts")
        for post in posts:
            print(f"   - {post['title'][:40]}...")
    except Exception as e:
        print(f"   Error: {e}")
    
    # POST request
    print("\n3. POST /posts:")
    try:
        new_post = client.post_json("/posts", {
            "title": "Test Post",
            "body": "This is a test",
            "userId": 1
        })
        print(f"   Created post with ID: {new_post['id']}")
    except Exception as e:
        print(f"   Error: {e}")
    
    # Error handling
    print("\n4. GET /nonexistent (404 error):")
    try:
        client.get("/posts/99999999")
    except HTTPError as e:
        print(f"   Caught expected error: {e}")
    except Exception as e:
        print(f"   Error: {e}")
```

---

## Exercise 2: Remote Config Fetcher

Create `week-2/project/remote_config.py`:

```python
"""
Remote Config Fetcher
Fetch configuration from remote sources
"""
import requests
import json
from pathlib import Path
from datetime import datetime, timedelta

class RemoteConfigFetcher:
    """Fetch and cache configuration from remote URLs."""
    
    def __init__(self, cache_dir=None, cache_ttl_minutes=60):
        """
        Initialize fetcher.
        
        Args:
            cache_dir: Directory for caching configs
            cache_ttl_minutes: How long to cache configs
        """
        self.cache_dir = Path(cache_dir) if cache_dir else None
        self.cache_ttl = timedelta(minutes=cache_ttl_minutes)
        self.session = requests.Session()
        
        if self.cache_dir:
            self.cache_dir.mkdir(parents=True, exist_ok=True)
    
    def _get_cache_path(self, url):
        """Generate cache file path for a URL."""
        if not self.cache_dir:
            return None
        # Create safe filename from URL
        safe_name = url.replace("://", "_").replace("/", "_").replace("?", "_")
        return self.cache_dir / f"{safe_name}.json"
    
    def _is_cache_valid(self, cache_path):
        """Check if cache file exists and is not expired."""
        if not cache_path or not cache_path.exists():
            return False
        
        # Check modification time
        mtime = datetime.fromtimestamp(cache_path.stat().st_mtime)
        return datetime.now() - mtime < self.cache_ttl
    
    def _read_cache(self, cache_path):
        """Read config from cache."""
        try:
            with open(cache_path) as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return None
    
    def _write_cache(self, cache_path, data):
        """Write config to cache."""
        if cache_path:
            try:
                with open(cache_path, "w") as f:
                    json.dump(data, f, indent=2)
            except IOError:
                pass  # Cache write failure is not critical
    
    def fetch(self, url, headers=None, timeout=30, use_cache=True):
        """
        Fetch config from URL.
        
        Args:
            url: URL to fetch from
            headers: Optional headers
            timeout: Request timeout
            use_cache: Whether to use caching
            
        Returns:
            Parsed JSON config
            
        Raises:
            Various request exceptions
        """
        cache_path = self._get_cache_path(url)
        
        # Try cache first
        if use_cache and self._is_cache_valid(cache_path):
            cached = self._read_cache(cache_path)
            if cached is not None:
                return cached
        
        # Fetch from remote
        try:
            response = self.session.get(
                url,
                headers=headers,
                timeout=timeout
            )
            response.raise_for_status()
            data = response.json()
            
            # Update cache
            if use_cache:
                self._write_cache(cache_path, data)
            
            return data
            
        except requests.exceptions.RequestException as e:
            # Try stale cache as fallback
            if cache_path and cache_path.exists():
                cached = self._read_cache(cache_path)
                if cached is not None:
                    print(f"Warning: Using stale cache due to fetch error: {e}")
                    return cached
            raise
    
    def fetch_with_fallback(self, urls, **kwargs):
        """
        Try multiple URLs, return first successful result.
        
        Args:
            urls: List of URLs to try
            **kwargs: Arguments for fetch()
            
        Returns:
            Config from first successful URL
        """
        last_error = None
        
        for url in urls:
            try:
                return self.fetch(url, **kwargs)
            except Exception as e:
                last_error = e
                continue
        
        raise last_error or ValueError("No URLs provided")


# Test the fetcher
if __name__ == "__main__":
    from pathlib import Path
    
    print("=== Remote Config Fetcher Test ===\n")
    
    # Setup
    cache_dir = Path("week-2/project/test_files/cache")
    fetcher = RemoteConfigFetcher(cache_dir=cache_dir, cache_ttl_minutes=5)
    
    # Test with a public JSON endpoint
    test_url = "https://jsonplaceholder.typicode.com/users/1"
    
    print("1. First fetch (from network):")
    try:
        config = fetcher.fetch(test_url)
        print(f"   Name: {config['name']}")
        print(f"   Email: {config['email']}")
    except Exception as e:
        print(f"   Error: {e}")
    
    print("\n2. Second fetch (should use cache):")
    try:
        config = fetcher.fetch(test_url)
        print(f"   Name: {config['name']} (from cache)")
    except Exception as e:
        print(f"   Error: {e}")
    
    print("\n3. Fetch with cache disabled:")
    try:
        config = fetcher.fetch(test_url, use_cache=False)
        print(f"   Name: {config['name']} (fresh fetch)")
    except Exception as e:
        print(f"   Error: {e}")
    
    print("\n4. Fallback URLs:")
    try:
        config = fetcher.fetch_with_fallback([
            "https://invalid.example.com/config",  # Will fail
            test_url  # Will succeed
        ])
        print(f"   Got config from fallback: {config['name']}")
    except Exception as e:
        print(f"   Error: {e}")
```

---

## Exercise 3: Complete Config Manager with Remote Support

Update `week-2/project/config_manager.py` to add remote config support:

```python
# Add these imports at the top
import requests
from requests.exceptions import RequestException

# Add this method to the ConfigManager class

def load_remote(self, url, headers=None, timeout=30, merge=True):
    """
    Load configuration from a remote URL.
    
    Args:
        url: URL to fetch config from
        headers: Optional HTTP headers
        timeout: Request timeout in seconds
        merge: If True, merge with existing config; if False, replace
        
    Returns:
        True if successful
        
    Raises:
        ConfigError: If fetch fails
    """
    try:
        response = requests.get(url, headers=headers, timeout=timeout)
        response.raise_for_status()
        remote_config = response.json()
    except requests.exceptions.Timeout:
        raise ConfigError(f"Timeout fetching config from {url}")
    except requests.exceptions.ConnectionError:
        raise ConfigError(f"Connection error fetching config from {url}")
    except requests.exceptions.HTTPError as e:
        raise ConfigError(f"HTTP error fetching config: {e.response.status_code}")
    except ValueError:  # JSON decode error
        raise ConfigParseError(url, "Invalid JSON response")
    except RequestException as e:
        raise ConfigError(f"Failed to fetch config: {e}")
    
    if merge:
        self._deep_merge(self._config, remote_config)
    else:
        self._config = self._defaults.copy()
        self._deep_merge(self._config, remote_config)
    
    return True

def load_with_fallback(self, sources):
    """
    Load config from multiple sources with fallback.
    
    Args:
        sources: List of dicts with 'type' and source info
                 [{"type": "file", "path": "config.json"},
                  {"type": "url", "url": "https://..."},
                  {"type": "dict", "config": {...}}]
    
    Returns:
        True if any source succeeded
    """
    errors = []
    
    for source in sources:
        source_type = source.get("type")
        
        try:
            if source_type == "file":
                self.load(source["path"])
                return True
            elif source_type == "url":
                self.load_remote(
                    source["url"],
                    headers=source.get("headers"),
                    timeout=source.get("timeout", 30)
                )
                return True
            elif source_type == "dict":
                self._deep_merge(self._config, source["config"])
                return True
            else:
                errors.append(f"Unknown source type: {source_type}")
        except Exception as e:
            errors.append(f"{source_type}: {e}")
            continue
    
    # All sources failed
    raise ConfigError(
        "All config sources failed:\n" + 
        "\n".join(f"  - {e}" for e in errors)
    )
```

---

## Exercise 4: Weekend Integration Project

Create `week-2/project/config_tool.py` - a complete config management tool:

```python
"""
Config Tool v1.0
Complete configuration management with local and remote support
"""
import json
import argparse
from pathlib import Path
from datetime import datetime

# Import our modules
from config_manager import ConfigManager
from exceptions import ConfigError, ConfigNotFoundError, ConfigParseError
from remote_config import RemoteConfigFetcher

def main():
    parser = argparse.ArgumentParser(description="Configuration Management Tool")
    subparsers = parser.add_subparsers(dest="command", help="Commands")
    
    # Get command
    get_parser = subparsers.add_parser("get", help="Get a config value")
    get_parser.add_argument("key", help="Config key (dot notation)")
    get_parser.add_argument("-f", "--file", default="config.json", help="Config file")
    
    # Set command
    set_parser = subparsers.add_parser("set", help="Set a config value")
    set_parser.add_argument("key", help="Config key (dot notation)")
    set_parser.add_argument("value", help="Value to set")
    set_parser.add_argument("-f", "--file", default="config.json", help="Config file")
    
    # Show command
    show_parser = subparsers.add_parser("show", help="Show full config")
    show_parser.add_argument("-f", "--file", default="config.json", help="Config file")
    
    # Fetch command
    fetch_parser = subparsers.add_parser("fetch", help="Fetch remote config")
    fetch_parser.add_argument("url", help="URL to fetch from")
    fetch_parser.add_argument("-o", "--output", default="config.json", help="Output file")
    
    # Validate command
    validate_parser = subparsers.add_parser("validate", help="Validate config")
    validate_parser.add_argument("-f", "--file", default="config.json", help="Config file")
    validate_parser.add_argument("-s", "--schema", help="Schema file")
    
    args = parser.parse_args()
    
    try:
        if args.command == "get":
            config = ConfigManager(config_file=args.file)
            keys = args.key.split(".")
            value = config.get(*keys)
            if value is None:
                print(f"Key not found: {args.key}")
            else:
                print(json.dumps(value, indent=2) if isinstance(value, (dict, list)) else value)
        
        elif args.command == "set":
            config = ConfigManager(config_file=args.file)
            keys = args.key.split(".")
            # Try to parse value as JSON, fall back to string
            try:
                value = json.loads(args.value)
            except json.JSONDecodeError:
                value = args.value
            config.set(value, *keys)
            config.save()
            print(f"Set {args.key} = {value}")
        
        elif args.command == "show":
            config = ConfigManager(config_file=args.file)
            print(json.dumps(config.to_dict(), indent=2))
        
        elif args.command == "fetch":
            fetcher = RemoteConfigFetcher()
            data = fetcher.fetch(args.url, use_cache=False)
            Path(args.output).write_text(json.dumps(data, indent=2))
            print(f"Fetched config to {args.output}")
        
        elif args.command == "validate":
            config = ConfigManager(config_file=args.file)
            if args.schema:
                schema = json.loads(Path(args.schema).read_text())
                config.validate(schema)
            print("Config is valid")
        
        else:
            parser.print_help()
    
    except ConfigNotFoundError as e:
        print(f"Error: {e}")
        exit(1)
    except ConfigParseError as e:
        print(f"Error: {e}")
        exit(1)
    except ConfigError as e:
        print(f"Error: {e}")
        exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}")
        exit(1)

if __name__ == "__main__":
    main()
```

Usage:
```bash
# Show config
python config_tool.py show -f config.json

# Get a value
python config_tool.py get server.port -f config.json

# Set a value
python config_tool.py set server.port 9000 -f config.json

# Fetch remote config
python config_tool.py fetch https://example.com/config.json -o config.json
```

---

## Key Takeaways

1. Always set timeouts on requests
2. Use `response.raise_for_status()` to catch HTTP errors
3. Handle specific exceptions (Timeout, ConnectionError, HTTPError)
4. Cache remote configs to handle network failures
5. Provide fallback sources for critical configs
6. Sessions (`requests.Session()`) reuse connections efficiently

---

## Weekend Project Ideas

- Add authentication (API keys, OAuth tokens)
- Implement config diffing between local and remote
- Add config encryption for sensitive values
- Build a config watcher that polls for changes
- Add support for YAML configs (install `pyyaml`)

---

*You now have a production-ready config management system. Use it in your real projects.*
