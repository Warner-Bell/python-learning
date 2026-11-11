# Week 3, Day 3: Modules and Imports - Organizing Code

**Goal**: Structure code into reusable modules and packages.

---

## The Concept (5 min)

A module is a `.py` file. A package is a directory with modules.

```
myproject/
├── main.py
├── utils.py          # Module
└── helpers/          # Package
    ├── __init__.py   # Makes it a package
    ├── strings.py    # Module in package
    └── numbers.py    # Module in package
```

**Importing**:
```python
# Import entire module
import utils
utils.some_function()

# Import specific items
from utils import some_function, SomeClass
some_function()

# Import with alias
import utils as u
u.some_function()

# Import all (avoid in production)
from utils import *
```

---

## Module Structure

A well-organized module:

```python
"""
Module docstring - what this module does.
"""

# Standard library imports
import os
import json
from datetime import datetime

# Third-party imports
import requests

# Local imports
from .helpers import format_string

# Constants
DEFAULT_TIMEOUT = 30
MAX_RETRIES = 3

# Module-level variables (use sparingly)
_cache = {}

# Classes
class MyClass:
    """Class docstring."""
    pass

# Functions
def my_function():
    """Function docstring."""
    pass

# Private functions (convention: underscore prefix)
def _helper_function():
    """Not part of public API."""
    pass

# Main guard
if __name__ == "__main__":
    # Only runs when module is executed directly
    print("Running as script")
```

---

## Package Structure

```
mypackage/
├── __init__.py       # Package initialization
├── core.py           # Core functionality
├── utils.py          # Utilities
├── exceptions.py     # Custom exceptions
└── subpackage/
    ├── __init__.py
    └── module.py
```

**`__init__.py`** controls what's exported:

```python
# mypackage/__init__.py

# Import key items to package level
from .core import MainClass, main_function
from .exceptions import MyError

# Define public API
__all__ = ["MainClass", "main_function", "MyError"]

# Package metadata
__version__ = "1.0.0"
__author__ = "Your Name"
```

Now users can do:
```python
from mypackage import MainClass  # Instead of from mypackage.core import MainClass
```

---

## Exercise 1: Create a Utility Package

Create this structure in `week-3/project/`:

```
week-3/project/
└── pyutils/
    ├── __init__.py
    ├── strings.py
    ├── files.py
    ├── data.py
    └── formatting.py
```

**`pyutils/__init__.py`**:
```python
"""
PyUtils - A collection of Python utilities.
"""

from .strings import slugify, truncate, camel_to_snake
from .files import read_json, write_json, ensure_dir
from .data import pluck, group_by, flatten
from .formatting import format_table, format_size

__version__ = "1.0.0"
__all__ = [
    # Strings
    "slugify", "truncate", "camel_to_snake",
    # Files
    "read_json", "write_json", "ensure_dir",
    # Data
    "pluck", "group_by", "flatten",
    # Formatting
    "format_table", "format_size",
]
```

**`pyutils/strings.py`**:
```python
"""String manipulation utilities."""

import re

def slugify(text, separator="-"):
    """
    Convert text to URL-friendly slug.
    
    Args:
        text: Input text
        separator: Word separator (default: "-")
        
    Returns:
        Slugified string
        
    Example:
        >>> slugify("Hello World!")
        "hello-world"
    """
    # Lowercase
    text = text.lower()
    # Replace spaces and special chars
    text = re.sub(r"[^\w\s-]", "", text)
    text = re.sub(r"[\s_]+", separator, text)
    # Remove leading/trailing separators
    text = text.strip(separator)
    return text

def truncate(text, length, suffix="..."):
    """
    Truncate text to specified length.
    
    Args:
        text: Input text
        length: Maximum length (including suffix)
        suffix: Truncation indicator
        
    Returns:
        Truncated string
    """
    if len(text) <= length:
        return text
    return text[:length - len(suffix)].rstrip() + suffix

def camel_to_snake(text):
    """
    Convert camelCase to snake_case.
    
    Args:
        text: camelCase string
        
    Returns:
        snake_case string
        
    Example:
        >>> camel_to_snake("getUserName")
        "get_user_name"
    """
    # Insert underscore before uppercase letters
    s1 = re.sub(r"(.)([A-Z][a-z]+)", r"\1_\2", text)
    return re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", s1).lower()

def snake_to_camel(text, capitalize_first=False):
    """
    Convert snake_case to camelCase.
    
    Args:
        text: snake_case string
        capitalize_first: If True, return PascalCase
        
    Returns:
        camelCase or PascalCase string
    """
    components = text.split("_")
    if capitalize_first:
        return "".join(x.title() for x in components)
    return components[0] + "".join(x.title() for x in components[1:])

def pad(text, width, align="left", fill=" "):
    """
    Pad text to specified width.
    
    Args:
        text: Input text
        width: Target width
        align: "left", "right", or "center"
        fill: Fill character
        
    Returns:
        Padded string
    """
    text = str(text)
    if align == "left":
        return text.ljust(width, fill)
    elif align == "right":
        return text.rjust(width, fill)
    else:
        return text.center(width, fill)
```

**`pyutils/files.py`**:
```python
"""File operation utilities."""

import json
import os
from pathlib import Path

def read_json(filepath, default=None):
    """
    Read JSON file safely.
    
    Args:
        filepath: Path to JSON file
        default: Value to return if file doesn't exist or is invalid
        
    Returns:
        Parsed JSON or default
    """
    path = Path(filepath)
    if not path.exists():
        return default if default is not None else {}
    
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return default if default is not None else {}

def write_json(filepath, data, indent=2):
    """
    Write data to JSON file.
    
    Args:
        filepath: Path to JSON file
        data: Data to write
        indent: Indentation level
        
    Returns:
        True if successful
    """
    path = Path(filepath)
    path.parent.mkdir(parents=True, exist_ok=True)
    
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=indent, ensure_ascii=False)
        return True
    except IOError:
        return False

def ensure_dir(path):
    """
    Ensure directory exists, create if not.
    
    Args:
        path: Directory path
        
    Returns:
        Path object
    """
    p = Path(path)
    p.mkdir(parents=True, exist_ok=True)
    return p

def list_files(directory, pattern="*", recursive=False):
    """
    List files matching pattern.
    
    Args:
        directory: Directory to search
        pattern: Glob pattern
        recursive: If True, search subdirectories
        
    Returns:
        List of Path objects
    """
    path = Path(directory)
    if recursive:
        return list(path.rglob(pattern))
    return list(path.glob(pattern))

def get_size(path):
    """
    Get file or directory size in bytes.
    
    Args:
        path: File or directory path
        
    Returns:
        Size in bytes
    """
    p = Path(path)
    if p.is_file():
        return p.stat().st_size
    elif p.is_dir():
        return sum(f.stat().st_size for f in p.rglob("*") if f.is_file())
    return 0
```

**`pyutils/data.py`**:
```python
"""Data manipulation utilities."""

from typing import List, Dict, Any, Callable, Optional

def pluck(items: List[Dict], key: str) -> List[Any]:
    """Extract a single field from list of dicts."""
    return [item[key] for item in items if key in item]

def group_by(items: List[Dict], key: str) -> Dict[Any, List[Dict]]:
    """Group items by a key value."""
    result = {}
    for item in items:
        k = item.get(key)
        if k not in result:
            result[k] = []
        result[k].append(item)
    return result

def index_by(items: List[Dict], key: str) -> Dict[Any, Dict]:
    """Create lookup dict indexed by key."""
    return {item[key]: item for item in items if key in item}

def flatten(nested: List[List]) -> List:
    """Flatten one level of nesting."""
    return [item for sublist in nested for item in sublist]

def chunk(items: List, size: int) -> List[List]:
    """Split list into chunks of given size."""
    return [items[i:i + size] for i in range(0, len(items), size)]

def unique(items: List, key: Optional[Callable] = None) -> List:
    """Get unique items, optionally by key function."""
    if key is None:
        return list(dict.fromkeys(items))
    seen = set()
    result = []
    for item in items:
        k = key(item)
        if k not in seen:
            seen.add(k)
            result.append(item)
    return result

def deep_get(data: Dict, *keys, default=None):
    """Safely get nested dictionary value."""
    for key in keys:
        if isinstance(data, dict):
            data = data.get(key)
        else:
            return default
        if data is None:
            return default
    return data

def deep_set(data: Dict, value, *keys):
    """Set nested dictionary value, creating intermediate dicts."""
    for key in keys[:-1]:
        if key not in data:
            data[key] = {}
        data = data[key]
    data[keys[-1]] = value
```

**`pyutils/formatting.py`**:
```python
"""Output formatting utilities."""

def format_size(bytes, precision=1):
    """
    Format bytes as human-readable size.
    
    Args:
        bytes: Size in bytes
        precision: Decimal places
        
    Returns:
        Formatted string (e.g., "1.5 MB")
    """
    for unit in ["B", "KB", "MB", "GB", "TB"]:
        if bytes < 1024:
            return f"{bytes:.{precision}f} {unit}"
        bytes /= 1024
    return f"{bytes:.{precision}f} PB"

def format_table(data, headers=None, align="left"):
    """
    Format data as ASCII table.
    
    Args:
        data: List of dicts or list of lists
        headers: Column headers
        align: "left", "right", or "center"
        
    Returns:
        Formatted table string
    """
    if not data:
        return ""
    
    # Handle list of dicts
    if isinstance(data[0], dict):
        if headers is None:
            headers = list(data[0].keys())
        rows = [[str(row.get(h, "")) for h in headers] for row in data]
    else:
        rows = [[str(cell) for cell in row] for row in data]
        if headers is None:
            headers = [f"Col{i}" for i in range(len(rows[0]))]
    
    # Calculate widths
    widths = [
        max(len(str(h)), max((len(row[i]) for row in rows), default=0))
        for i, h in enumerate(headers)
    ]
    
    # Alignment spec
    align_spec = {"left": "<", "right": ">", "center": "^"}[align]
    
    # Build table
    lines = []
    header_line = " | ".join(f"{h:{align_spec}{widths[i]}}" for i, h in enumerate(headers))
    lines.append(header_line)
    lines.append("-+-".join("-" * w for w in widths))
    
    for row in rows:
        row_line = " | ".join(f"{row[i]:{align_spec}{widths[i]}}" for i in range(len(headers)))
        lines.append(row_line)
    
    return "\n".join(lines)

def format_duration(seconds):
    """
    Format seconds as human-readable duration.
    
    Args:
        seconds: Duration in seconds
        
    Returns:
        Formatted string (e.g., "2h 30m 15s")
    """
    if seconds < 60:
        return f"{seconds:.1f}s"
    
    minutes, secs = divmod(int(seconds), 60)
    hours, mins = divmod(minutes, 60)
    days, hrs = divmod(hours, 24)
    
    parts = []
    if days:
        parts.append(f"{days}d")
    if hrs:
        parts.append(f"{hrs}h")
    if mins:
        parts.append(f"{mins}m")
    if secs:
        parts.append(f"{secs}s")
    
    return " ".join(parts) or "0s"
```

---

## Exercise 2: Test the Package

Create `week-3/project/test_pyutils.py`:

```python
"""Test the pyutils package."""

# Import from package
from pyutils import (
    slugify, truncate, camel_to_snake,
    read_json, write_json, ensure_dir,
    pluck, group_by, flatten,
    format_table, format_size
)

# Or import the whole package
import pyutils

print("=== PyUtils Package Test ===\n")

# String utilities
print("--- Strings ---")
print(f"slugify('Hello World!'): {slugify('Hello World!')}")
print(f"truncate('Long text here', 10): {truncate('Long text here', 10)}")
print(f"camel_to_snake('getUserName'): {camel_to_snake('getUserName')}")

# Data utilities
print("\n--- Data ---")
users = [
    {"name": "Alice", "role": "admin"},
    {"name": "Bob", "role": "user"},
    {"name": "Charlie", "role": "user"},
]
print(f"pluck(users, 'name'): {pluck(users, 'name')}")
print(f"group_by(users, 'role'): {group_by(users, 'role')}")

nested = [[1, 2], [3, 4], [5, 6]]
print(f"flatten({nested}): {flatten(nested)}")

# Formatting utilities
print("\n--- Formatting ---")
print(f"format_size(1536000): {format_size(1536000)}")
print(f"\nformat_table(users):\n{format_table(users)}")

# File utilities
print("\n--- Files ---")
test_dir = ensure_dir("week-3/project/test_output")
print(f"Created directory: {test_dir}")

write_json(test_dir / "test.json", {"test": True, "items": [1, 2, 3]})
data = read_json(test_dir / "test.json")
print(f"Read JSON: {data}")

# Package info
print(f"\n--- Package Info ---")
print(f"Version: {pyutils.__version__}")
```

---

## Import Best Practices

```python
# Good: Explicit imports
from mypackage import specific_function
from mypackage.submodule import SpecificClass

# Okay: Module import with alias
import mypackage.utils as utils

# Avoid: Star imports (pollutes namespace)
from mypackage import *

# Avoid: Deep nested imports in public API
from mypackage.internal.deep.module import thing  # Hard to maintain
```

**Circular imports** - when A imports B and B imports A:
```python
# Fix 1: Import inside function
def my_function():
    from other_module import needed_thing
    return needed_thing()

# Fix 2: Restructure to avoid circular dependency
# Move shared code to a third module
```

---

## Key Takeaways

1. One module = one `.py` file
2. Package = directory with `__init__.py`
3. `__init__.py` controls public API
4. Use explicit imports over star imports
5. `__all__` defines what `from module import *` exports
6. `if __name__ == "__main__":` for script-only code

---

## Tomorrow's Preview

Day 4: Virtual environments. We'll isolate our package dependencies properly.

---

*Import your Week 1-2 code as modules. Refactor into a clean package structure.*
