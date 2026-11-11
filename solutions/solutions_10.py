"""
SOLUTIONS 10: Working with Files
=================================
🏆 Total Points: 100 points
"""

import json
import csv
import datetime
import shutil

print("🎮 EXERCISE 1: Text File Writer (10 points)")
print("-" * 40)

# Write to file
with open("my_notes.txt", "w") as file:
    file.write("This is my first note\n")
    file.write("Python file handling is useful\n")
    file.write("I'm learning so much!\n")

# Read back
with open("my_notes.txt", "r") as file:
    content = file.read()
    print("File contents:")
    print(content)

print("✅ +10 points earned!")


print("\n\n🎮 EXERCISE 2: Shopping List Saver (15 points)")
print("-" * 40)

shopping_list = ["milk", "bread", "eggs", "butter", "cheese"]

# Save to file
with open("shopping_list.txt", "w") as file:
    for item in shopping_list:
        file.write(f"{item}\n")

# Read back
with open("shopping_list.txt", "r") as file:
    print("Shopping List:")
    for i, line in enumerate(file, 1):
        print(f"{i}. {line.strip()}")

print("\n✅ +15 points earned!")


print("\n\n🎮 EXERCISE 3: Log File Creator (15 points)")
print("-" * 40)

def log_message(message):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("app.log", "a") as file:
        file.write(f"[{timestamp}] {message}\n")

# Create log entries
log_message("Application started")
log_message("User logged in")
log_message("Data processed successfully")

# Read log
print("Log entries:")
with open("app.log", "r") as file:
    print(file.read())

print("✅ +15 points earned!")


print("\n\n🎮 EXERCISE 4: CSV Grade Exporter (20 points)")
print("-" * 40)

students = [
    {"name": "Alice", "math": 95, "science": 92, "english": 88},
    {"name": "Bob", "math": 87, "science": 85, "english": 90},
    {"name": "Charlie", "math": 92, "science": 88, "english": 85}
]

# Write CSV
with open("grades.csv", "w", newline="") as file:
    fieldnames = ["name", "math", "science", "english"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    
    writer.writeheader()
    writer.writerows(students)

# Read CSV
print("Grades from CSV:")
with open("grades.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        avg = (int(row["math"]) + int(row["science"]) + int(row["english"])) / 3
        print(f"{row['name']}: Math={row['math']}, Science={row['science']}, English={row['english']}, Avg={avg:.1f}")

print("\n✅ +20 points earned!")


print("\n\n🎮 EXERCISE 5: JSON Config Manager (20 points)")
print("-" * 40)

config = {
    "app_name": "MyApp",
    "version": "1.0.0",
    "settings": {
        "theme": "dark",
        "font_size": 14,
        "notifications": True
    }
}

# Save config
with open("config.json", "w") as file:
    json.dump(config, file, indent=2)

print("Original config saved")

# Load and modify
with open("config.json", "r") as file:
    loaded_config = json.load(file)

loaded_config["settings"]["theme"] = "light"

# Save updated config
with open("config.json", "w") as file:
    json.dump(loaded_config, file, indent=2)

print("Config updated:")
print(f"  Theme changed to: {loaded_config['settings']['theme']}")

print("\n✅ +20 points earned!")


print("\n\n🎮 EXERCISE 6: File Statistics (15 points)")
print("-" * 40)

# Create sample file
sample_text = """Python is awesome.
It's great for beginners.
You can do so much with it!"""

with open("sample.txt", "w") as file:
    file.write(sample_text)

# Calculate statistics
with open("sample.txt", "r") as file:
    lines = file.readlines()
    
line_count = len(lines)
word_count = sum(len(line.split()) for line in lines)
char_count = sum(len(line) for line in lines)

print("File Statistics:")
print(f"  Lines: {line_count}")
print(f"  Words: {word_count}")
print(f"  Characters: {char_count}")

print("\n✅ +15 points earned!")


print("\n\n🏆 BONUS CHALLENGE: Data Backup System (25 points)")
print("-" * 40)

# Create user data
user_data = {
    "name": "Alice",
    "email": "alice@example.com",
    "scores": [85, 92, 88, 95, 90]
}

try:
    # Save original
    with open("user_data.json", "w") as file:
        json.dump(user_data, file, indent=2)
    print("✓ Original data saved")
    
    # Create backup
    shutil.copy("user_data.json", "user_data_backup.json")
    print("✓ Backup created")
    
    # Modify original
    user_data["scores"].append(100)
    with open("user_data.json", "w") as file:
        json.dump(user_data, file, indent=2)
    print("✓ Data modified")
    
    # Restore from backup
    with open("user_data_backup.json", "r") as file:
        restored_data = json.load(file)
    
    with open("user_data.json", "w") as file:
        json.dump(restored_data, file, indent=2)
    print("✓ Data restored from backup")
    
    # Verify
    with open("user_data.json", "r") as file:
        final_data = json.load(file)
    
    print("\nVerification:")
    print(f"  Original scores: {[85, 92, 88, 95, 90]}")
    print(f"  Restored scores: {final_data['scores']}")
    
    if final_data['scores'] == [85, 92, 88, 95, 90]:
        print("  ✓ Restoration successful!")
    
    print("\n✅ +25 BONUS points earned!")
    
except Exception as e:
    print(f"Error: {e}")


print("\n\n" + "="*50)
print("🎊 CONGRATULATIONS!")
print("="*50)
print("📊 Total Points Earned: 100/100")
print("🏆 Achievement Unlocked: File Master!")
print("💡 Key Takeaways:")
print("   • Always use 'with' statement")
print("   • Handle FileNotFoundError")
print("   • JSON for structured data")
print("   • CSV for tabular data")
print("   • Append mode ('a') preserves existing content")
print("   • Always close files (with does this automatically)")
print("="*50)
