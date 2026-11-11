# Week 1, Day 1: Variables, Types, and Your First Script

**Goal**: Understand how Python stores data and start the file organizer project.

---

## The Concept (5 min)

Python variables are labels pointing to values. No type declarations needed.

```python
# Strings - text
name = "file_organizer"
path = '/Users/documents'

# Integers - whole numbers
file_count = 0
max_files = 100

# Floats - decimals
size_mb = 45.7

# Booleans - true/false
is_directory = True
should_delete = False

# None - absence of value
result = None
```

**Type checking** (useful for debugging):
```python
print(type(name))      # <class 'str'>
print(type(file_count)) # <class 'int'>
print(type(is_directory)) # <class 'bool'>
```

**String operations you'll use constantly**:
```python
filename = "report.pdf"

# Check endings/beginnings
filename.endswith('.pdf')    # True
filename.startswith('rep')   # True

# Split and join
parts = filename.split('.')  # ['report', 'pdf']
extension = parts[-1]        # 'pdf' (last item)

# Case operations
filename.lower()             # 'report.pdf'
filename.upper()             # 'REPORT.PDF'
```

---

## Exercise 1: Variable Practice

Create a file `week-1/project/variables.py`:

```python
# Define these variables for a file you want to organize

# 1. filename (string) - any filename with extension
filename = ___

# 2. file_size (float) - size in MB
file_size = ___

# 3. is_important (boolean) - should it be kept?
is_important = ___

# 4. Extract the extension from filename
#    Hint: use split('.') and get the last item with [-1]
extension = ___

# 5. Print all variables with labels
print(f"File: {filename}")
print(f"Size: {file_size} MB")
print(f"Important: {is_important}")
print(f"Extension: {extension}")
```

Run it: `python week-1/project/variables.py`

---

## Exercise 2: Start the File Organizer

Create `week-1/project/organizer.py`:

```python
"""
File Organizer v0.1
Day 1: Just the skeleton with variables
"""

# Configuration
source_directory = "."  # Current directory for now
organize_by = "extension"  # We'll use this later

# Counters (we'll increment these as we process files)
files_found = 0
files_moved = 0
files_skipped = 0

# Status
is_running = False
last_error = None

# Print current state
print("=== File Organizer v0.1 ===")
print(f"Source: {source_directory}")
print(f"Organize by: {organize_by}")
print(f"Status: {'Running' if is_running else 'Stopped'}")
print(f"Files found: {files_found}")
```

Run it. You should see the status output.

---

## Exercise 3: Type Exploration

Add this to the bottom of `organizer.py`:

```python
# Type exploration - uncomment and run each to see what happens

# What type is this?
# mystery = "42"
# print(type(mystery))
# print(mystery + 10)  # This will error - why?

# Fix it:
# mystery = "42"
# print(int(mystery) + 10)  # Convert string to int

# Float conversion
# size_str = "45.7"
# size_num = float(size_str)
# print(f"Size: {size_num} MB")
```

Uncomment each block, run, observe, understand.

---

## Key Takeaways

1. Variables need no type declaration
2. `type()` tells you what you're working with
3. Strings have useful methods: `.split()`, `.endswith()`, `.lower()`
4. f-strings (`f"text {variable}"`) are the cleanest way to format output
5. Type conversion: `int()`, `float()`, `str()`

---

## Tomorrow's Preview

Day 2: Conditionals. We'll add logic to detect file types and decide where they should go.

Your organizer will learn to say "this is a PDF, it goes in Documents" vs "this is a .py file, it goes in Code".

---

*Run your code. Break it. Fix it. That's how this works.*
