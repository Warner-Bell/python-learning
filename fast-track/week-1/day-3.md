# Week 1, Day 3: Loops - Scanning Directories

**Goal**: Iterate through files and directories using real filesystem operations.

---

## The Concept (5 min)

**For loops** iterate over sequences:
```python
# Loop through a list
files = ["a.txt", "b.pdf", "c.py"]
for filename in files:
    print(filename)

# Loop with index
for i, filename in enumerate(files):
    print(f"{i}: {filename}")

# Loop through a range
for i in range(5):      # 0, 1, 2, 3, 4
    print(i)

for i in range(1, 6):   # 1, 2, 3, 4, 5
    print(i)
```

**While loops** run until a condition is false:
```python
count = 0
while count < 5:
    print(count)
    count += 1  # Don't forget this or infinite loop
```

**Loop control**:
```python
for filename in files:
    if filename.startswith("."):
        continue  # Skip hidden files, go to next iteration
    
    if filename == "stop.txt":
        break  # Exit the loop entirely
    
    print(filename)
```

---

## The os Module - Your Filesystem Friend

```python
import os

# Current directory
cwd = os.getcwd()
print(f"Current directory: {cwd}")

# List directory contents
items = os.listdir(".")  # Returns list of names
print(items)

# Check if something is a file or directory
for item in os.listdir("."):
    if os.path.isfile(item):
        print(f"FILE: {item}")
    elif os.path.isdir(item):
        print(f"DIR:  {item}")

# Get file size
size = os.path.getsize("somefile.txt")  # Size in bytes
size_mb = size / (1024 * 1024)  # Convert to MB

# Join paths safely (handles / vs \ automatically)
full_path = os.path.join("folder", "subfolder", "file.txt")
```

---

## Exercise 1: Directory Scanner

Create `week-1/project/scanner.py`:

```python
"""
Directory Scanner
Lists all files in a directory with details
"""
import os

# Configuration
target_directory = "."  # Current directory

print(f"Scanning: {os.path.abspath(target_directory)}")
print("=" * 50)

# Counters
file_count = 0
dir_count = 0
total_size = 0

# Scan directory
for item in os.listdir(target_directory):
    full_path = os.path.join(target_directory, item)
    
    if os.path.isfile(full_path):
        file_count += 1
        size = os.path.getsize(full_path)
        total_size += size
        size_kb = size / 1024
        print(f"FILE: {item:30} ({size_kb:.1f} KB)")
    
    elif os.path.isdir(full_path):
        dir_count += 1
        print(f"DIR:  {item:30} [folder]")

print("=" * 50)
print(f"Files: {file_count}")
print(f"Directories: {dir_count}")
print(f"Total size: {total_size / 1024:.1f} KB")
```

Run it in different directories by changing `target_directory`.

---

## Exercise 2: Recursive Scanner with os.walk

`os.walk()` is powerful. It traverses entire directory trees:

```python
"""
Recursive Directory Scanner
Finds all files in a directory and subdirectories
"""
import os

target_directory = "."
max_depth = 2  # Limit how deep we go

print(f"Deep scanning: {os.path.abspath(target_directory)}")
print("=" * 50)

file_count = 0

for root, dirs, files in os.walk(target_directory):
    # Calculate depth
    depth = root.replace(target_directory, "").count(os.sep)
    
    # Skip if too deep
    if depth >= max_depth:
        dirs.clear()  # Don't descend further
        continue
    
    # Indent based on depth
    indent = "  " * depth
    folder_name = os.path.basename(root) or root
    print(f"{indent}[{folder_name}]")
    
    # List files in this directory
    for filename in files:
        file_count += 1
        print(f"{indent}  - {filename}")

print("=" * 50)
print(f"Total files found: {file_count}")
```

---

## Exercise 3: Integrate with Organizer

Update `week-1/project/organizer.py`:

```python
"""
File Organizer v0.3
Day 3: Real directory scanning
"""
import os

# Configuration
source_directory = "."
organize_by = "extension"

# Category mappings
CATEGORY_MAP = {
    "Documents": ["pdf", "doc", "docx", "txt", "rtf"],
    "Code": ["py", "js", "java", "cpp", "h", "css", "html"],
    "Images": ["jpg", "jpeg", "png", "gif", "bmp", "svg"],
    "Audio": ["mp3", "wav", "flac", "aac"],
    "Video": ["mp4", "avi", "mov", "mkv", "wmv"],
    "Archives": ["zip", "tar", "gz", "rar", "7z"],
    "Data": ["csv", "json", "xml", "yaml", "yml"],
}

def get_extension(filename):
    """Extract lowercase extension from filename."""
    if "." in filename:
        return filename.split(".")[-1].lower()
    return ""

def get_category(filename):
    """Determine category for a file based on extension."""
    ext = get_extension(filename)
    if not ext:
        return "No Extension"
    
    for category, extensions in CATEGORY_MAP.items():
        if ext in extensions:
            return category
    return "Other"

def scan_directory(directory):
    """Scan directory and categorize all files."""
    results = {}  # category -> list of files
    
    for item in os.listdir(directory):
        full_path = os.path.join(directory, item)
        
        # Skip directories for now
        if not os.path.isfile(full_path):
            continue
        
        # Skip hidden files
        if item.startswith("."):
            continue
        
        category = get_category(item)
        
        if category not in results:
            results[category] = []
        
        results[category].append({
            "name": item,
            "path": full_path,
            "size": os.path.getsize(full_path)
        })
    
    return results

# Run the scan
print("=== File Organizer v0.3 ===")
print(f"Scanning: {os.path.abspath(source_directory)}")
print()

results = scan_directory(source_directory)

# Display results by category
for category, files in sorted(results.items()):
    print(f"\n{category} ({len(files)} files)")
    print("-" * 40)
    for f in files:
        size_kb = f["size"] / 1024
        print(f"  {f['name']:30} {size_kb:>8.1f} KB")

# Summary
total_files = sum(len(files) for files in results.values())
print(f"\n{'=' * 40}")
print(f"Total: {total_files} files in {len(results)} categories")
```

---

## Key Takeaways

1. `for item in list` iterates through sequences
2. `os.listdir()` gets directory contents
3. `os.path.isfile()` and `os.path.isdir()` check item types
4. `os.path.join()` builds paths safely across platforms
5. `os.walk()` recursively traverses directory trees
6. `continue` skips to next iteration, `break` exits the loop

---

## Tomorrow's Preview

Day 4: Lists and data structures. We'll organize our scan results better and prepare for the actual file moving.

---

*Run the scanner on different directories. Try your Downloads folder (change target_directory to the full path).*
