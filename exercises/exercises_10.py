"""
EXERCISES 10: Working with Files
=================================

Master file operations and data persistence!
🎯 Points available: 100 points
"""

print("🎮 EXERCISE 1: Text File Writer (10 points)")
print("-" * 40)
# TODO: Create a file called "my_notes.txt"
# Write 3 lines of text to it
# Read it back and print the contents

# YOUR CODE HERE:


print("\n\n🎮 EXERCISE 2: Shopping List Saver (15 points)")
print("-" * 40)
# TODO: Create a shopping list
# Save it to "shopping_list.txt" (one item per line)
# Read it back and print numbered list
# shopping_list = ["milk", "bread", "eggs", "butter", "cheese"]

# YOUR CODE HERE:


print("\n\n🎮 EXERCISE 3: Log File Creator (15 points)")
print("-" * 40)
# TODO: Create a simple log system
# Write 3 log entries to "app.log" with timestamps
# Format: "[2025-11-07 10:30:00] User logged in"
# Use append mode so logs don't get overwritten
# Hint: import datetime

# YOUR CODE HERE:


print("\n\n🎮 EXERCISE 4: CSV Grade Exporter (20 points)")
print("-" * 40)
# TODO: Export student grades to CSV
# students = [
#     {"name": "Alice", "math": 95, "science": 92, "english": 88},
#     {"name": "Bob", "math": 87, "science": 85, "english": 90},
#     {"name": "Charlie", "math": 92, "science": 88, "english": 85}
# ]
# Save to "grades.csv" with headers
# Read it back and print

# YOUR CODE HERE:


print("\n\n🎮 EXERCISE 5: JSON Config Manager (20 points)")
print("-" * 40)
# TODO: Create app configuration
# config = {
#     "app_name": "MyApp",
#     "version": "1.0.0",
#     "settings": {
#         "theme": "dark",
#         "font_size": 14,
#         "notifications": True
#     }
# }
# Save to "config.json"
# Load it back and modify theme to "light"
# Save the updated config

# YOUR CODE HERE:


print("\n\n🎮 EXERCISE 6: File Statistics (15 points)")
print("-" * 40)
# TODO: Create a text file with multiple lines
# Count: total lines, total words, total characters
# Print statistics
# Hint: Use .split() to count words

# YOUR CODE HERE:


print("\n\n🏆 BONUS CHALLENGE: Data Backup System (25 points)")
print("-" * 40)
# TODO: Create a simple backup system
# 1. Create user data (dictionary with name, email, scores list)
# 2. Save to "user_data.json"
# 3. Create a backup copy "user_data_backup.json"
# 4. Modify original data
# 5. Restore from backup
# 6. Verify restoration worked
# Handle all errors gracefully!

# YOUR CODE HERE:


print("\n\n" + "="*50)
print("🎯 Check solutions_10.py for answers!")
print("💡 Tip: Always use 'with' statement for files!")
print("⚠️  Remember to handle FileNotFoundError!")
print("="*50)
