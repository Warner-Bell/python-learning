"""
LESSON 01: Variables and Data Types
====================================

What you'll learn:
- What variables are and how to use them
- Different types of data in Python
- How to check what type something is
"""

# ============================================
# CONCEPT 1: Variables are like labeled boxes
# ============================================

# Think of a variable as a box with a label on it
# You can put things in the box and get them out later

name = "Alice"          # A box labeled "name" containing text
age = 25                # A box labeled "age" containing a number
is_student = True       # A box labeled "is_student" containing True/False

print("Name:", name)
print("Age:", age)
print("Is student?", is_student)

# ============================================
# CONCEPT 2: Different types of data
# ============================================

# STRING (str) - Text, always in quotes
greeting = "Hello, World!"
city = 'Seattle'  # Single or double quotes both work

# INTEGER (int) - Whole numbers
count = 42
temperature = -5

# FLOAT - Decimal numbers
price = 19.99
pi = 3.14159

# BOOLEAN (bool) - True or False
is_raining = True
is_sunny = False

# ============================================
# CONCEPT 3: Checking types
# ============================================

# Use type() to see what kind of data you have
print("\nData Types:")
print(type(greeting))      # <class 'str'>
print(type(count))         # <class 'int'>
print(type(price))         # <class 'float'>
print(type(is_raining))    # <class 'bool'>

# ============================================
# CONCEPT 4: Variables can change
# ============================================

score = 0
print("\nStarting score:", score)

score = 10  # Changed the value
print("New score:", score)

score = score + 5  # Use the old value to calculate new value
print("Final score:", score)

# ============================================
# CONCEPT 5: Naming rules
# ============================================

# ✅ GOOD variable names:
user_name = "Bob"
total_price = 100
is_valid = True

# ❌ BAD variable names (will cause errors):
# 2fast = "car"        # Can't start with number
# my-name = "Sue"      # Can't use dashes
# class = "Python"     # Can't use reserved words

# ============================================
# TRY IT YOURSELF
# ============================================

print("\n" + "="*50)
print("Now try modifying the code above!")
print("Change the values and run the file again")
print("="*50)
