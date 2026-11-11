# Python Syntax Cheat Sheet

Quick reference for common patterns. Ctrl+F is your friend.

---

## Variables & Types

```python
# Strings
name = "text"
name = 'text'
multiline = """
multiple
lines
"""

# Numbers
count = 42          # int
price = 19.99       # float
big = 1_000_000     # underscores for readability

# Booleans
is_valid = True
is_empty = False

# None
result = None

# Type checking
type(variable)      # Returns type
isinstance(x, str)  # Check if x is string
```

---

## Strings

```python
s = "hello world"

# Methods
s.upper()           # "HELLO WORLD"
s.lower()           # "hello world"
s.title()           # "Hello World"
s.strip()           # Remove whitespace
s.split()           # ["hello", "world"]
s.split(",")        # Split on comma
s.replace("o", "0") # "hell0 w0rld"
s.startswith("he")  # True
s.endswith("ld")    # True
"wor" in s          # True

# f-strings (formatting)
name = "Alice"
f"Hello, {name}"              # "Hello, Alice"
f"Value: {42:05d}"            # "Value: 00042"
f"Price: {19.99:.1f}"         # "Price: 20.0"
f"Percent: {0.85:.1%}"        # "Percent: 85.0%"

# Join
", ".join(["a", "b", "c"])    # "a, b, c"
```

---

## Lists

```python
items = ["a", "b", "c"]

# Access
items[0]            # "a" (first)
items[-1]           # "c" (last)
items[1:3]          # ["b", "c"] (slice)

# Modify
items.append("d")   # Add to end
items.insert(0, "z") # Add at position
items.extend([1,2]) # Add multiple
items.pop()         # Remove and return last
items.pop(0)        # Remove and return first
items.remove("b")   # Remove by value
del items[0]        # Delete by index

# Operations
len(items)          # Length
sorted(items)       # New sorted list
items.sort()        # Sort in place
items.reverse()     # Reverse in place
items.index("b")    # Find position
items.count("a")    # Count occurrences
"a" in items        # Membership check

# List comprehension
[x*2 for x in items]                    # Transform
[x for x in items if x > 0]             # Filter
[x*2 for x in items if x > 0]           # Both
```

---

## Dictionaries

```python
d = {"name": "file.txt", "size": 1024}

# Access
d["name"]           # "file.txt"
d.get("name")       # "file.txt"
d.get("missing", 0) # 0 (default if missing)

# Modify
d["type"] = "text"  # Add/update
del d["size"]       # Delete
d.pop("name")       # Remove and return

# Iteration
d.keys()            # All keys
d.values()          # All values
d.items()           # Key-value pairs

for key in d:
    print(key, d[key])

for key, value in d.items():
    print(key, value)

# Dict comprehension
{k: v*2 for k, v in d.items()}
```

---

## Conditionals

```python
# Basic
if condition:
    pass
elif other_condition:
    pass
else:
    pass

# Comparisons
x == y    # Equal
x != y    # Not equal
x > y     # Greater
x < y     # Less
x >= y    # Greater or equal
x <= y    # Less or equal

# Logical
x and y   # Both true
x or y    # Either true
not x     # Negation

# Membership
x in list
x not in list

# Ternary
result = "yes" if condition else "no"
```

---

## Loops

```python
# For loop
for item in items:
    print(item)

for i in range(5):          # 0,1,2,3,4
    print(i)

for i in range(1, 6):       # 1,2,3,4,5
    print(i)

for i, item in enumerate(items):  # Index + item
    print(i, item)

# While loop
while condition:
    pass

# Control
break       # Exit loop
continue    # Skip to next iteration
```

---

## Functions

```python
def function_name(param1, param2="default"):
    """Docstring describing function."""
    result = param1 + param2
    return result

# Call
function_name("a", "b")
function_name("a", param2="b")
function_name(param1="a", param2="b")

# Multiple returns
def get_both():
    return "a", "b"

x, y = get_both()

# Lambda (anonymous function)
double = lambda x: x * 2
```

---

## File Operations

```python
import os

# Paths
os.getcwd()                     # Current directory
os.path.join("a", "b", "c")     # "a/b/c" or "a\\b\\c"
os.path.exists(path)            # Does it exist?
os.path.isfile(path)            # Is it a file?
os.path.isdir(path)             # Is it a directory?
os.path.basename("/a/b/c.txt")  # "c.txt"
os.path.dirname("/a/b/c.txt")   # "/a/b"
os.path.getsize(path)           # Size in bytes

# Directory operations
os.listdir(path)                # List contents
os.makedirs(path, exist_ok=True) # Create dirs
os.walk(path)                   # Recursive traversal

# File read/write
with open("file.txt", "r") as f:
    content = f.read()          # Read all
    lines = f.readlines()       # Read as list

with open("file.txt", "w") as f:
    f.write("content")          # Write (overwrite)

with open("file.txt", "a") as f:
    f.write("more")             # Append

# Move/copy (import shutil)
import shutil
shutil.move(src, dst)
shutil.copy(src, dst)
shutil.copytree(src, dst)
```

---

## Error Handling

```python
try:
    risky_operation()
except FileNotFoundError:
    print("File not found")
except Exception as e:
    print(f"Error: {e}")
else:
    print("No error occurred")
finally:
    print("Always runs")

# Raise errors
raise ValueError("Invalid input")
```

---

## Common Patterns

```python
# Check if file exists before reading
if os.path.exists(path):
    with open(path) as f:
        content = f.read()

# Process files in directory
for filename in os.listdir(directory):
    filepath = os.path.join(directory, filename)
    if os.path.isfile(filepath):
        process(filepath)

# Group items by key
groups = {}
for item in items:
    key = get_key(item)
    if key not in groups:
        groups[key] = []
    groups[key].append(item)

# Filter and transform
results = [transform(x) for x in items if condition(x)]

# Safe dictionary access
value = d.get("key", default_value)

# Main guard
if __name__ == "__main__":
    main()
```

---

*Print this. Keep it next to your keyboard.*
