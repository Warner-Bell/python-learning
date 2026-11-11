# Week 2, Day 1: Dictionaries Deep Dive

**Goal**: Master dictionaries for the config manager project.

---

## The Concept (5 min)

Dictionaries store key-value pairs. Fast lookups, flexible structure.

```python
# Creating dictionaries
config = {
    "name": "my_app",
    "version": "1.0",
    "debug": True,
    "max_retries": 3
}

# Empty dict
empty = {}
also_empty = dict()

# From list of tuples
pairs = [("a", 1), ("b", 2)]
d = dict(pairs)  # {"a": 1, "b": 2}
```

**Nested dictionaries** (common in configs):
```python
config = {
    "database": {
        "host": "localhost",
        "port": 5432,
        "credentials": {
            "user": "admin",
            "password": "secret"
        }
    },
    "logging": {
        "level": "INFO",
        "file": "app.log"
    }
}

# Access nested values
host = config["database"]["host"]
user = config["database"]["credentials"]["user"]
```

**Safe nested access**:
```python
# This crashes if key missing
value = config["missing"]["key"]  # KeyError

# Safe way
def get_nested(d, *keys, default=None):
    """Safely get nested dictionary value."""
    for key in keys:
        if isinstance(d, dict):
            d = d.get(key)
        else:
            return default
    return d if d is not None else default

# Usage
host = get_nested(config, "database", "host", default="localhost")
missing = get_nested(config, "missing", "key", default="fallback")
```

---

## Dictionary Operations

```python
config = {"name": "app", "version": "1.0"}

# Add/update
config["debug"] = True           # Add new key
config["version"] = "1.1"        # Update existing

# Remove
del config["debug"]              # Delete key
value = config.pop("version")    # Remove and return
config.clear()                   # Remove all

# Merge dictionaries
defaults = {"timeout": 30, "retries": 3}
overrides = {"timeout": 60}

# Python 3.9+ merge operator
merged = defaults | overrides    # {"timeout": 60, "retries": 3}

# Works in all versions
merged = {**defaults, **overrides}

# Update in place
defaults.update(overrides)
```

**Iteration patterns**:
```python
config = {"name": "app", "version": "1.0", "debug": True}

# Keys only
for key in config:
    print(key)

# Values only
for value in config.values():
    print(value)

# Both
for key, value in config.items():
    print(f"{key}: {value}")

# With conditional
debug_settings = {k: v for k, v in config.items() if k.startswith("debug")}
```

---

## Exercise 1: Config Structure

Create `week-2/project/config_structure.py`:

```python
"""
Config Structure Practice
Building nested configuration dictionaries
"""

# Build a configuration for a file sync application
config = {
    "app": {
        "name": "FileSyncPro",
        "version": "2.0.0",
        "environment": "development"
    },
    "sync": {
        "source_directory": "/Users/documents",
        "destination_directory": "/backup/documents",
        "file_types": ["pdf", "docx", "xlsx"],
        "exclude_patterns": ["*.tmp", "~*", ".DS_Store"],
        "max_file_size_mb": 100
    },
    "schedule": {
        "enabled": True,
        "interval_minutes": 30,
        "quiet_hours": {
            "start": "22:00",
            "end": "06:00"
        }
    },
    "notifications": {
        "email": {
            "enabled": True,
            "recipients": ["admin@example.com"],
            "on_error": True,
            "on_success": False
        },
        "slack": {
            "enabled": False,
            "webhook_url": ""
        }
    },
    "logging": {
        "level": "INFO",
        "file": "sync.log",
        "max_size_mb": 10,
        "backup_count": 5
    }
}

def get_nested(d, *keys, default=None):
    """Safely get nested dictionary value."""
    for key in keys:
        if isinstance(d, dict):
            d = d.get(key)
        else:
            return default
    return d if d is not None else default

def set_nested(d, value, *keys):
    """Set a nested dictionary value, creating intermediate dicts as needed."""
    for key in keys[:-1]:
        if key not in d:
            d[key] = {}
        d = d[key]
    d[keys[-1]] = value

# Test access patterns
print("=== Config Access Patterns ===\n")

# Direct access
print(f"App name: {config['app']['name']}")
print(f"Sync interval: {config['schedule']['interval_minutes']} minutes")

# Safe access
email_enabled = get_nested(config, "notifications", "email", "enabled", default=False)
print(f"Email notifications: {email_enabled}")

# Missing key with default
sms_enabled = get_nested(config, "notifications", "sms", "enabled", default=False)
print(f"SMS notifications: {sms_enabled}")

# Modify nested value
set_nested(config, "WARNING", "logging", "level")
print(f"Log level changed to: {config['logging']['level']}")

# Add new nested structure
set_nested(config, True, "notifications", "sms", "enabled")
print(f"SMS config created: {config['notifications']['sms']}")

# List all notification channels
print("\nNotification channels:")
for channel, settings in config["notifications"].items():
    status = "enabled" if settings.get("enabled") else "disabled"
    print(f"  - {channel}: {status}")
```

---

## Exercise 2: Config Validation

Create `week-2/project/config_validator.py`:

```python
"""
Config Validator
Validates configuration dictionaries against a schema
"""

def validate_config(config, schema):
    """
    Validate a config dict against a schema.
    
    Schema format:
    {
        "key_name": {
            "type": str/int/bool/list/dict,
            "required": True/False,
            "default": value,
            "validator": function (optional)
        }
    }
    
    Returns:
        (is_valid, errors, validated_config)
    """
    errors = []
    validated = {}
    
    for key, rules in schema.items():
        value = config.get(key)
        
        # Check required
        if value is None:
            if rules.get("required", False):
                errors.append(f"Missing required key: {key}")
                continue
            else:
                value = rules.get("default")
        
        # Check type
        expected_type = rules.get("type")
        if value is not None and expected_type:
            if not isinstance(value, expected_type):
                errors.append(f"Invalid type for {key}: expected {expected_type.__name__}, got {type(value).__name__}")
                continue
        
        # Run custom validator
        validator = rules.get("validator")
        if validator and value is not None:
            is_valid, error_msg = validator(value)
            if not is_valid:
                errors.append(f"Validation failed for {key}: {error_msg}")
                continue
        
        validated[key] = value
    
    # Check for unknown keys
    for key in config:
        if key not in schema:
            errors.append(f"Unknown key: {key}")
    
    return len(errors) == 0, errors, validated

# Custom validators
def validate_port(value):
    if 1 <= value <= 65535:
        return True, None
    return False, "Port must be between 1 and 65535"

def validate_log_level(value):
    valid_levels = ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]
    if value.upper() in valid_levels:
        return True, None
    return False, f"Must be one of: {valid_levels}"

# Define schema
DATABASE_SCHEMA = {
    "host": {"type": str, "required": True},
    "port": {"type": int, "required": True, "validator": validate_port},
    "database": {"type": str, "required": True},
    "user": {"type": str, "required": True},
    "password": {"type": str, "required": True},
    "ssl": {"type": bool, "required": False, "default": False},
    "pool_size": {"type": int, "required": False, "default": 5}
}

LOGGING_SCHEMA = {
    "level": {"type": str, "required": False, "default": "INFO", "validator": validate_log_level},
    "file": {"type": str, "required": False, "default": "app.log"},
    "format": {"type": str, "required": False, "default": "%(asctime)s - %(levelname)s - %(message)s"}
}

# Test configs
print("=== Config Validation ===\n")

# Valid config
good_db_config = {
    "host": "localhost",
    "port": 5432,
    "database": "myapp",
    "user": "admin",
    "password": "secret123"
}

is_valid, errors, validated = validate_config(good_db_config, DATABASE_SCHEMA)
print(f"Good config valid: {is_valid}")
print(f"Validated config: {validated}\n")

# Invalid config
bad_db_config = {
    "host": "localhost",
    "port": 99999,  # Invalid port
    "database": "myapp",
    # Missing user and password
    "unknown_key": "value"
}

is_valid, errors, validated = validate_config(bad_db_config, DATABASE_SCHEMA)
print(f"Bad config valid: {is_valid}")
print("Errors:")
for error in errors:
    print(f"  - {error}")
```

---

## Exercise 3: Start the Config Manager

Create `week-2/project/config_manager.py`:

```python
"""
Config Manager v0.1
Day 1: Core dictionary operations
"""

class ConfigManager:
    """Manages application configuration with defaults and overrides."""
    
    def __init__(self, defaults=None):
        """Initialize with optional defaults."""
        self._config = defaults.copy() if defaults else {}
        self._defaults = defaults.copy() if defaults else {}
    
    def get(self, *keys, default=None):
        """Get a config value, supporting nested keys."""
        value = self._config
        for key in keys:
            if isinstance(value, dict):
                value = value.get(key)
            else:
                return default
        return value if value is not None else default
    
    def set(self, value, *keys):
        """Set a config value, creating nested dicts as needed."""
        d = self._config
        for key in keys[:-1]:
            if key not in d:
                d[key] = {}
            d = d[key]
        d[keys[-1]] = value
    
    def update(self, overrides):
        """Merge overrides into config."""
        self._deep_merge(self._config, overrides)
    
    def _deep_merge(self, base, override):
        """Recursively merge override into base."""
        for key, value in override.items():
            if key in base and isinstance(base[key], dict) and isinstance(value, dict):
                self._deep_merge(base[key], value)
            else:
                base[key] = value
    
    def reset(self, *keys):
        """Reset a key to its default value."""
        if not keys:
            self._config = self._defaults.copy()
            return
        
        default_value = self._defaults
        for key in keys:
            if isinstance(default_value, dict):
                default_value = default_value.get(key)
            else:
                default_value = None
                break
        
        self.set(default_value, *keys)
    
    def to_dict(self):
        """Return config as dictionary."""
        return self._config.copy()
    
    def keys(self):
        """Return top-level keys."""
        return self._config.keys()
    
    def __repr__(self):
        return f"ConfigManager({self._config})"


# Test the ConfigManager
if __name__ == "__main__":
    # Define defaults
    defaults = {
        "app": {
            "name": "MyApp",
            "debug": False
        },
        "server": {
            "host": "localhost",
            "port": 8080
        },
        "logging": {
            "level": "INFO"
        }
    }
    
    # Create manager
    config = ConfigManager(defaults)
    
    print("=== Config Manager Test ===\n")
    
    # Get values
    print(f"App name: {config.get('app', 'name')}")
    print(f"Server port: {config.get('server', 'port')}")
    print(f"Missing key: {config.get('missing', 'key', default='fallback')}")
    
    # Set values
    config.set(True, "app", "debug")
    config.set(9000, "server", "port")
    print(f"\nAfter changes:")
    print(f"Debug mode: {config.get('app', 'debug')}")
    print(f"Server port: {config.get('server', 'port')}")
    
    # Update with overrides
    config.update({
        "server": {"host": "0.0.0.0"},
        "new_section": {"key": "value"}
    })
    print(f"\nAfter update:")
    print(f"Server host: {config.get('server', 'host')}")
    print(f"New section: {config.get('new_section', 'key')}")
    
    # Reset
    config.reset("server", "port")
    print(f"\nAfter reset:")
    print(f"Server port: {config.get('server', 'port')}")
    
    # Full config
    print(f"\nFull config:")
    for key in config.keys():
        print(f"  {key}: {config.get(key)}")
```

---

## Key Takeaways

1. Dictionaries are key-value stores with O(1) lookup
2. Nested dicts are common for configs; use safe access patterns
3. `dict.get(key, default)` prevents KeyError
4. `{**dict1, **dict2}` merges dictionaries
5. `.items()` gives you key-value pairs for iteration
6. Classes can wrap dicts to add behavior (like ConfigManager)

---

## Tomorrow's Preview

Day 2: File I/O. We'll add the ability to load and save configs from JSON and YAML files.

---

*Modify the ConfigManager. Add a `delete()` method. Add validation. Break it and fix it.*
