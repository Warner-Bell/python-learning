# Week 1, Day 2: Conditionals - Teaching Your Script to Decide

**Goal**: Add decision-making logic to detect and categorize file types.

---

## The Concept (5 min)

Python uses `if`, `elif`, `else` for branching logic. Indentation matters.

```python
extension = "pdf"

if extension == "pdf":
    category = "Documents"
elif extension == "py":
    category = "Code"
elif extension in ["jpg", "png", "gif"]:
    category = "Images"
else:
    category = "Other"

print(f"Category: {category}")
```

**Comparison operators**:
```python
x == y   # Equal
x != y   # Not equal
x > y    # Greater than
x < y    # Less than
x >= y   # Greater or equal
x <= y   # Less or equal
```

**Logical operators**:
```python
if size > 100 and extension == "zip":
    print("Large archive")

if extension == "tmp" or extension == "bak":
    print("Temporary file")

if not is_hidden:
    print("Visible file")
```

**Membership testing**:
```python
# Check if item is in a list
if extension in ["jpg", "png", "gif", "bmp"]:
    category = "Images"

# Check if substring is in string
if "report" in filename:
    is_report = True
```

---

## Exercise 1: File Type Detector

Create `week-1/project/detector.py`:

```python
"""
File Type Detector
Categorizes files based on extension
"""

# Test files - we'll loop through these tomorrow
test_files = [
    "report.pdf",
    "script.py",
    "photo.jpg",
    "data.csv",
    "notes.txt",
    "archive.zip",
    "mystery"
]

# For now, test with one file
filename = "report.pdf"

# Extract extension (handle files without extensions)
if "." in filename:
    extension = filename.split(".")[-1].lower()
else:
    extension = ""

# Categorize
if extension in ["pdf", "doc", "docx", "txt"]:
    category = "Documents"
elif extension in ["py", "js", "java", "cpp", "h"]:
    category = "Code"
elif extension in ["jpg", "jpeg", "png", "gif", "bmp"]:
    category = "Images"
elif extension in ["mp3", "wav", "flac"]:
    category = "Audio"
elif extension in ["mp4", "avi", "mov", "mkv"]:
    category = "Video"
elif extension in ["zip", "tar", "gz", "rar"]:
    category = "Archives"
elif extension in ["csv", "json", "xml", "yaml"]:
    category = "Data"
elif extension == "":
    category = "No Extension"
else:
    category = "Other"

print(f"File: {filename}")
print(f"Extension: {extension if extension else 'none'}")
print(f"Category: {category}")
```

Run it. Then change `filename` to different test files and run again.

---

## Exercise 2: Add Size-Based Logic

Extend your detector with size considerations:

```python
# Add after the category assignment

# Simulated file size (we'll get real sizes later)
file_size_mb = 150.5

# Size classification
if file_size_mb > 1000:
    size_class = "Huge (>1GB)"
    action = "Review before moving"
elif file_size_mb > 100:
    size_class = "Large (>100MB)"
    action = "Move to archive"
elif file_size_mb > 10:
    size_class = "Medium (>10MB)"
    action = "Normal processing"
else:
    size_class = "Small (<10MB)"
    action = "Quick move"

print(f"Size: {file_size_mb} MB ({size_class})")
print(f"Recommended action: {action}")
```

---

## Exercise 3: Update the Organizer

Update `week-1/project/organizer.py` with a categorize function:

```python
"""
File Organizer v0.2
Day 2: Added file categorization
"""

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

def get_category(filename):
    """Determine category for a file based on extension."""
    # Extract extension
    if "." in filename:
        ext = filename.split(".")[-1].lower()
    else:
        return "No Extension"
    
    # Find matching category
    for category, extensions in CATEGORY_MAP.items():
        if ext in extensions:
            return category
    
    return "Other"

# Test the function
test_files = ["report.pdf", "main.py", "photo.jpg", "data.csv", "mystery"]

print("=== File Organizer v0.2 ===")
print(f"Source: {source_directory}")
print()
print("Category Detection Test:")
print("-" * 30)

for filename in test_files:
    category = get_category(filename)
    print(f"{filename:20} -> {category}")
```

---

## Key Takeaways

1. `if/elif/else` chains handle multiple conditions
2. `in` operator checks membership in lists/strings
3. `.lower()` normalizes case for reliable comparisons
4. Dictionaries can map categories to lists of extensions
5. Functions (`def`) let you reuse logic

---

## Tomorrow's Preview

Day 3: Loops. We'll scan actual directories and process every file, not just test data.

Your organizer will learn to walk through folders and find real files.

---

*Change the test files. Add new extensions to CATEGORY_MAP. See what breaks.*
