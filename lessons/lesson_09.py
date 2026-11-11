"""
LESSON 09: Dictionaries and Data Structures
============================================

What you'll learn:
- What dictionaries are and when to use them
- Creating and accessing dictionary data
- Dictionary methods and operations
- Nested data structures
- Real-world data modeling
"""

# ============================================
# CONCEPT 1: What is a Dictionary?
# ============================================

# A dictionary stores key-value pairs
# Think of it like a real dictionary: word → definition
# Or a phone book: name → phone number

# Creating dictionaries
person = {
    "name": "Alice",
    "age": 25,
    "city": "Seattle"
}

print("Person dictionary:")
print(person)

# Empty dictionary
empty_dict = {}
also_empty = dict()

# ============================================
# CONCEPT 2: Accessing Values
# ============================================

# Use keys to get values (like looking up a word)

print("\nAccessing values:")
print(f"Name: {person['name']}")
print(f"Age: {person['age']}")

# Safe access with .get() (doesn't crash if key missing)
print(f"Email: {person.get('email', 'Not provided')}")

# ============================================
# CONCEPT 3: Adding and Modifying
# ============================================

# Add new key-value pair
person["email"] = "alice@example.com"
print("\nAfter adding email:")
print(person)

# Modify existing value
person["age"] = 26
print("\nAfter birthday:")
print(person)

# Add multiple at once
person.update({"phone": "555-1234", "job": "Engineer"})
print("\nAfter update:")
print(person)

# ============================================
# CONCEPT 4: Removing Items
# ============================================

# Remove by key
del person["phone"]
print("\nAfter deleting phone:")
print(person)

# Remove and get value
email = person.pop("email")
print(f"\nRemoved email: {email}")
print(person)

# Clear everything
# person.clear()  # Makes it empty {}

# ============================================
# CONCEPT 5: Dictionary Methods
# ============================================

user = {
    "username": "alice123",
    "email": "alice@example.com",
    "age": 25
}

print("\nDictionary methods:")

# Get all keys
print(f"Keys: {list(user.keys())}")

# Get all values
print(f"Values: {list(user.values())}")

# Get key-value pairs
print(f"Items: {list(user.items())}")

# Check if key exists
if "email" in user:
    print("Email exists!")

# ============================================
# CONCEPT 6: Looping Through Dictionaries
# ============================================

scores = {
    "Alice": 95,
    "Bob": 87,
    "Charlie": 92
}

print("\nLooping through dictionary:")

# Loop through keys
for name in scores:
    print(f"{name}: {scores[name]}")

# Loop through keys explicitly
for name in scores.keys():
    print(f"{name}")

# Loop through values
for score in scores.values():
    print(f"Score: {score}")

# Loop through both (best way!)
for name, score in scores.items():
    print(f"{name} scored {score}")

# ============================================
# CONCEPT 7: Nested Dictionaries
# ============================================

# Dictionaries can contain other dictionaries

users = {
    "alice": {
        "email": "alice@example.com",
        "age": 25,
        "city": "Seattle"
    },
    "bob": {
        "email": "bob@example.com",
        "age": 30,
        "city": "Portland"
    }
}

print("\nNested dictionary:")
print(f"Alice's email: {users['alice']['email']}")
print(f"Bob's city: {users['bob']['city']}")

# ============================================
# CONCEPT 8: Lists of Dictionaries
# ============================================

# Common pattern: list of similar items

products = [
    {"name": "Laptop", "price": 999.99, "stock": 5},
    {"name": "Mouse", "price": 29.99, "stock": 15},
    {"name": "Keyboard", "price": 79.99, "stock": 8}
]

print("\nProducts:")
for product in products:
    print(f"{product['name']}: ${product['price']} ({product['stock']} in stock)")

# ============================================
# CONCEPT 9: Real-World Examples
# ============================================

print("\n" + "="*50)
print("REAL-WORLD EXAMPLES")
print("="*50)

# Example 1: User profile
user_profile = {
    "username": "alice123",
    "email": "alice@example.com",
    "full_name": "Alice Smith",
    "age": 25,
    "premium": True,
    "login_count": 42
}

print("\nUser Profile:")
for key, value in user_profile.items():
    print(f"{key}: {value}")

# Example 2: Shopping cart
cart = {
    "items": [
        {"name": "Laptop", "price": 999.99, "quantity": 1},
        {"name": "Mouse", "price": 29.99, "quantity": 2}
    ],
    "subtotal": 0,
    "tax": 0,
    "total": 0
}

# Calculate totals
for item in cart["items"]:
    cart["subtotal"] += item["price"] * item["quantity"]

cart["tax"] = cart["subtotal"] * 0.08
cart["total"] = cart["subtotal"] + cart["tax"]

print("\nShopping Cart:")
for item in cart["items"]:
    print(f"{item['name']} x{item['quantity']}: ${item['price'] * item['quantity']:.2f}")
print(f"Subtotal: ${cart['subtotal']:.2f}")
print(f"Tax: ${cart['tax']:.2f}")
print(f"Total: ${cart['total']:.2f}")

# Example 3: Word counter
text = "hello world hello python world"
word_count = {}

for word in text.split():
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

print("\nWord count:")
for word, count in word_count.items():
    print(f"'{word}': {count}")

# Example 4: Grade book
gradebook = {
    "Alice": [85, 92, 88, 95],
    "Bob": [78, 85, 80, 88],
    "Charlie": [92, 95, 90, 93]
}

print("\nGrade averages:")
for student, grades in gradebook.items():
    average = sum(grades) / len(grades)
    print(f"{student}: {average:.1f}")

# Example 5: Configuration settings
config = {
    "app_name": "MyApp",
    "version": "1.0.0",
    "debug": True,
    "database": {
        "host": "localhost",
        "port": 5432,
        "name": "mydb"
    },
    "features": {
        "dark_mode": True,
        "notifications": False
    }
}

print("\nApp configuration:")
print(f"App: {config['app_name']} v{config['version']}")
print(f"Database: {config['database']['host']}:{config['database']['port']}")
print(f"Dark mode: {config['features']['dark_mode']}")

# ============================================
# CONCEPT 10: Common Patterns
# ============================================

print("\n" + "="*50)
print("COMMON PATTERNS")
print("="*50)

# Pattern 1: Default values
data = {"name": "Alice"}
age = data.get("age", 0)  # Returns 0 if 'age' not found
print(f"\nAge with default: {age}")

# Pattern 2: Counting occurrences
items = ["apple", "banana", "apple", "orange", "banana", "apple"]
counts = {}
for item in items:
    counts[item] = counts.get(item, 0) + 1
print(f"\nItem counts: {counts}")

# Pattern 3: Grouping data
students = [
    {"name": "Alice", "grade": "A"},
    {"name": "Bob", "grade": "B"},
    {"name": "Charlie", "grade": "A"}
]

by_grade = {}
for student in students:
    grade = student["grade"]
    if grade not in by_grade:
        by_grade[grade] = []
    by_grade[grade].append(student["name"])

print(f"\nStudents by grade: {by_grade}")

# Pattern 4: Merging dictionaries
dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}
merged = {**dict1, **dict2}  # Python 3.5+
print(f"\nMerged: {merged}")

# ============================================
# KEY TAKEAWAYS
# ============================================

print("\n" + "="*50)
print("KEY TAKEAWAYS")
print("="*50)
print("✓ Dictionaries store key-value pairs")
print("✓ Access with dict[key] or dict.get(key)")
print("✓ Add/modify: dict[key] = value")
print("✓ Remove: del dict[key] or dict.pop(key)")
print("✓ Loop with .items() for key and value")
print("✓ Check existence with 'key in dict'")
print("✓ Use .get(key, default) for safe access")
print("✓ Dictionaries are unordered (before Python 3.7)")
print("✓ Keys must be immutable (strings, numbers)")
print("✓ Great for structured data and lookups")
print("="*50)
