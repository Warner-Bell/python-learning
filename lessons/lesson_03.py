"""
LESSON 03: Strings and Text Manipulation
=========================================

What you'll learn:
- How to work with text (strings) in Python
- Combining and formatting text
- Useful string methods
- Real-world text processing
"""

# ============================================
# CONCEPT 1: What are Strings?
# ============================================

# A string is text - anything in quotes
# Think of it as a "string" of characters

name = "Alice"
city = 'Seattle'  # Single or double quotes both work
message = "Hello, World!"

print("String examples:")
print(name)
print(city)
print(message)

# ============================================
# CONCEPT 2: Combining Strings (Concatenation)
# ============================================

# Method 1: Using + to join strings
first_name = "John"
last_name = "Doe"
full_name = first_name + " " + last_name  # Don't forget the space!
print("\nFull name:", full_name)

# Method 2: Using f-strings (BEST WAY - most readable)
age = 25
greeting = f"Hello, my name is {first_name} and I'm {age} years old"
print(greeting)

# Method 3: Using .format() (older way)
message = "My name is {} and I live in {}".format(name, city)
print(message)

# ============================================
# CONCEPT 3: String Methods (Built-in Tools)
# ============================================

text = "  Hello, Python World!  "

# Upper and lower case
print("\nCase methods:")
print(text.upper())      # "  HELLO, PYTHON WORLD!  "
print(text.lower())      # "  hello, python world!  "
print(text.title())      # "  Hello, Python World!  "

# Remove extra spaces
print("\nSpace methods:")
print(text.strip())      # "Hello, Python World!" (removes spaces from ends)
print(text.lstrip())     # "Hello, Python World!  " (left side only)
print(text.rstrip())     # "  Hello, Python World!" (right side only)

# Replace text
print("\nReplace method:")
new_text = text.replace("Python", "JavaScript")
print(new_text)  # "  Hello, JavaScript World!  "

# Split into parts
print("\nSplit method:")
words = "apple,banana,orange".split(",")
print(words)  # ['apple', 'banana', 'orange']

# ============================================
# CONCEPT 4: String Information
# ============================================

email = "user@example.com"

# Check what's in the string
print("\nString checks:")
print(f"Starts with 'user': {email.startswith('user')}")  # True
print(f"Ends with '.com': {email.endswith('.com')}")      # True
print(f"Contains '@': {'@' in email}")                     # True

# Get string length
print(f"Email length: {len(email)} characters")

# ============================================
# CONCEPT 5: Accessing Parts of Strings
# ============================================

word = "Python"

# Get individual characters (starts at 0!)
print("\nAccessing characters:")
print(f"First character: {word[0]}")   # 'P'
print(f"Second character: {word[1]}")  # 'y'
print(f"Last character: {word[-1]}")   # 'n' (negative counts from end)

# Get slices (portions)
print("\nSlicing:")
print(f"First 3 characters: {word[0:3]}")  # 'Pyt'
print(f"From index 2 onward: {word[2:]}")  # 'thon'
print(f"Up to index 4: {word[:4]}")        # 'Pyth'

# ============================================
# CONCEPT 6: Multi-line Strings
# ============================================

# Use triple quotes for multiple lines
long_text = """
This is a long message
that spans multiple lines.
Very useful for emails or descriptions!
"""
print(long_text)

# ============================================
# CONCEPT 7: Escape Characters
# ============================================

# Special characters need a backslash
print("\nEscape characters:")
print("Line 1\nLine 2")           # \n = new line
print("Column1\tColumn2")          # \t = tab
print("She said, \"Hello!\"")     # \" = quote inside string
print("Path: C:\\Users\\Alice")   # \\ = actual backslash

# ============================================
# CONCEPT 8: Real-World Examples
# ============================================

print("\n" + "="*50)
print("REAL-WORLD EXAMPLES")
print("="*50)

# Example 1: Format user input
user_input = "  JOHN DOE  "
cleaned_name = user_input.strip().title()
print(f"\nRaw input: '{user_input}'")
print(f"Cleaned: '{cleaned_name}'")

# Example 2: Email validation
email = "user@example.com"
if "@" in email and "." in email:
    print(f"\n'{email}' looks like a valid email")
else:
    print(f"\n'{email}' doesn't look valid")

# Example 3: Create a username from full name
full_name = "Alice Marie Smith"
username = full_name.lower().replace(" ", ".")
print(f"\nFull name: {full_name}")
print(f"Username: {username}")

# Example 4: Parse CSV data
csv_line = "John,Doe,30,Seattle"
parts = csv_line.split(",")
print(f"\nCSV: {csv_line}")
print(f"First name: {parts[0]}")
print(f"Last name: {parts[1]}")
print(f"Age: {parts[2]}")
print(f"City: {parts[3]}")

# Example 5: Build a formatted message
name = "Alice"
balance = 1234.56
message = f"""
Dear {name},

Your current account balance is: ${balance:.2f}

Thank you for banking with us!
"""
print(message)

# ============================================
# CONCEPT 9: Common String Patterns
# ============================================

print("\n" + "="*50)
print("COMMON PATTERNS")
print("="*50)

# Pattern 1: Check if string is empty
text = ""
if text:
    print("Text has content")
else:
    print("Text is empty")

# Pattern 2: Join list items into string
items = ["apple", "banana", "orange"]
shopping_list = ", ".join(items)
print(f"\nShopping list: {shopping_list}")

# Pattern 3: Count occurrences
sentence = "How much wood would a woodchuck chuck"
count = sentence.lower().count("wood")
print(f"\n'{sentence}'")
print(f"Contains 'wood' {count} times")

# Pattern 4: Find position
text = "Hello, World!"
position = text.find("World")
print(f"\n'{text}'")
print(f"'World' starts at position {position}")

# ============================================
# KEY TAKEAWAYS
# ============================================

print("\n" + "="*50)
print("KEY TAKEAWAYS")
print("="*50)
print("✓ Strings are text in quotes")
print("✓ Use f-strings for formatting: f'Hello {name}'")
print("✓ .strip() removes extra spaces")
print("✓ .upper() .lower() .title() change case")
print("✓ .split() breaks string into list")
print("✓ .replace() swaps text")
print("✓ 'in' checks if text contains something")
print("✓ len() gets string length")
print("✓ [0] gets first character (starts at 0!)")
print("="*50)
