"""
LESSON 10: Working with Files
==============================

What you'll learn:
- Reading from files
- Writing to files
- File modes and operations
- Working with CSV and JSON
- Best practices for file handling
"""

# ============================================
# CONCEPT 1: Why Work with Files?
# ============================================

# Files let you:
# - Save data permanently (survives program restart)
# - Share data between programs
# - Process large datasets
# - Create logs and reports

# ============================================
# CONCEPT 2: Reading Files
# ============================================

# Basic file reading
try:
    # Open file
    file = open("example.txt", "r")  # "r" = read mode
    content = file.read()  # Read entire file
    file.close()  # Always close!
    print("File content:", content)
except FileNotFoundError:
    print("File not found")

# Better way: with statement (auto-closes)
try:
    with open("example.txt", "r") as file:
        content = file.read()
        print("\nWith statement:", content)
except FileNotFoundError:
    print("File not found - that's okay for this demo")

# ============================================
# CONCEPT 3: Different Ways to Read
# ============================================

# Read entire file
# content = file.read()

# Read one line
# line = file.readline()

# Read all lines into list
# lines = file.readlines()

# Read line by line (memory efficient)
# for line in file:
#     print(line)

# ============================================
# CONCEPT 4: Writing Files
# ============================================

# Write mode "w" - creates new or overwrites
with open("output.txt", "w") as file:
    file.write("Hello, World!\n")
    file.write("This is line 2\n")

print("\nWrote to output.txt")

# Append mode "a" - adds to end
with open("output.txt", "a") as file:
    file.write("This is appended\n")

print("Appended to output.txt")

# ============================================
# CONCEPT 5: File Modes
# ============================================

# "r"  - Read (default)
# "w"  - Write (overwrites!)
# "a"  - Append (adds to end)
# "r+" - Read and write
# "w+" - Write and read (overwrites!)
# "a+" - Append and read

# ============================================
# CONCEPT 6: Working with CSV Files
# ============================================

import csv

# Writing CSV
data = [
    ["Name", "Age", "City"],
    ["Alice", "25", "Seattle"],
    ["Bob", "30", "Portland"],
    ["Charlie", "35", "Denver"]
]

with open("people.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(data)

print("\nWrote CSV file")

# Reading CSV
with open("people.csv", "r") as file:
    reader = csv.reader(file)
    print("\nCSV contents:")
    for row in reader:
        print(row)

# CSV with dictionaries (better!)
with open("people.csv", "r") as file:
    reader = csv.DictReader(file)
    print("\nCSV as dictionaries:")
    for row in reader:
        print(f"{row['Name']} is {row['Age']} years old")

# ============================================
# CONCEPT 7: Working with JSON
# ============================================

import json

# Python dict to JSON file
user_data = {
    "name": "Alice",
    "age": 25,
    "email": "alice@example.com",
    "premium": True,
    "scores": [85, 92, 88]
}

# Write JSON
with open("user.json", "w") as file:
    json.dump(user_data, file, indent=2)  # indent makes it pretty

print("\nWrote JSON file")

# Read JSON
with open("user.json", "r") as file:
    loaded_data = json.load(file)
    print("\nLoaded from JSON:")
    print(loaded_data)

# ============================================
# CONCEPT 8: Real-World Examples
# ============================================

print("\n" + "="*50)
print("REAL-WORLD EXAMPLES")
print("="*50)

# Example 1: Save user preferences
preferences = {
    "theme": "dark",
    "font_size": 14,
    "notifications": True
}

with open("preferences.json", "w") as file:
    json.dump(preferences, file)

print("\nSaved preferences")

# Example 2: Log file
import datetime

def log_message(message):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("app.log", "a") as file:
        file.write(f"[{timestamp}] {message}\n")

log_message("Application started")
log_message("User logged in")
print("\nWrote to log file")

# Example 3: Process large file line by line
def count_words_in_file(filename):
    try:
        word_count = 0
        with open(filename, "r") as file:
            for line in file:
                words = line.split()
                word_count += len(words)
        return word_count
    except FileNotFoundError:
        return 0

# Example 4: Save and load shopping cart
cart = {
    "items": [
        {"name": "Laptop", "price": 999.99},
        {"name": "Mouse", "price": 29.99}
    ],
    "total": 1029.98
}

# Save cart
with open("cart.json", "w") as file:
    json.dump(cart, file, indent=2)

# Load cart
with open("cart.json", "r") as file:
    loaded_cart = json.load(file)
    print("\nLoaded cart:")
    for item in loaded_cart["items"]:
        print(f"- {item['name']}: ${item['price']}")

# Example 5: Export data to CSV
students = [
    {"name": "Alice", "grade": 95, "subject": "Math"},
    {"name": "Bob", "grade": 87, "subject": "Math"},
    {"name": "Charlie", "grade": 92, "subject": "Math"}
]

with open("grades.csv", "w", newline="") as file:
    fieldnames = ["name", "grade", "subject"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    
    writer.writeheader()  # Write column names
    writer.writerows(students)

print("\nExported grades to CSV")

# ============================================
# CONCEPT 9: Error Handling with Files
# ============================================

def safe_read_file(filename):
    try:
        with open(filename, "r") as file:
            return file.read()
    except FileNotFoundError:
        return f"Error: File '{filename}' not found"
    except PermissionError:
        return f"Error: No permission to read '{filename}'"
    except Exception as e:
        return f"Error: {e}"

print(f"\nReading file: {safe_read_file('output.txt')[:50]}...")

# ============================================
# CONCEPT 10: Best Practices
# ============================================

print("\n" + "="*50)
print("BEST PRACTICES")
print("="*50)

# ✓ Always use 'with' statement
with open("file.txt", "w") as f:
    f.write("Auto-closes!")

# ✓ Handle errors
try:
    with open("file.txt", "r") as f:
        content = f.read()
except FileNotFoundError:
    print("File not found")

# ✓ Use appropriate mode
# "r" for reading, "w" for writing, "a" for appending

# ✓ Use JSON for structured data
data = {"key": "value"}
with open("data.json", "w") as f:
    json.dump(data, f)

# ✓ Use CSV for tabular data
# Better than parsing text files manually

# ✓ Process large files line by line
# Don't load entire file into memory

# ============================================
# KEY TAKEAWAYS
# ============================================

print("\n" + "="*50)
print("KEY TAKEAWAYS")
print("="*50)
print("✓ Use 'with open()' to auto-close files")
print("✓ Modes: 'r' read, 'w' write, 'a' append")
print("✓ .read() gets entire file")
print("✓ .readline() gets one line")
print("✓ .readlines() gets list of lines")
print("✓ Loop through file for large files")
print("✓ Use csv module for CSV files")
print("✓ Use json module for JSON files")
print("✓ Always handle FileNotFoundError")
print("✓ JSON for structured data, CSV for tables")
print("="*50)
