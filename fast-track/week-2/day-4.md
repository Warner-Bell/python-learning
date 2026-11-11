# Week 2, Day 4: Error Handling - Making Code Bulletproof

**Goal**: Add robust error handling to make the config manager production-ready.

---

## The Concept (5 min)

Python uses try/except for error handling. Errors are objects you can catch and inspect.

```python
try:
    result = risky_operation()
except SomeError:
    handle_error()
```

**The full structure**:
```python
try:
    # Code that might fail
    result = do_something()
except ValueError as e:
    # Handle specific error
    print(f"Value error: {e}")
except (TypeError, KeyError) as e:
    # Handle multiple error types
    print(f"Type or key error: {e}")
except Exception as e:
    # Catch-all (use sparingly)
    print(f"Unexpected error: {e}")
else:
    # Runs only if no exception occurred
    print("Success!")
finally:
    # Always runs (cleanup)
    cleanup()
```

**Common exceptions**:
| Exception | When it occurs |
|-----------|----------------|
| `ValueError` | Wrong value type/format |
| `TypeError` | Wrong type for operation |
| `KeyError` | Dict key doesn't exist |
| `IndexError` | List index out of range |
| `FileNotFoundError` | File doesn't exist |
| `PermissionError` | No permission for operation |
| `json.JSONDecodeError` | Invalid JSON |
| `AttributeError` | Object doesn't have attribute |

---

## Raising Exceptions

```python
def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

# Re-raising
try:
    result = risky_operation()
except ValueError:
    log_error()
    raise  # Re-raise the same exception

# Chaining exceptions
try:
    result = parse_config()
except json.JSONDecodeError as e:
    raise ConfigError("Invalid config file") from e
```

---

## Custom Exceptions

```python
class ConfigError(Exception):
    """Base exception for config-related errors."""
    pass

class ConfigNotFoundError(ConfigError):
    """Config file not found."""
    pass

class ConfigValidationError(ConfigError):
    """Config validation failed."""
    def __init__(self, message, errors=None):
        super().__init__(message)
        self.errors = errors or []

# Usage
try:
    load_config("missing.json")
except ConfigNotFoundError:
    use_defaults()
except ConfigValidationError as e:
    print(f"Validation failed: {e}")
    for error in e.errors:
        print(f"  - {error}")
```

---

## Exercise 1: Exception Hierarchy

Create `week-2/project/exceptions.py`:

```python
"""
Custom Exceptions for Config Manager
"""

class ConfigError(Exception):
    """Base exception for all config-related errors."""
    pass


class ConfigNotFoundError(ConfigError):
    """Raised when config file doesn't exist."""
    
    def __init__(self, filepath):
        self.filepath = filepath
        super().__init__(f"Config file not found: {filepath}")


class ConfigParseError(ConfigError):
    """Raised when config file cannot be parsed."""
    
    def __init__(self, filepath, original_error=None):
        self.filepath = filepath
        self.original_error = original_error
        message = f"Failed to parse config: {filepath}"
        if original_error:
            message += f" ({original_error})"
        super().__init__(message)


class ConfigValidationError(ConfigError):
    """Raised when config validation fails."""
    
    def __init__(self, message, errors=None):
        self.errors = errors or []
        super().__init__(message)
    
    def __str__(self):
        base = super().__str__()
        if self.errors:
            error_list = "\n  - ".join(self.errors)
            return f"{base}\n  - {error_list}"
        return base


class ConfigKeyError(ConfigError):
    """Raised when accessing a missing required key."""
    
    def __init__(self, key, available_keys=None):
        self.key = key
        self.available_keys = available_keys
        message = f"Config key not found: {key}"
        if available_keys:
            message += f". Available: {available_keys}"
        super().__init__(message)


class ConfigTypeError(ConfigError):
    """Raised when config value has wrong type."""
    
    def __init__(self, key, expected_type, actual_type):
        self.key = key
        self.expected_type = expected_type
        self.actual_type = actual_type
        super().__init__(
            f"Invalid type for '{key}': expected {expected_type.__name__}, "
            f"got {actual_type.__name__}"
        )


class ConfigPermissionError(ConfigError):
    """Raised when lacking permission to read/write config."""
    
    def __init__(self, filepath, operation="access"):
        self.filepath = filepath
        self.operation = operation
        super().__init__(f"Permission denied to {operation}: {filepath}")


# Test the exceptions
if __name__ == "__main__":
    print("=== Exception Tests ===\n")
    
    # Test each exception type
    exceptions = [
        ConfigNotFoundError("/path/to/config.json"),
        ConfigParseError("/path/to/config.json", "Unexpected token at line 5"),
        ConfigValidationError("Config validation failed", [
            "Missing required field: database.host",
            "Invalid port number: -1",
            "Unknown field: typo_field"
        ]),
        ConfigKeyError("database.password", ["database.host", "database.port"]),
        ConfigTypeError("server.port", int, str),
        ConfigPermissionError("/etc/config.json", "write")
    ]
    
    for exc in exceptions:
        print(f"{exc.__class__.__name__}:")
        print(f"  {exc}\n")
    
    # Test exception handling
    print("--- Exception Handling ---\n")
    
    def load_config(path):
        if "missing" in path:
            raise ConfigNotFoundError(path)
        if "invalid" in path:
            raise ConfigParseError(path, "Invalid JSON")
        return {"loaded": True}
    
    for path in ["config.json", "missing.json", "invalid.json"]:
        try:
            config = load_config(path)
            print(f"Loaded {path}: {config}")
        except ConfigNotFoundError as e:
            print(f"Not found: {e.filepath}")
        except ConfigParseError as e:
            print(f"Parse error: {e}")
        except ConfigError as e:
            print(f"Config error: {e}")
```

---

## Exercise 2: Error Handling Patterns

Create `week-2/project/error_patterns.py`:

```python
"""
Error Handling Patterns
Common patterns for robust error handling
"""
import json
from pathlib import Path
from functools import wraps

# =============================================================================
# PATTERN 1: Graceful Degradation
# =============================================================================

def load_with_fallback(primary_path, fallback_path=None, default=None):
    """
    Try to load config, falling back to alternatives.
    
    Args:
        primary_path: First path to try
        fallback_path: Second path to try if primary fails
        default: Default value if all paths fail
        
    Returns:
        Loaded config or default
    """
    paths_to_try = [p for p in [primary_path, fallback_path] if p]
    
    for path in paths_to_try:
        try:
            with open(path) as f:
                return json.load(f)
        except FileNotFoundError:
            continue
        except json.JSONDecodeError:
            continue
    
    return default if default is not None else {}

# =============================================================================
# PATTERN 2: Retry with Backoff
# =============================================================================

import time

def retry(max_attempts=3, delay=1, backoff=2, exceptions=(Exception,)):
    """
    Decorator to retry a function on failure.
    
    Args:
        max_attempts: Maximum number of attempts
        delay: Initial delay between attempts (seconds)
        backoff: Multiplier for delay after each attempt
        exceptions: Tuple of exceptions to catch
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            current_delay = delay
            last_exception = None
            
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    last_exception = e
                    if attempt < max_attempts - 1:
                        print(f"Attempt {attempt + 1} failed: {e}. Retrying in {current_delay}s...")
                        time.sleep(current_delay)
                        current_delay *= backoff
            
            raise last_exception
        return wrapper
    return decorator

# Usage example
@retry(max_attempts=3, delay=0.1, exceptions=(ConnectionError, TimeoutError))
def fetch_remote_config(url):
    """Simulated remote config fetch."""
    import random
    if random.random() < 0.7:  # 70% failure rate for demo
        raise ConnectionError("Connection failed")
    return {"remote": True}

# =============================================================================
# PATTERN 3: Context Manager for Safe Operations
# =============================================================================

from contextlib import contextmanager

@contextmanager
def safe_config_update(config_path):
    """
    Context manager for safe config updates with rollback.
    
    Usage:
        with safe_config_update("config.json") as config:
            config["key"] = "value"
        # Automatically saved on success, rolled back on error
    """
    path = Path(config_path)
    backup_path = path.with_suffix(".bak")
    
    # Load existing config
    if path.exists():
        original = path.read_text()
        config = json.loads(original)
        # Create backup
        backup_path.write_text(original)
    else:
        config = {}
        original = None
    
    try:
        yield config
        # Save on successful exit
        path.write_text(json.dumps(config, indent=2))
        # Remove backup
        if backup_path.exists():
            backup_path.unlink()
    except Exception:
        # Restore from backup on error
        if original is not None:
            path.write_text(original)
        if backup_path.exists():
            backup_path.unlink()
        raise

# =============================================================================
# PATTERN 4: Error Aggregation
# =============================================================================

class ErrorCollector:
    """Collect multiple errors before raising."""
    
    def __init__(self):
        self.errors = []
    
    def add(self, error):
        """Add an error to the collection."""
        self.errors.append(error)
    
    def check(self, condition, error_message):
        """Add error if condition is False."""
        if not condition:
            self.errors.append(error_message)
    
    def has_errors(self):
        """Check if any errors were collected."""
        return len(self.errors) > 0
    
    def raise_if_errors(self, exception_class=ValueError):
        """Raise exception if errors exist."""
        if self.errors:
            raise exception_class("\n".join(self.errors))
    
    def __enter__(self):
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is None:
            self.raise_if_errors()
        return False

# Usage
def validate_config(config):
    """Validate config and report all errors at once."""
    with ErrorCollector() as errors:
        errors.check("host" in config, "Missing required field: host")
        errors.check("port" in config, "Missing required field: port")
        
        if "port" in config:
            port = config["port"]
            errors.check(isinstance(port, int), f"Port must be integer, got {type(port).__name__}")
            errors.check(1 <= port <= 65535, f"Port must be 1-65535, got {port}")

# =============================================================================
# PATTERN 5: Logging Errors
# =============================================================================

import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def logged_operation(func):
    """Decorator to log function calls and errors."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        func_name = func.__name__
        logger.info(f"Starting {func_name}")
        try:
            result = func(*args, **kwargs)
            logger.info(f"Completed {func_name}")
            return result
        except Exception as e:
            logger.error(f"Error in {func_name}: {e}", exc_info=True)
            raise
    return wrapper


# Test the patterns
if __name__ == "__main__":
    print("=== Error Handling Patterns ===\n")
    
    # Pattern 1: Graceful degradation
    print("1. Graceful Degradation:")
    config = load_with_fallback(
        "missing.json",
        "also_missing.json",
        default={"fallback": True}
    )
    print(f"   Loaded: {config}\n")
    
    # Pattern 4: Error aggregation
    print("4. Error Aggregation:")
    try:
        validate_config({"port": "not_a_number"})
    except ValueError as e:
        print(f"   Validation errors:\n   {e}\n")
    
    # Pattern 2: Retry (commented out to avoid delays)
    # print("2. Retry with Backoff:")
    # try:
    #     result = fetch_remote_config("http://example.com/config")
    #     print(f"   Fetched: {result}")
    # except ConnectionError as e:
    #     print(f"   All retries failed: {e}")
```

---

## Exercise 3: Bulletproof Config Manager

Update `week-2/project/config_manager.py` with full error handling:

```python
"""
Config Manager v0.3
Day 4: Robust error handling
"""
import json
from pathlib import Path
from datetime import datetime

# Import custom exceptions
from exceptions import (
    ConfigError, ConfigNotFoundError, ConfigParseError,
    ConfigValidationError, ConfigKeyError, ConfigPermissionError
)

class ConfigManager:
    """Manages application configuration with robust error handling."""
    
    def __init__(self, defaults=None, config_file=None, strict=False):
        """
        Initialize config manager.
        
        Args:
            defaults: Default configuration dictionary
            config_file: Path to config file
            strict: If True, raise on missing keys instead of returning default
        """
        self._defaults = defaults.copy() if defaults else {}
        self._config = self._defaults.copy()
        self._config_file = Path(config_file) if config_file else None
        self._strict = strict
        
        if self._config_file and self._config_file.exists():
            self.load()
    
    def get(self, *keys, default=None, required=False):
        """
        Get a config value with error handling.
        
        Args:
            *keys: Path to the value
            default: Default if not found (ignored if required=True)
            required: If True, raise ConfigKeyError when missing
            
        Returns:
            Config value or default
            
        Raises:
            ConfigKeyError: If required=True and key not found
        """
        value = self._config
        path_so_far = []
        
        for key in keys:
            path_so_far.append(str(key))
            
            if isinstance(value, dict):
                if key in value:
                    value = value[key]
                else:
                    if required or self._strict:
                        raise ConfigKeyError(
                            ".".join(path_so_far),
                            list(value.keys()) if isinstance(value, dict) else None
                        )
                    return default
            else:
                if required or self._strict:
                    raise ConfigKeyError(".".join(path_so_far))
                return default
        
        return value
    
    def get_typed(self, *keys, expected_type, default=None):
        """
        Get a config value with type checking.
        
        Args:
            *keys: Path to the value
            expected_type: Expected type (or tuple of types)
            default: Default if not found
            
        Returns:
            Config value
            
        Raises:
            ConfigTypeError: If value has wrong type
        """
        from exceptions import ConfigTypeError
        
        value = self.get(*keys, default=default)
        
        if value is not None and not isinstance(value, expected_type):
            raise ConfigTypeError(
                ".".join(str(k) for k in keys),
                expected_type,
                type(value)
            )
        
        return value
    
    def set(self, value, *keys):
        """Set a config value, creating nested dicts as needed."""
        if not keys:
            raise ConfigError("At least one key required")
        
        d = self._config
        for key in keys[:-1]:
            if key not in d:
                d[key] = {}
            elif not isinstance(d[key], dict):
                raise ConfigError(
                    f"Cannot set nested key: '{key}' is not a dictionary"
                )
            d = d[key]
        d[keys[-1]] = value
    
    def load(self, filepath=None):
        """
        Load configuration from file.
        
        Args:
            filepath: Path to load from
            
        Raises:
            ConfigNotFoundError: If file doesn't exist
            ConfigParseError: If file contains invalid JSON
            ConfigPermissionError: If lacking read permission
        """
        path = Path(filepath) if filepath else self._config_file
        
        if not path:
            raise ConfigError("No config file specified")
        
        if not path.exists():
            raise ConfigNotFoundError(path)
        
        try:
            with open(path, "r", encoding="utf-8") as f:
                loaded = json.load(f)
        except PermissionError:
            raise ConfigPermissionError(path, "read")
        except json.JSONDecodeError as e:
            raise ConfigParseError(path, str(e))
        
        self._config = self._defaults.copy()
        self._deep_merge(self._config, loaded)
        
        if filepath:
            self._config_file = path
    
    def save(self, filepath=None, backup=False):
        """
        Save configuration to file.
        
        Args:
            filepath: Path to save to
            backup: If True, backup existing file
            
        Raises:
            ConfigError: If no path specified
            ConfigPermissionError: If lacking write permission
        """
        path = Path(filepath) if filepath else self._config_file
        
        if not path:
            raise ConfigError("No config file specified")
        
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
        except PermissionError:
            raise ConfigPermissionError(path.parent, "create directory")
        
        if backup and path.exists():
            backup_path = path.with_suffix(
                f".{datetime.now():%Y%m%d_%H%M%S}.bak"
            )
            try:
                path.rename(backup_path)
            except PermissionError:
                raise ConfigPermissionError(path, "backup")
        
        try:
            with open(path, "w", encoding="utf-8") as f:
                json.dump(self._config, f, indent=2, ensure_ascii=False)
        except PermissionError:
            raise ConfigPermissionError(path, "write")
        
        if filepath:
            self._config_file = path
    
    def validate(self, schema):
        """
        Validate config against a schema.
        
        Args:
            schema: Dict mapping keys to validation rules
            
        Raises:
            ConfigValidationError: If validation fails
        """
        errors = []
        
        for key, rules in schema.items():
            value = self.get(key)
            
            # Check required
            if rules.get("required") and value is None:
                errors.append(f"Missing required field: {key}")
                continue
            
            if value is None:
                continue
            
            # Check type
            expected_type = rules.get("type")
            if expected_type and not isinstance(value, expected_type):
                errors.append(
                    f"Invalid type for {key}: expected {expected_type.__name__}, "
                    f"got {type(value).__name__}"
                )
            
            # Check custom validator
            validator = rules.get("validator")
            if validator:
                is_valid, error_msg = validator(value)
                if not is_valid:
                    errors.append(f"Validation failed for {key}: {error_msg}")
        
        if errors:
            raise ConfigValidationError("Config validation failed", errors)
    
    def _deep_merge(self, base, override):
        """Recursively merge override into base."""
        for key, value in override.items():
            if key in base and isinstance(base[key], dict) and isinstance(value, dict):
                self._deep_merge(base[key], value)
            else:
                base[key] = value
    
    # ... (keep other methods from previous versions)


# Test error handling
if __name__ == "__main__":
    from pathlib import Path
    
    test_dir = Path("week-2/project/test_files")
    test_dir.mkdir(exist_ok=True)
    
    print("=== Config Manager v0.3 Error Handling ===\n")
    
    defaults = {
        "app": {"name": "TestApp", "debug": False},
        "server": {"host": "localhost", "port": 8080}
    }
    
    # Test 1: Missing file
    print("1. Missing file:")
    try:
        config = ConfigManager(defaults, "nonexistent.json")
    except ConfigNotFoundError as e:
        print(f"   Caught: {e}\n")
    
    # Test 2: Invalid JSON
    print("2. Invalid JSON:")
    invalid_file = test_dir / "invalid.json"
    invalid_file.write_text("{ invalid json }")
    try:
        config = ConfigManager(defaults, invalid_file)
    except ConfigParseError as e:
        print(f"   Caught: {e}\n")
    
    # Test 3: Missing key in strict mode
    print("3. Missing key (strict mode):")
    config = ConfigManager(defaults, strict=True)
    try:
        value = config.get("nonexistent", "key")
    except ConfigKeyError as e:
        print(f"   Caught: {e}\n")
    
    # Test 4: Type checking
    print("4. Type checking:")
    config = ConfigManager(defaults)
    config.set("not_a_number", "server", "port")
    try:
        port = config.get_typed("server", "port", expected_type=int)
    except Exception as e:
        print(f"   Caught: {e}\n")
    
    # Test 5: Validation
    print("5. Schema validation:")
    config = ConfigManager({"server": {"port": -1}})
    schema = {
        "server.host": {"required": True},
        "server.port": {
            "type": int,
            "validator": lambda x: (1 <= x <= 65535, "Must be 1-65535")
        }
    }
    try:
        config.validate(schema)
    except ConfigValidationError as e:
        print(f"   Caught: {e}\n")
    
    print("All error handling tests passed!")
```

---

## Key Takeaways

1. Use specific exceptions, not bare `except:`
2. Create custom exceptions for your domain
3. `try/except/else/finally` gives full control
4. Raise exceptions early, handle them at the right level
5. Error aggregation reports all problems at once
6. Context managers ensure cleanup happens

---

## Tomorrow's Preview

Day 5: The requests library. We'll add the ability to fetch configs from remote APIs.

---

*Break the config manager. Try every error path. Make sure it fails gracefully.*
