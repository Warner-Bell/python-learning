# Week 1, Day 4: Lists - Collecting and Organizing Data

**Goal**: Master list operations to manage file collections effectively.

---

## The Concept (5 min)

Lists are ordered, mutable collections. Your go-to data structure.

```python
# Creating lists
files = ["a.txt", "b.pdf", "c.py"]
empty = []
mixed = ["file.txt", 42, True, 3.14]  # Can mix types (but usually don't)

# Accessing items
first = files[0]      # "a.txt"
last = files[-1]      # "c.py"
middle = files[1]     # "b.pdf"

# Slicing
first_two = files[0:2]   # ["a.txt", "b.pdf"]
last_two = files[-2:]    # ["b.pdf", "c.py"]
copy = files[:]          # Full copy
```

**Modifying lists**:
```python
files = ["a.txt", "b.pdf"]

# Add items
files.append("c.py")           # Add to end
files.insert(0, "first.txt")   # Add at position
files.extend(["d.js", "e.md"]) # Add multiple

# Remove items
files.remove("b.pdf")          # Remove by value
deleted = files.pop()          # Remove and return last
deleted = files.pop(0)         # Remove and return at index
files.clear()                  # Remove all

# Other operations
files.sort()                   # Sort in place
files.reverse()                # Reverse in place
count = files.count("a.txt")   # Count occurrences
index = files.index("a.txt")   # Find position
```

**List comprehensions** (Python's superpower):
```python
# Traditional way
sizes = []
for f in files:
    sizes.append(len(f))

# List comprehension (same result, cleaner)
sizes = [len(f) for f in files]

# With condition
py_files = [f for f in files if f.endswith(".py")]

# With transformation
upper_files = [f.upper() for f in files]
```

---

## Exercise 1: List Operations Practice

Create `week-1/project/list_practice.py`:

```python
"""
List Operations Practice
"""

# Starting data
files = [
    "report.pdf",
    "main.py",
    "photo.jpg",
    "data.csv",
    "backup.zip",
    "notes.txt",
    "script.py",
    "image.png"
]

print("Original list:")
print(files)
print()

# 1. Get all Python files using list comprehension
py_files = [f for f in files if f.endswith(".py")]
print(f"Python files: {py_files}")

# 2. Get files sorted alphabetically
sorted_files = sorted(files)  # Returns new list, doesn't modify original
print(f"Sorted: {sorted_files}")

# 3. Get files sorted by extension
by_extension = sorted(files, key=lambda f: f.split(".")[-1])
print(f"By extension: {by_extension}")

# 4. Get just the extensions (unique)
extensions = list(set([f.split(".")[-1] for f in files]))
print(f"Unique extensions: {extensions}")

# 5. Create a list of (filename, extension) tuples
file_tuples = [(f, f.split(".")[-1]) for f in files]
print(f"Tuples: {file_tuples}")

# 6. Filter to files with 3-letter extensions
three_letter = [f for f in files if len(f.split(".")[-1]) == 3]
print(f"3-letter extensions: {three_letter}")
```

---

## Exercise 2: Building File Collections

Create `week-1/project/collections.py`:

```python
"""
File Collection Manager
Groups files by various criteria
"""
import os

def collect_files(directory):
    """Collect all files from a directory into a list."""
    files = []
    for item in os.listdir(directory):
        full_path = os.path.join(directory, item)
        if os.path.isfile(full_path) and not item.startswith("."):
            files.append({
                "name": item,
                "path": full_path,
                "size": os.path.getsize(full_path),
                "extension": item.split(".")[-1].lower() if "." in item else ""
            })
    return files

def group_by_extension(files):
    """Group files by their extension."""
    groups = {}
    for f in files:
        ext = f["extension"] or "no_extension"
        if ext not in groups:
            groups[ext] = []
        groups[ext].append(f)
    return groups

def group_by_size(files, thresholds=[1024, 10240, 102400]):
    """Group files by size categories (in bytes)."""
    groups = {
        "tiny": [],      # < 1KB
        "small": [],     # 1KB - 10KB
        "medium": [],    # 10KB - 100KB
        "large": []      # > 100KB
    }
    
    for f in files:
        size = f["size"]
        if size < thresholds[0]:
            groups["tiny"].append(f)
        elif size < thresholds[1]:
            groups["small"].append(f)
        elif size < thresholds[2]:
            groups["medium"].append(f)
        else:
            groups["large"].append(f)
    
    return groups

# Test it
directory = "."
files = collect_files(directory)

print(f"Found {len(files)} files")
print()

# Group by extension
by_ext = group_by_extension(files)
print("By Extension:")
for ext, group in sorted(by_ext.items()):
    names = [f["name"] for f in group]
    print(f"  .{ext}: {names}")

print()

# Group by size
by_size = group_by_size(files)
print("By Size:")
for category, group in by_size.items():
    if group:
        names = [f["name"] for f in group]
        print(f"  {category}: {len(group)} files")
```

---

## Exercise 3: Update the Organizer

Update `week-1/project/organizer.py` with better list handling:

```python
"""
File Organizer v0.4
Day 4: Improved data structures and list operations
"""
import os

# Configuration
source_directory = "."

# Category mappings
CATEGORY_MAP = {
    "Documents": ["pdf", "doc", "docx", "txt", "rtf", "md"],
    "Code": ["py", "js", "java", "cpp", "h", "css", "html", "json"],
    "Images": ["jpg", "jpeg", "png", "gif", "bmp", "svg"],
    "Audio": ["mp3", "wav", "flac", "aac"],
    "Video": ["mp4", "avi", "mov", "mkv", "wmv"],
    "Archives": ["zip", "tar", "gz", "rar", "7z"],
    "Data": ["csv", "xml", "yaml", "yml", "sql"],
}

def get_extension(filename):
    """Extract lowercase extension from filename."""
    return filename.split(".")[-1].lower() if "." in filename else ""

def get_category(extension):
    """Get category for an extension."""
    for category, extensions in CATEGORY_MAP.items():
        if extension in extensions:
            return category
    return "Other" if extension else "No Extension"

def collect_files(directory):
    """Collect all files with metadata."""
    files = []
    for item in os.listdir(directory):
        path = os.path.join(directory, item)
        if os.path.isfile(path) and not item.startswith("."):
            ext = get_extension(item)
            files.append({
                "name": item,
                "path": path,
                "size": os.path.getsize(path),
                "extension": ext,
                "category": get_category(ext)
            })
    return files

def organize_plan(files):
    """Create an organization plan (what would move where)."""
    plan = {}
    for f in files:
        category = f["category"]
        if category not in plan:
            plan[category] = []
        plan[category].append(f)
    return plan

def print_plan(plan):
    """Display the organization plan."""
    for category in sorted(plan.keys()):
        files = plan[category]
        total_size = sum(f["size"] for f in files)
        
        print(f"\n{category}/ ({len(files)} files, {total_size/1024:.1f} KB)")
        print("-" * 40)
        
        # Sort files by size descending
        for f in sorted(files, key=lambda x: x["size"], reverse=True):
            size_kb = f["size"] / 1024
            print(f"  {f['name']:30} {size_kb:>8.1f} KB")

# Main execution
print("=== File Organizer v0.4 ===")
print(f"Source: {os.path.abspath(source_directory)}")

files = collect_files(source_directory)
plan = organize_plan(files)

print(f"\nFound {len(files)} files")
print_plan(plan)

# Summary stats using list comprehensions
extensions = list(set(f["extension"] for f in files if f["extension"]))
total_size = sum(f["size"] for f in files)
largest = max(files, key=lambda f: f["size"]) if files else None

print(f"\n{'=' * 40}")
print(f"Unique extensions: {len(extensions)}")
print(f"Total size: {total_size/1024:.1f} KB")
if largest:
    print(f"Largest file: {largest['name']} ({largest['size']/1024:.1f} KB)")
```

---

## Key Takeaways

1. Lists are ordered and mutable
2. `append()`, `extend()`, `pop()`, `remove()` modify lists
3. List comprehensions: `[expression for item in list if condition]`
4. `sorted()` returns new list, `.sort()` modifies in place
5. `lambda` creates small anonymous functions for sorting/filtering
6. `set()` removes duplicates (but loses order)

---

## Tomorrow's Preview

Day 5: Functions. We'll refactor the organizer into clean, reusable functions and add the actual file moving capability.

---

*Try different list comprehensions. Filter by size, by name pattern, by multiple conditions.*
