"""
LESSON 07: Functions
====================

What you'll learn:
- What functions are and why they're useful
- How to create your own functions
- Parameters and return values
- The difference between defining and calling functions
"""

# ============================================
# CONCEPT 1: What is a function?
# ============================================

# A function is like a recipe - a set of instructions you can reuse
# Instead of writing the same code over and over, write it once in a function

# Example: Without a function (repetitive)
print("Welcome, Alice!")
print("Welcome, Bob!")
print("Welcome, Charlie!")

# Example: With a function (reusable)
def greet(name):
    print(f"Welcome, {name}!")

greet("Alice")
greet("Bob")
greet("Charlie")

# ============================================
# CONCEPT 2: Defining vs Calling
# ============================================

# DEFINING a function = Creating the recipe
# Use 'def' keyword, give it a name, specify parameters
def say_hello(person):  # ← This is the DEFINITION (the recipe)
    print(f"Hello, {person}!")

# CALLING a function = Using the recipe
say_hello("World")  # ← This is the CALL (using the recipe)

# ❌ COMMON MISTAKE: Trying to define with actual values
# def say_hello("World"):  # WRONG! Use placeholder names in definition
#     print(f"Hello, World!")

# ============================================
# CONCEPT 3: Parameters (inputs)
# ============================================

# Functions can take multiple inputs (parameters)
def introduce(name, age, city):
    print(f"Hi, I'm {name}. I'm {age} years old and live in {city}.")

introduce("Alice", 25, "Seattle")
introduce("Bob", 30, "Portland")

# ============================================
# CONCEPT 4: Return values (outputs)
# ============================================

# Functions can give back a result using 'return'
def add_numbers(a, b):
    result = a + b
    return result  # Send the answer back

# Store the returned value
total = add_numbers(5, 3)
print(f"5 + 3 = {total}")

# Use the returned value directly
print(f"10 + 20 = {add_numbers(10, 20)}")

# ============================================
# CONCEPT 5: Functions without return
# ============================================

# Some functions do something but don't return a value
def print_banner(message):
    print("=" * 40)
    print(message)
    print("=" * 40)

print_banner("Welcome to Python!")

# ============================================
# CONCEPT 6: The safe_divide example
# ============================================

# This is the function we learned about!
def safe_divide(a, b):
    try:
        result = a / b
        return result
    except ZeroDivisionError:
        return "Error: Division by zero"

# Using the function
print("\nSafe Division Examples:")
print(f"10 / 2 = {safe_divide(10, 2)}")
print(f"10 / 0 = {safe_divide(10, 0)}")  # Handles error gracefully

# ============================================
# CONCEPT 7: Default parameters
# ============================================

# You can give parameters default values
def greet_with_title(name, title="Friend"):
    print(f"Hello, {title} {name}!")

greet_with_title("Alice")              # Uses default "Friend"
greet_with_title("Bob", "Dr.")         # Uses provided "Dr."

# ============================================
# CONCEPT 8: Why use functions?
# ============================================

print("\n" + "="*50)
print("WHY USE FUNCTIONS?")
print("="*50)
print("1. REUSABILITY - Write once, use many times")
print("2. ORGANIZATION - Keep code neat and logical")
print("3. TESTING - Easy to test small pieces")
print("4. MAINTENANCE - Fix bugs in one place")
print("5. READABILITY - Code is easier to understand")
print("="*50)

# ============================================
# TRY IT YOURSELF
# ============================================

print("\nNow try creating your own functions!")
print("Modify the examples above and see what happens")
