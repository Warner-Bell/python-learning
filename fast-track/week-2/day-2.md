# Week 2, Day 2: File I/O - Reading and Writing Files

**Goal**: Add file persistence to the config manager.

---

## The Concept (5 min)

Python uses `open()` with context managers for safe file handling.

```python
# Reading a file
with open("file.txt", "r") as f:
    content = f.read()      # Entire file as string
    
with open("file.txt", "r") as f:
    lines = f.readlines()   # List of lines (includes \n)
    
with open("file.txt", "r") as f:
    for line in f:          # Memory-efficient iteration
        print(line.strip())

# Writing a file
with open("file.txt", "w") as f:  # Overwrites
    f.write("Hello\n")
    f.write("World\n")

with open("file.txt", "a") as f:  # Appends
    f.write("More content\n")

# Write multiple lines
lines = ["line 1", "line 2", "line 3"]
with open("file.txt", "w") as f:
    f.writelines(line + "\n" for line in lines)
```

**File modes**:
| Mode | Description |
|------|-------------|
| `r` | Read (default) |
| `w` | Write (overwrites) |
| `a` | Append |
| `r+` | Read and write |
| `rb` | Read binary |
| `wb` | Write binary |

**Why context managers (`with`)?**
```python
# Without context manager (risky)
f = open("file.txt")
content = f.read()
f.close()  # Easy to forget, especially if error occurs

# With context manager (safe)
with open("file.txt") as f:
    content = f.read()
# File automatically closed, even if error occurs
```

---

## Working with Paths

```python
from pathlib import Path  # Modern way (Python 3.4+)

# Create path objects
config_path = Path("config") / "settings.json"
home = Path.home()
current = Path.cwd()

# Path operations
config_path.exists()        # Does it exist?
config_path.is_file()       # Is it a file?
config_path.is_dir()        # Is it a directory?
config_path.parent          # Parent directory
config_path.name            # Filename
config_path.stem            # Filename without extension
config_path.suffix          # Extension (.json)

# Create directories
config_path.parent.mkdir(parents=True, exist_ok=True)

# Read/write with Path
content = config_path.read_text()
config_path.write_text("content")

# List directory
for item in Path(".").iterdir():
    print(item)

# Find files
for py_file in Path(".").glob("**/*.py"):  # Recursive
    print(py_file)
```

---

## Exercise 1: Basic File Operations

Create `week-2/project/file_basics.py`:

```python
"""
File I/O Basics
Reading and writing different file types
"""
from pathlib import Path

# Setup test directory
test_dir = Path("week-2/project/test_files")
test_dir.mkdir(exist_ok=True)

# =============================================================================
# TEXT FILES
# =============================================================================

print("=== Text File Operations ===\n")

# Write a text file
text_file = test_dir / "sample.txt"
content = """This is line 1
This is line 2
This is line 3
"""
text_file.write_text(content)
print(f"Created: {text_file}")

# Read entire file
full_content = text_file.read_text()
print(f"Content:\n{full_content}")

# Read line by line
print("Line by line:")
with open(text_file) as f:
    for i, line in enumerate(f, 1):
        print(f"  {i}: {line.strip()}")

# Append to file
with open(text_file, "a") as f:
    f.write("This is line 4 (appended)\n")

print(f"\nAfter append:\n{text_file.read_text()}")

# =============================================================================
# CSV-LIKE DATA
# =============================================================================

print("=== CSV-like Data ===\n")

# Write CSV manually
csv_file = test_dir / "data.csv"
data = [
    ["name", "size", "type"],
    ["file1.txt", "1024", "text"],
    ["image.png", "2048", "image"],
    ["doc.pdf", "4096", "document"]
]

with open(csv_file, "w") as f:
    for row in data:
        f.write(",".join(row) + "\n")

print(f"Created: {csv_file}")

# Read CSV manually
with open(csv_file) as f:
    header = f.readline().strip().split(",")
    print(f"Headers: {header}")
    
    for line in f:
        values = line.strip().split(",")
        row_dict = dict(zip(header, values))
        print(f"  {row_dict}")

# =============================================================================
# BINARY FILES
# =============================================================================

print("\n=== Binary Files ===\n")

# Write binary
binary_file = test_dir / "data.bin"
binary_data = bytes([0x48, 0x65, 0x6c, 0x6c, 0x6f])  # "Hello" in bytes
binary_file.write_bytes(binary_data)
print(f"Created: {binary_file}")

# Read binary
read_bytes = binary_file.read_bytes()
print(f"Bytes: {read_bytes}")
print(f"As string: {read_bytes.decode('utf-8')}")

# =============================================================================
# FILE INFO
# =============================================================================

print("\n=== File Information ===\n")

for file_path in test_dir.iterdir():
    if file_path.is_file():
        stat = file_path.stat()
        print(f"{file_path.name}:")
        print(f"  Size: {stat.st_size} bytes")
        print(f"  Extension: {file_path.suffix}")

# Cleanup option
# import shutil
# shutil.rmtree(test_dir)
```

---

## Exercise 2: JSON File Handling

Create `week-2/project/json_handler.py`:

```python
"""
JSON File Handler
Reading and writing JSON configuration files
"""
import json
from pathlib import Path
from datetime import datetime

class JSONHandler:
    """Handles JSON file operations with error handling."""
    
    @staticmethod
    def read(filepath, default=None):
        """
        Read JSON file and return as dictionary.
        
        Args:
            filepath: Path to JSON file
            default: Value to return if file doesn't exist or is invalid
            
        Returns:
            Dictionary from JSON or default value
        """
        path = Path(filepath)
        
        if not path.exists():
            return default if default is not None else {}
        
        try:
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        except json.JSONDecodeError as e:
            print(f"Invalid JSON in {filepath}: {e}")
            return default if default is not None else {}
        except Exception as e:
            print(f"Error reading {filepath}: {e}")
            return default if default is not None else {}
    
    @staticmethod
    def write(filepath, data, indent=2, backup=False):
        """
        Write dictionary to JSON file.
        
        Args:
            filepath: Path to JSON file
            data: Dictionary to write
            indent: Indentation level for pretty printing
            backup: If True, backup existing file first
            
        Returns:
            True if successful, False otherwise
        """
        path = Path(filepath)
        
        # Create parent directories
        path.parent.mkdir(parents=True, exist_ok=True)
        
        # Backup existing file
        if backup and path.exists():
            backup_path = path.with_suffix(f".{datetime.now():%Y%m%d_%H%M%S}.bak")
            path.rename(backup_path)
            print(f"Backed up to: {backup_path}")
        
        try:
            with open(path, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=indent, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"Error writing {filepath}: {e}")
            return False
    
    @staticmethod
    def update(filepath, updates):
        """
        Read JSON, apply updates, write back.
        
        Args:
            filepath: Path to JSON file
            updates: Dictionary of updates to merge
            
        Returns:
            Updated dictionary
        """
        data = JSONHandler.read(filepath)
        
        def deep_merge(base, override):
            for key, value in override.items():
                if key in base and isinstance(base[key], dict) and isinstance(value, dict):
                    deep_merge(base[key], value)
                else:
                    base[key] = value
            return base
        
        merged = deep_merge(data, updates)
        JSONHandler.write(filepath, merged)
        return merged


# Test the handler
if __name__ == "__main__":
    test_dir = Path("week-2/project/test_files")
    test_dir.mkdir(exist_ok=True)
    config_file = test_dir / "config.json"
    
    print("=== JSON Handler Test ===\n")
    
    # Write initial config
    initial_config = {
        "app": {
            "name": "TestApp",
            "version": "1.0.0"
        },
        "database": {
            "host": "localhost",
            "port": 5432
        },
        "features": ["auth", "logging"]
    }
    
    JSONHandler.write(config_file, initial_config)
    print(f"Created: {config_file}")
    print(f"Content:\n{config_file.read_text()}\n")
    
    # Read it back
    loaded = JSONHandler.read(config_file)
    print(f"Loaded: {loaded}\n")
    
    # Update specific values
    updates = {
        "app": {"version": "1.1.0"},
        "database": {"ssl": True},
        "new_section": {"key": "value"}
    }
    
    updated = JSONHandler.update(config_file, updates)
    print(f"After update:\n{config_file.read_text()}\n")
    
    # Read non-existent file
    missing = JSONHandler.read("nonexistent.json", default={"fallback": True})
    print(f"Missing file default: {missing}")
```

---

## Exercise 3: Integrate with Config Manager

Update `week-2/project/config_manager.py`:

```python
"""
Config Manager v0.2
Day 2: Added file persistence
"""
import json
from pathlib import Path
from datetime import datetime

class ConfigManager:
    """Manages application configuration with file persistence."""
    
    def __init__(self, defaults=None, config_file=None):
        """
        Initialize config manager.
        
        Args:
            defaults: Default configuration dictionary
            config_file: Path to config file (loads if exists)
        """
        self._defaults = defaults.copy() if defaults else {}
        self._config = self._defaults.copy()
        self._config_file = Path(config_file) if config_file else None
        
        # Load from file if it exists
        if self._config_file and self._config_file.exists():
            self.load()
    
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
        """Reset a key (or entire config) to defaults."""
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
    
    # =========================================================================
    # FILE OPERATIONS (New in v0.2)
    # =========================================================================
    
    def load(self, filepath=None):
        """
        Load configuration from JSON file.
        
        Args:
            filepath: Path to load from (uses default if not specified)
            
        Returns:
            True if successful, False otherwise
        """
        path = Path(filepath) if filepath else self._config_file
        
        if not path:
            print("No config file specified")
            return False
        
        if not path.exists():
            print(f"Config file not found: {path}")
            return False
        
        try:
            with open(path, "r", encoding="utf-8") as f:
                loaded = json.load(f)
            
            # Start with defaults, then apply loaded values
            self._config = self._defaults.copy()
            self._deep_merge(self._config, loaded)
            
            if filepath:
                self._config_file = path
            
            return True
            
        except json.JSONDecodeError as e:
            print(f"Invalid JSON: {e}")
            return False
        except Exception as e:
            print(f"Error loading config: {e}")
            return False
    
    def save(self, filepath=None, backup=False):
        """
        Save configuration to JSON file.
        
        Args:
            filepath: Path to save to (uses default if not specified)
            backup: If True, backup existing file first
            
        Returns:
            True if successful, False otherwise
        """
        path = Path(filepath) if filepath else self._config_file
        
        if not path:
            print("No config file specified")
            return False
        
        # Create parent directories
        path.parent.mkdir(parents=True, exist_ok=True)
        
        # Backup if requested
        if backup and path.exists():
            backup_path = path.with_suffix(f".{datetime.now():%Y%m%d_%H%M%S}.bak")
            path.rename(backup_path)
            print(f"Backed up to: {backup_path}")
        
        try:
            with open(path, "w", encoding="utf-8") as f:
                json.dump(self._config, f, indent=2, ensure_ascii=False)
            
            if filepath:
                self._config_file = path
            
            return True
            
        except Exception as e:
            print(f"Error saving config: {e}")
            return False
    
    def to_dict(self):
        """Return config as dictionary."""
        return self._config.copy()
    
    def keys(self):
        """Return top-level keys."""
        return self._config.keys()
    
    def __repr__(self):
        return f"ConfigManager(file={self._config_file}, keys={list(self.keys())})"


# Test file persistence
if __name__ == "__main__":
    test_dir = Path("week-2/project/test_files")
    test_dir.mkdir(exist_ok=True)
    config_file = test_dir / "app_config.json"
    
    print("=== Config Manager v0.2 Test ===\n")
    
    # Define defaults
    defaults = {
        "app": {
            "name": "MyApp",
            "version": "1.0.0",
            "debug": False
        },
        "server": {
            "host": "localhost",
            "port": 8080,
            "timeout": 30
        }
    }
    
    # Create new config manager
    config = ConfigManager(defaults, config_file)
    print(f"Initial config: {config}")
    
    # Modify some values
    config.set(True, "app", "debug")
    config.set(9000, "server", "port")
    config.set("production", "app", "environment")
    
    # Save to file
    config.save()
    print(f"\nSaved to: {config_file}")
    print(f"File content:\n{config_file.read_text()}")
    
    # Create new manager that loads from file
    config2 = ConfigManager(defaults, config_file)
    print(f"\nLoaded config:")
    print(f"  Debug: {config2.get('app', 'debug')}")
    print(f"  Port: {config2.get('server', 'port')}")
    print(f"  Environment: {config2.get('app', 'environment')}")
    
    # Reset and save
    config2.reset()
    config2.save(backup=True)
    print(f"\nAfter reset:\n{config_file.read_text()}")
```

---

## Key Takeaways

1. Always use `with open()` for automatic file closing
2. `pathlib.Path` is the modern way to handle paths
3. JSON is ideal for config files (human-readable, native Python support)
4. Handle file errors gracefully with try/except
5. Create parent directories with `mkdir(parents=True, exist_ok=True)`
6. Backup files before overwriting when data matters

---

## Tomorrow's Preview

Day 3: JSON deep dive. We'll handle complex JSON structures, custom serialization, and work with real API response data.

---

*Create configs, modify them, reload them. Test what happens with invalid JSON.*
