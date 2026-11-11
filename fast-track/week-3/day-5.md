# Week 3, Day 5: pip and Publishing - Making Code Installable

**Goal**: Package your code for installation and distribution.

---

## The Concept (5 min)

Making your code installable means others (or future you) can:
```bash
pip install your-package
```

Instead of copying files around.

---

## Package Structure for Publishing

```
mypackage/
├── src/
│   └── mypackage/
│       ├── __init__.py
│       ├── core.py
│       └── utils.py
├── tests/
│   └── test_core.py
├── pyproject.toml      # Modern config (replaces setup.py)
├── README.md
├── LICENSE
└── .gitignore
```

---

## pyproject.toml - The Modern Way

Create `week-3/project/pyutils/pyproject.toml`:

```toml
[build-system]
requires = ["setuptools>=61.0", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "pyutils"
version = "1.0.0"
description = "A collection of Python utilities"
readme = "README.md"
license = {text = "MIT"}
requires-python = ">=3.8"
authors = [
    {name = "Your Name", email = "you@example.com"}
]
keywords = ["utilities", "helpers", "tools"]
classifiers = [
    "Development Status :: 4 - Beta",
    "Intended Audience :: Developers",
    "License :: OSI Approved :: MIT License",
    "Programming Language :: Python :: 3",
    "Programming Language :: Python :: 3.8",
    "Programming Language :: Python :: 3.9",
    "Programming Language :: Python :: 3.10",
    "Programming Language :: Python :: 3.11",
    "Programming Language :: Python :: 3.12",
]

dependencies = []

[project.optional-dependencies]
dev = [
    "pytest>=7.0.0",
    "black>=23.0.0",
    "mypy>=1.0.0",
]

[project.urls]
Homepage = "https://github.com/yourusername/pyutils"
Documentation = "https://github.com/yourusername/pyutils#readme"
Repository = "https://github.com/yourusername/pyutils"

[project.scripts]
pyutils = "pyutils.cli:main"

[tool.setuptools.packages.find]
where = ["."]

[tool.black]
line-length = 88
target-version = ["py38", "py39", "py310", "py311"]

[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = ["test_*.py"]
```

---

## Exercise 1: Make pyutils Installable

Update the pyutils package structure:

```
week-3/project/pyutils/
├── pyutils/
│   ├── __init__.py
│   ├── strings.py
│   ├── files.py
│   ├── data.py
│   ├── formatting.py
│   └── cli.py          # New: command-line interface
├── tests/
│   ├── __init__.py
│   ├── test_strings.py
│   ├── test_data.py
│   └── test_formatting.py
├── pyproject.toml
├── README.md
└── LICENSE
```

**`pyutils/cli.py`** - Command-line interface:

```python
"""Command-line interface for pyutils."""

import argparse
import sys
from . import __version__
from .strings import slugify, camel_to_snake
from .formatting import format_size

def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        prog="pyutils",
        description="Python utilities from the command line"
    )
    parser.add_argument(
        "--version", "-v",
        action="version",
        version=f"pyutils {__version__}"
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Commands")
    
    # slugify command
    slug_parser = subparsers.add_parser("slugify", help="Convert text to slug")
    slug_parser.add_argument("text", help="Text to slugify")
    slug_parser.add_argument("-s", "--separator", default="-", help="Separator")
    
    # camel-to-snake command
    snake_parser = subparsers.add_parser("snake", help="Convert camelCase to snake_case")
    snake_parser.add_argument("text", help="camelCase text")
    
    # format-size command
    size_parser = subparsers.add_parser("size", help="Format bytes as human-readable")
    size_parser.add_argument("bytes", type=int, help="Size in bytes")
    
    args = parser.parse_args()
    
    if args.command == "slugify":
        print(slugify(args.text, args.separator))
    elif args.command == "snake":
        print(camel_to_snake(args.text))
    elif args.command == "size":
        print(format_size(args.bytes))
    else:
        parser.print_help()
        sys.exit(1)

if __name__ == "__main__":
    main()
```

Update **`pyutils/__init__.py`**:

```python
"""
PyUtils - A collection of Python utilities.

Usage:
    from pyutils import slugify, format_table
    
    # Or import specific modules
    from pyutils.strings import slugify, truncate
    from pyutils.data import pluck, group_by
"""

__version__ = "1.0.0"
__author__ = "Your Name"

from .strings import slugify, truncate, camel_to_snake, snake_to_camel, pad
from .files import read_json, write_json, ensure_dir, list_files, get_size
from .data import pluck, group_by, index_by, flatten, chunk, unique, deep_get, deep_set
from .formatting import format_table, format_size, format_duration

__all__ = [
    # Strings
    "slugify", "truncate", "camel_to_snake", "snake_to_camel", "pad",
    # Files
    "read_json", "write_json", "ensure_dir", "list_files", "get_size",
    # Data
    "pluck", "group_by", "index_by", "flatten", "chunk", "unique", "deep_get", "deep_set",
    # Formatting
    "format_table", "format_size", "format_duration",
]
```

---

## Exercise 2: Write Tests

**`tests/test_strings.py`**:

```python
"""Tests for string utilities."""

import pytest
from pyutils.strings import slugify, truncate, camel_to_snake, snake_to_camel

class TestSlugify:
    def test_basic(self):
        assert slugify("Hello World") == "hello-world"
    
    def test_special_chars(self):
        assert slugify("Hello, World!") == "hello-world"
    
    def test_custom_separator(self):
        assert slugify("Hello World", separator="_") == "hello_world"
    
    def test_multiple_spaces(self):
        assert slugify("Hello   World") == "hello-world"

class TestTruncate:
    def test_short_string(self):
        assert truncate("Hello", 10) == "Hello"
    
    def test_exact_length(self):
        assert truncate("Hello", 5) == "Hello"
    
    def test_truncation(self):
        assert truncate("Hello World", 8) == "Hello..."
    
    def test_custom_suffix(self):
        assert truncate("Hello World", 8, suffix="~") == "Hello W~"

class TestCamelToSnake:
    def test_basic(self):
        assert camel_to_snake("getUserName") == "get_user_name"
    
    def test_consecutive_caps(self):
        assert camel_to_snake("getHTTPResponse") == "get_http_response"
    
    def test_already_snake(self):
        assert camel_to_snake("already_snake") == "already_snake"

class TestSnakeToCamel:
    def test_basic(self):
        assert snake_to_camel("get_user_name") == "getUserName"
    
    def test_pascal_case(self):
        assert snake_to_camel("get_user_name", capitalize_first=True) == "GetUserName"
```

**`tests/test_data.py`**:

```python
"""Tests for data utilities."""

import pytest
from pyutils.data import pluck, group_by, flatten, chunk, unique

class TestPluck:
    def test_basic(self):
        items = [{"name": "a"}, {"name": "b"}]
        assert pluck(items, "name") == ["a", "b"]
    
    def test_missing_key(self):
        items = [{"name": "a"}, {"other": "b"}]
        assert pluck(items, "name") == ["a"]

class TestGroupBy:
    def test_basic(self):
        items = [
            {"name": "a", "type": "x"},
            {"name": "b", "type": "y"},
            {"name": "c", "type": "x"},
        ]
        result = group_by(items, "type")
        assert len(result["x"]) == 2
        assert len(result["y"]) == 1

class TestFlatten:
    def test_basic(self):
        assert flatten([[1, 2], [3, 4]]) == [1, 2, 3, 4]
    
    def test_empty(self):
        assert flatten([]) == []
    
    def test_single_level(self):
        assert flatten([[1, 2, 3]]) == [1, 2, 3]

class TestChunk:
    def test_even_split(self):
        assert chunk([1, 2, 3, 4], 2) == [[1, 2], [3, 4]]
    
    def test_uneven_split(self):
        assert chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]
    
    def test_larger_chunk(self):
        assert chunk([1, 2], 5) == [[1, 2]]

class TestUnique:
    def test_basic(self):
        assert unique([1, 2, 2, 3, 3, 3]) == [1, 2, 3]
    
    def test_preserves_order(self):
        assert unique([3, 1, 2, 1, 3]) == [3, 1, 2]
    
    def test_with_key(self):
        items = [{"id": 1}, {"id": 2}, {"id": 1}]
        result = unique(items, key=lambda x: x["id"])
        assert len(result) == 2
```

---

## Exercise 3: Install Locally

```bash
# Navigate to package directory
cd week-3/project/pyutils

# Create and activate virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Mac/Linux

# Install in editable mode (for development)
pip install -e .

# Now you can use it anywhere while venv is active
python -c "from pyutils import slugify; print(slugify('Hello World'))"

# CLI should work too
pyutils slugify "Hello World"
pyutils size 1536000

# Run tests
pip install pytest
pytest

# Install with dev dependencies
pip install -e ".[dev]"
```

---

## Building for Distribution

```bash
# Install build tools
pip install build twine

# Build the package
python -m build

# This creates:
# dist/
#   pyutils-1.0.0-py3-none-any.whl  (wheel - preferred)
#   pyutils-1.0.0.tar.gz            (source distribution)

# Check the package
twine check dist/*

# Upload to TestPyPI (for testing)
twine upload --repository testpypi dist/*

# Upload to PyPI (for real)
twine upload dist/*
```

---

## README.md Template

```markdown
# PyUtils

A collection of Python utilities for common tasks.

## Installation

```bash
pip install pyutils
```

## Quick Start

```python
from pyutils import slugify, format_table, pluck

# String utilities
slugify("Hello World")  # "hello-world"

# Data utilities
users = [{"name": "Alice"}, {"name": "Bob"}]
pluck(users, "name")  # ["Alice", "Bob"]

# Formatting
format_table(users)
```

## Command Line

```bash
pyutils slugify "Hello World"
pyutils size 1536000
```

## Features

- **String utilities**: slugify, truncate, case conversion
- **File utilities**: JSON read/write, directory helpers
- **Data utilities**: pluck, group_by, flatten, chunk
- **Formatting**: tables, file sizes, durations

## Development

```bash
git clone https://github.com/yourusername/pyutils
cd pyutils
pip install -e ".[dev]"
pytest
```

## License

MIT
```

---

## LICENSE File

```
MIT License

Copyright (c) 2025 Your Name

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## Key Takeaways

1. `pyproject.toml` is the modern way to configure packages
2. `pip install -e .` installs in editable mode for development
3. `[project.scripts]` creates CLI commands
4. `[project.optional-dependencies]` separates dev from production deps
5. `python -m build` creates distributable packages
6. Always include README, LICENSE, and tests

---

## Weekend Project

Combine everything from Weeks 1-3:
- Take your file organizer from Week 1
- Add config management from Week 2
- Package it as an installable CLI tool
- Write tests
- Create proper documentation

---

*You now know how to create professional Python packages. Week 4 brings AWS integration.*
