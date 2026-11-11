# Week 2, Day 3: JSON Deep Dive

**Goal**: Handle complex JSON structures and prepare for API work.

---

## The Concept (5 min)

JSON maps directly to Python types:

| JSON | Python |
|------|--------|
| object `{}` | dict |
| array `[]` | list |
| string `"text"` | str |
| number `42` | int |
| number `3.14` | float |
| true/false | True/False |
| null | None |

```python
import json

# Python to JSON string
data = {"name": "test", "values": [1, 2, 3]}
json_string = json.dumps(data)           # '{"name": "test", "values": [1, 2, 3]}'
json_pretty = json.dumps(data, indent=2) # Pretty printed

# JSON string to Python
parsed = json.loads(json_string)         # Back to dict

# File operations
with open("data.json", "w") as f:
    json.dump(data, f)                   # Write to file

with open("data.json", "r") as f:
    loaded = json.load(f)                # Read from file
```

---

## Handling Complex Structures

```python
# Nested API response example
api_response = {
    "status": "success",
    "data": {
        "users": [
            {"id": 1, "name": "Alice", "roles": ["admin", "user"]},
            {"id": 2, "name": "Bob", "roles": ["user"]}
        ],
        "pagination": {
            "page": 1,
            "total_pages": 5,
            "per_page": 10
        }
    },
    "metadata": {
        "request_id": "abc123",
        "timestamp": "2025-12-22T10:30:00Z"
    }
}

# Navigate nested structure
users = api_response["data"]["users"]
first_user = users[0]["name"]
total_pages = api_response["data"]["pagination"]["total_pages"]

# Safe navigation
def safe_get(data, *keys, default=None):
    """Navigate nested structure safely."""
    for key in keys:
        if isinstance(data, dict):
            data = data.get(key)
        elif isinstance(data, list) and isinstance(key, int):
            data = data[key] if 0 <= key < len(data) else None
        else:
            return default
        if data is None:
            return default
    return data

# Usage
user_name = safe_get(api_response, "data", "users", 0, "name")
missing = safe_get(api_response, "data", "missing", "key", default="N/A")
```

---

## Custom Serialization

Some Python types don't serialize to JSON directly:

```python
import json
from datetime import datetime, date
from pathlib import Path

# This fails
data = {
    "timestamp": datetime.now(),
    "path": Path("/home/user"),
    "data": {1, 2, 3}  # set
}
# json.dumps(data)  # TypeError: Object of type datetime is not JSON serializable

# Solution 1: Custom encoder
class CustomEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, datetime):
            return obj.isoformat()
        if isinstance(obj, date):
            return obj.isoformat()
        if isinstance(obj, Path):
            return str(obj)
        if isinstance(obj, set):
            return list(obj)
        return super().default(obj)

json_string = json.dumps(data, cls=CustomEncoder)

# Solution 2: Conversion function
def make_serializable(obj):
    """Convert object to JSON-serializable form."""
    if isinstance(obj, dict):
        return {k: make_serializable(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [make_serializable(item) for item in obj]
    if isinstance(obj, (datetime, date)):
        return obj.isoformat()
    if isinstance(obj, Path):
        return str(obj)
    if isinstance(obj, set):
        return list(obj)
    return obj

serializable = make_serializable(data)
json_string = json.dumps(serializable)
```

---

## Exercise 1: JSON Parser Utility

Create `week-2/project/json_utils.py`:

```python
"""
JSON Utilities
Tools for working with complex JSON structures
"""
import json
from datetime import datetime
from pathlib import Path

def safe_get(data, *keys, default=None):
    """
    Safely navigate nested JSON structures.
    
    Args:
        data: Dictionary or list to navigate
        *keys: Sequence of keys/indices
        default: Value to return if path doesn't exist
        
    Returns:
        Value at path or default
    """
    for key in keys:
        if isinstance(data, dict):
            data = data.get(key)
        elif isinstance(data, list) and isinstance(key, int):
            data = data[key] if 0 <= key < len(data) else None
        else:
            return default
        if data is None:
            return default
    return data

def safe_set(data, value, *keys):
    """
    Safely set a value in nested structure, creating intermediate dicts.
    
    Args:
        data: Dictionary to modify
        value: Value to set
        *keys: Path to the value
        
    Returns:
        Modified data
    """
    current = data
    for key in keys[:-1]:
        if key not in current:
            current[key] = {}
        current = current[key]
    current[keys[-1]] = value
    return data

def flatten_json(data, prefix="", separator="."):
    """
    Flatten nested JSON to single-level dict with dot notation keys.
    
    Args:
        data: Nested dictionary
        prefix: Current key prefix
        separator: Key separator
        
    Returns:
        Flattened dictionary
    """
    items = {}
    
    if isinstance(data, dict):
        for key, value in data.items():
            new_key = f"{prefix}{separator}{key}" if prefix else key
            items.update(flatten_json(value, new_key, separator))
    elif isinstance(data, list):
        for i, value in enumerate(data):
            new_key = f"{prefix}{separator}{i}" if prefix else str(i)
            items.update(flatten_json(value, new_key, separator))
    else:
        items[prefix] = data
    
    return items

def unflatten_json(data, separator="."):
    """
    Unflatten dot-notation dict back to nested structure.
    
    Args:
        data: Flattened dictionary
        separator: Key separator
        
    Returns:
        Nested dictionary
    """
    result = {}
    
    for key, value in data.items():
        parts = key.split(separator)
        current = result
        
        for part in parts[:-1]:
            if part not in current:
                current[part] = {}
            current = current[part]
        
        current[parts[-1]] = value
    
    return result

def diff_json(old, new, path=""):
    """
    Find differences between two JSON structures.
    
    Returns:
        List of (path, old_value, new_value) tuples
    """
    diffs = []
    
    if type(old) != type(new):
        diffs.append((path or "root", old, new))
        return diffs
    
    if isinstance(old, dict):
        all_keys = set(old.keys()) | set(new.keys())
        for key in all_keys:
            new_path = f"{path}.{key}" if path else key
            if key not in old:
                diffs.append((new_path, "<missing>", new[key]))
            elif key not in new:
                diffs.append((new_path, old[key], "<removed>"))
            else:
                diffs.extend(diff_json(old[key], new[key], new_path))
    
    elif isinstance(old, list):
        max_len = max(len(old), len(new))
        for i in range(max_len):
            new_path = f"{path}[{i}]"
            if i >= len(old):
                diffs.append((new_path, "<missing>", new[i]))
            elif i >= len(new):
                diffs.append((new_path, old[i], "<removed>"))
            else:
                diffs.extend(diff_json(old[i], new[i], new_path))
    
    elif old != new:
        diffs.append((path, old, new))
    
    return diffs

def pretty_print(data, indent=2):
    """Print JSON with nice formatting."""
    print(json.dumps(data, indent=indent, default=str))


# Test the utilities
if __name__ == "__main__":
    # Sample nested data
    data = {
        "user": {
            "id": 123,
            "profile": {
                "name": "Alice",
                "email": "alice@example.com"
            },
            "settings": {
                "theme": "dark",
                "notifications": True
            }
        },
        "items": [
            {"id": 1, "name": "Item 1"},
            {"id": 2, "name": "Item 2"}
        ]
    }
    
    print("=== JSON Utilities Test ===\n")
    
    # Safe get
    print("Safe get:")
    print(f"  user.profile.name: {safe_get(data, 'user', 'profile', 'name')}")
    print(f"  items[0].name: {safe_get(data, 'items', 0, 'name')}")
    print(f"  missing.path: {safe_get(data, 'missing', 'path', default='N/A')}")
    
    # Flatten
    print("\nFlattened:")
    flat = flatten_json(data)
    for key, value in flat.items():
        print(f"  {key}: {value}")
    
    # Diff
    print("\nDiff test:")
    modified = {
        "user": {
            "id": 123,
            "profile": {
                "name": "Alice Smith",  # Changed
                "email": "alice@example.com"
            },
            "settings": {
                "theme": "light",  # Changed
                "notifications": True,
                "language": "en"  # Added
            }
        },
        "items": [
            {"id": 1, "name": "Item 1"},
            {"id": 2, "name": "Item 2 Updated"}  # Changed
        ]
    }
    
    diffs = diff_json(data, modified)
    for path, old_val, new_val in diffs:
        print(f"  {path}: {old_val} -> {new_val}")
```

---

## Exercise 2: API Response Handler

Create `week-2/project/api_response.py`:

```python
"""
API Response Handler
Parse and work with typical API response structures
"""
import json
from datetime import datetime

class APIResponse:
    """Wrapper for API response data with convenient access methods."""
    
    def __init__(self, raw_response):
        """
        Initialize from raw response (dict or JSON string).
        
        Args:
            raw_response: Dict or JSON string
        """
        if isinstance(raw_response, str):
            self._data = json.loads(raw_response)
        else:
            self._data = raw_response
        
        self._parsed_at = datetime.now()
    
    @property
    def success(self):
        """Check if response indicates success."""
        # Common patterns
        if "status" in self._data:
            return self._data["status"] in ["success", "ok", 200]
        if "success" in self._data:
            return self._data["success"] is True
        if "error" in self._data:
            return False
        return True
    
    @property
    def data(self):
        """Get the main data payload."""
        # Common patterns
        for key in ["data", "result", "results", "payload", "body"]:
            if key in self._data:
                return self._data[key]
        return self._data
    
    @property
    def error(self):
        """Get error information if present."""
        for key in ["error", "errors", "message", "error_message"]:
            if key in self._data:
                return self._data[key]
        return None
    
    @property
    def metadata(self):
        """Get metadata if present."""
        for key in ["metadata", "meta", "_meta"]:
            if key in self._data:
                return self._data[key]
        return {}
    
    def get(self, *keys, default=None):
        """Safely get nested value from data."""
        value = self._data
        for key in keys:
            if isinstance(value, dict):
                value = value.get(key)
            elif isinstance(value, list) and isinstance(key, int):
                value = value[key] if 0 <= key < len(value) else None
            else:
                return default
            if value is None:
                return default
        return value
    
    def items(self, key=None):
        """
        Get items from response (handles pagination patterns).
        
        Args:
            key: Specific key to get items from
            
        Returns:
            List of items
        """
        data = self.data
        
        if key:
            data = data.get(key, []) if isinstance(data, dict) else []
        
        if isinstance(data, list):
            return data
        
        # Common patterns for item lists
        for item_key in ["items", "records", "results", "entries", "rows"]:
            if isinstance(data, dict) and item_key in data:
                return data[item_key]
        
        return [data] if data else []
    
    def pagination(self):
        """Extract pagination info."""
        data = self._data
        
        # Look for pagination in common locations
        for key in ["pagination", "paging", "page_info", "meta"]:
            if key in data and isinstance(data[key], dict):
                return data[key]
        
        # Extract from top level
        pagination = {}
        for key in ["page", "total_pages", "per_page", "total", "count", 
                    "next", "previous", "has_more", "cursor"]:
            if key in data:
                pagination[key] = data[key]
        
        return pagination if pagination else None
    
    def to_dict(self):
        """Return raw data as dictionary."""
        return self._data.copy()
    
    def __repr__(self):
        status = "success" if self.success else "error"
        return f"APIResponse({status}, items={len(self.items())})"


# Test with sample responses
if __name__ == "__main__":
    print("=== API Response Handler Test ===\n")
    
    # Success response with pagination
    success_response = {
        "status": "success",
        "data": {
            "users": [
                {"id": 1, "name": "Alice", "email": "alice@example.com"},
                {"id": 2, "name": "Bob", "email": "bob@example.com"}
            ],
            "pagination": {
                "page": 1,
                "total_pages": 5,
                "per_page": 10,
                "total": 42
            }
        },
        "metadata": {
            "request_id": "req_123",
            "timestamp": "2025-12-22T10:30:00Z"
        }
    }
    
    resp = APIResponse(success_response)
    print(f"Response: {resp}")
    print(f"Success: {resp.success}")
    print(f"Users: {resp.items('users')}")
    print(f"Pagination: {resp.pagination()}")
    print(f"First user name: {resp.get('data', 'users', 0, 'name')}")
    
    # Error response
    print("\n--- Error Response ---")
    error_response = {
        "status": "error",
        "error": {
            "code": "INVALID_TOKEN",
            "message": "Authentication token has expired"
        }
    }
    
    resp = APIResponse(error_response)
    print(f"Response: {resp}")
    print(f"Success: {resp.success}")
    print(f"Error: {resp.error}")
    
    # JSON string input
    print("\n--- JSON String Input ---")
    json_string = '{"success": true, "result": {"count": 5}}'
    resp = APIResponse(json_string)
    print(f"Response: {resp}")
    print(f"Data: {resp.data}")
```

---

## Exercise 3: Update Config Manager with JSON Utils

Add to `week-2/project/config_manager.py`:

```python
# Add these methods to the ConfigManager class

def export_flat(self):
    """Export config as flattened dot-notation dict."""
    def flatten(data, prefix=""):
        items = {}
        if isinstance(data, dict):
            for key, value in data.items():
                new_key = f"{prefix}.{key}" if prefix else key
                items.update(flatten(value, new_key))
        else:
            items[prefix] = data
        return items
    
    return flatten(self._config)

def import_flat(self, flat_config):
    """Import from flattened dot-notation dict."""
    for key, value in flat_config.items():
        keys = key.split(".")
        self.set(value, *keys)

def diff(self, other_config):
    """
    Compare with another config and return differences.
    
    Args:
        other_config: Dict or ConfigManager to compare with
        
    Returns:
        List of (path, self_value, other_value) tuples
    """
    if isinstance(other_config, ConfigManager):
        other = other_config.to_dict()
    else:
        other = other_config
    
    self_flat = self.export_flat()
    
    def flatten(data, prefix=""):
        items = {}
        if isinstance(data, dict):
            for key, value in data.items():
                new_key = f"{prefix}.{key}" if prefix else key
                items.update(flatten(value, new_key))
        else:
            items[prefix] = data
        return items
    
    other_flat = flatten(other)
    
    diffs = []
    all_keys = set(self_flat.keys()) | set(other_flat.keys())
    
    for key in sorted(all_keys):
        self_val = self_flat.get(key, "<missing>")
        other_val = other_flat.get(key, "<missing>")
        if self_val != other_val:
            diffs.append((key, self_val, other_val))
    
    return diffs
```

---

## Key Takeaways

1. `json.dumps()` converts Python to JSON string, `json.loads()` reverses it
2. `json.dump()` writes to file, `json.load()` reads from file
3. Custom encoders handle non-standard types (datetime, Path, set)
4. Flattening nested JSON makes comparison and manipulation easier
5. API responses follow common patterns; wrapper classes simplify access
6. Always handle missing keys gracefully in nested structures

---

## Tomorrow's Preview

Day 4: Error handling. We'll make the config manager bulletproof with proper exception handling.

---

*Parse some real API responses. Try the GitHub API or any public API you use.*
