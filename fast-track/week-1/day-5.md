# Week 1, Day 5: Functions - Making Code Reusable

**Goal**: Structure the organizer with clean functions and add file moving capability.

---

## The Concept (5 min)

Functions encapsulate logic for reuse. Python uses `def`.

```python
def greet(name):
    """Greet someone by name."""
    return f"Hello, {name}!"

message = greet("Alice")
print(message)  # "Hello, Alice!"
```

**Parameters and arguments**:
```python
# Required parameters
def move_file(source, destination):
    pass

# Default parameters
def move_file(source, destination, overwrite=False):
    pass

# Keyword arguments
move_file("a.txt", "folder/", overwrite=True)
move_file(source="a.txt", destination="folder/")

# *args - variable positional arguments
def process_files(*files):
    for f in files:
        print(f)

process_files("a.txt", "b.txt", "c.txt")

# **kwargs - variable keyword arguments
def configure(**options):
    for key, value in options.items():
        print(f"{key} = {value}")

configure(verbose=True, dry_run=False)
```

**Return values**:
```python
# Single return
def get_extension(filename):
    return filename.split(".")[-1] if "." in filename else ""

# Multiple returns (tuple unpacking)
def analyze_file(filename):
    name = filename.rsplit(".", 1)[0]
    ext = filename.rsplit(".", 1)[1] if "." in filename else ""
    return name, ext

name, ext = analyze_file("report.pdf")

# Early return for validation
def process_file(filename):
    if not filename:
        return None
    if filename.startswith("."):
        return None
    # Continue processing...
    return result
```

---

## Exercise 1: Function Fundamentals

Create `week-1/project/functions_practice.py`:

```python
"""
Function Practice
"""
import os

# 1. Basic function with docstring
def get_file_info(filepath):
    """
    Get basic information about a file.
    
    Args:
        filepath: Path to the file
        
    Returns:
        Dictionary with name, size, and extension
    """
    if not os.path.isfile(filepath):
        return None
    
    filename = os.path.basename(filepath)
    return {
        "name": filename,
        "size": os.path.getsize(filepath),
        "extension": filename.split(".")[-1] if "." in filename else ""
    }

# 2. Function with default parameter
def format_size(bytes, unit="KB"):
    """Convert bytes to specified unit."""
    divisors = {"B": 1, "KB": 1024, "MB": 1024**2, "GB": 1024**3}
    return bytes / divisors.get(unit, 1024)

# 3. Function that returns multiple values
def split_filename(filename):
    """Split filename into name and extension."""
    if "." in filename:
        parts = filename.rsplit(".", 1)
        return parts[0], parts[1]
    return filename, ""

# 4. Function with validation
def safe_move(source, dest, dry_run=True):
    """
    Safely move a file with validation.
    
    Args:
        source: Source file path
        dest: Destination path
        dry_run: If True, only print what would happen
        
    Returns:
        True if successful (or would be), False otherwise
    """
    # Validate source exists
    if not os.path.exists(source):
        print(f"ERROR: Source not found: {source}")
        return False
    
    # Check if destination exists
    if os.path.exists(dest):
        print(f"WARNING: Destination exists: {dest}")
        return False
    
    if dry_run:
        print(f"WOULD MOVE: {source} -> {dest}")
        return True
    else:
        # Actual move would happen here
        # shutil.move(source, dest)
        print(f"MOVED: {source} -> {dest}")
        return True

# Test the functions
print("=== Function Tests ===\n")

# Test get_file_info
info = get_file_info("functions_practice.py")
if info:
    print(f"File info: {info}")

# Test format_size
size_bytes = 1536000
print(f"{size_bytes} bytes = {format_size(size_bytes, 'KB'):.1f} KB")
print(f"{size_bytes} bytes = {format_size(size_bytes, 'MB'):.2f} MB")

# Test split_filename
name, ext = split_filename("report.final.pdf")
print(f"Name: {name}, Extension: {ext}")

# Test safe_move
safe_move("test.txt", "folder/test.txt", dry_run=True)
```

---

## Exercise 2: The Complete File Organizer

Create `week-1/project/organizer_v1.py` (the final Week 1 version):

```python
"""
File Organizer v1.0
Complete Week 1 implementation with all functions
"""
import os
import shutil
from datetime import datetime

# =============================================================================
# CONFIGURATION
# =============================================================================

CATEGORY_MAP = {
    "Documents": ["pdf", "doc", "docx", "txt", "rtf", "md", "odt"],
    "Code": ["py", "js", "java", "cpp", "h", "css", "html", "json", "xml"],
    "Images": ["jpg", "jpeg", "png", "gif", "bmp", "svg", "ico", "webp"],
    "Audio": ["mp3", "wav", "flac", "aac", "ogg", "wma"],
    "Video": ["mp4", "avi", "mov", "mkv", "wmv", "flv", "webm"],
    "Archives": ["zip", "tar", "gz", "rar", "7z", "bz2"],
    "Data": ["csv", "xlsx", "xls", "sql", "db", "yaml", "yml"],
}

# =============================================================================
# UTILITY FUNCTIONS
# =============================================================================

def get_extension(filename):
    """Extract lowercase extension from filename."""
    return filename.split(".")[-1].lower() if "." in filename else ""

def get_category(extension):
    """Determine category for a file extension."""
    for category, extensions in CATEGORY_MAP.items():
        if extension in extensions:
            return category
    return "Other" if extension else "Uncategorized"

def format_size(bytes):
    """Format bytes as human-readable string."""
    for unit in ["B", "KB", "MB", "GB"]:
        if bytes < 1024:
            return f"{bytes:.1f} {unit}"
        bytes /= 1024
    return f"{bytes:.1f} TB"

def is_hidden(filename):
    """Check if file is hidden (starts with dot)."""
    return filename.startswith(".")

# =============================================================================
# CORE FUNCTIONS
# =============================================================================

def scan_directory(directory):
    """
    Scan a directory and collect file information.
    
    Args:
        directory: Path to scan
        
    Returns:
        List of file dictionaries
    """
    files = []
    
    for item in os.listdir(directory):
        path = os.path.join(directory, item)
        
        # Skip directories and hidden files
        if not os.path.isfile(path) or is_hidden(item):
            continue
        
        ext = get_extension(item)
        files.append({
            "name": item,
            "path": path,
            "size": os.path.getsize(path),
            "extension": ext,
            "category": get_category(ext)
        })
    
    return files

def create_organization_plan(files, dest_base):
    """
    Create a plan for organizing files.
    
    Args:
        files: List of file dictionaries
        dest_base: Base destination directory
        
    Returns:
        List of move operations (source, destination)
    """
    plan = []
    
    for f in files:
        category_dir = os.path.join(dest_base, f["category"])
        dest_path = os.path.join(category_dir, f["name"])
        
        plan.append({
            "file": f,
            "source": f["path"],
            "destination": dest_path,
            "category_dir": category_dir
        })
    
    return plan

def execute_plan(plan, dry_run=True):
    """
    Execute the organization plan.
    
    Args:
        plan: List of move operations
        dry_run: If True, only show what would happen
        
    Returns:
        Dictionary with success/failure counts
    """
    results = {"moved": 0, "skipped": 0, "errors": 0}
    
    for operation in plan:
        source = operation["source"]
        dest = operation["destination"]
        category_dir = operation["category_dir"]
        
        try:
            if dry_run:
                print(f"  WOULD MOVE: {operation['file']['name']} -> {operation['file']['category']}/")
                results["moved"] += 1
            else:
                # Create category directory if needed
                os.makedirs(category_dir, exist_ok=True)
                
                # Handle existing files
                if os.path.exists(dest):
                    print(f"  SKIPPED (exists): {operation['file']['name']}")
                    results["skipped"] += 1
                    continue
                
                # Move the file
                shutil.move(source, dest)
                print(f"  MOVED: {operation['file']['name']} -> {operation['file']['category']}/")
                results["moved"] += 1
                
        except Exception as e:
            print(f"  ERROR: {operation['file']['name']} - {e}")
            results["errors"] += 1
    
    return results

def print_summary(files, plan):
    """Print a summary of the organization plan."""
    # Group by category
    by_category = {}
    for op in plan:
        cat = op["file"]["category"]
        if cat not in by_category:
            by_category[cat] = []
        by_category[cat].append(op["file"])
    
    print("\nOrganization Plan:")
    print("=" * 50)
    
    for category in sorted(by_category.keys()):
        cat_files = by_category[category]
        total_size = sum(f["size"] for f in cat_files)
        print(f"\n{category}/ ({len(cat_files)} files, {format_size(total_size)})")
        for f in sorted(cat_files, key=lambda x: x["name"]):
            print(f"  - {f['name']}")

# =============================================================================
# MAIN EXECUTION
# =============================================================================

def main():
    """Main entry point."""
    # Configuration
    source_dir = "."
    dest_dir = "./organized"
    dry_run = True  # Set to False to actually move files
    
    print("=" * 50)
    print("FILE ORGANIZER v1.0")
    print("=" * 50)
    print(f"Source: {os.path.abspath(source_dir)}")
    print(f"Destination: {os.path.abspath(dest_dir)}")
    print(f"Mode: {'DRY RUN' if dry_run else 'LIVE'}")
    
    # Scan
    print("\nScanning...")
    files = scan_directory(source_dir)
    print(f"Found {len(files)} files")
    
    if not files:
        print("No files to organize.")
        return
    
    # Plan
    plan = create_organization_plan(files, dest_dir)
    print_summary(files, plan)
    
    # Execute
    print("\n" + "=" * 50)
    print("Executing plan..." if not dry_run else "Dry run (no files moved):")
    print("=" * 50)
    
    results = execute_plan(plan, dry_run=dry_run)
    
    # Results
    print("\n" + "=" * 50)
    print("RESULTS")
    print("=" * 50)
    print(f"Files processed: {results['moved']}")
    print(f"Files skipped: {results['skipped']}")
    print(f"Errors: {results['errors']}")
    
    if dry_run:
        print("\nThis was a dry run. Set dry_run=False to actually move files.")

if __name__ == "__main__":
    main()
```

---

## Exercise 3: Test Your Organizer

1. Run with `dry_run=True` first (default)
2. Review the output
3. If it looks right, change `dry_run=False` and run again
4. Check the `organized/` folder

---

## Key Takeaways

1. Functions use `def name(parameters):` syntax
2. Docstrings (`"""..."""`) document what functions do
3. Default parameters make functions flexible
4. Return early for validation failures
5. `if __name__ == "__main__":` runs code only when script is executed directly
6. `shutil.move()` moves files, `os.makedirs()` creates directories

---

## Weekend Project

Days 6-7: Polish and extend your organizer:
- Add command-line arguments (source dir, dest dir, dry-run flag)
- Add a log file of operations
- Add undo capability (save moves to restore later)
- Handle duplicate filenames (add number suffix)

---

*You built a working file organizer in 5 days. That's real Python.*
