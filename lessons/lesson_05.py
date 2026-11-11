"""
LESSON 05: Conditional Statements (if/else)
============================================

What you'll learn:
- How to make decisions in your code
- if, elif, else statements
- Comparison and logical operators
- Real-world decision-making patterns
"""

# ============================================
# CONCEPT 1: Basic if Statement
# ============================================

# An 'if' statement lets your code make decisions
# Think of it like: "IF this is true, THEN do that"

age = 18

if age >= 18:
    print("You can vote!")

# The code inside only runs if the condition is True

# ============================================
# CONCEPT 2: if-else Statement
# ============================================

# 'else' handles what happens when condition is False
# Think: "IF this, THEN that, OTHERWISE do this"

temperature = 65

if temperature > 70:
    print("It's warm outside")
else:
    print("It's cool outside")

# ============================================
# CONCEPT 3: if-elif-else Chain
# ============================================

# 'elif' (else if) lets you check multiple conditions
# Think: "IF this, OR IF that, OR IF that, OTHERWISE..."

score = 85

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

print(f"Score {score} = Grade {grade}")

# ============================================
# CONCEPT 4: Comparison Operators
# ============================================

# These compare values and return True or False

x = 10
y = 5

print("\nComparison operators:")
print(f"{x} == {y}: {x == y}")   # Equal to (False)
print(f"{x} != {y}: {x != y}")   # Not equal to (True)
print(f"{x} > {y}: {x > y}")     # Greater than (True)
print(f"{x} < {y}: {x < y}")     # Less than (False)
print(f"{x} >= {y}: {x >= y}")   # Greater or equal (True)
print(f"{x} <= {y}: {x <= y}")   # Less or equal (False)

# ============================================
# CONCEPT 5: Logical Operators
# ============================================

# Combine multiple conditions

age = 25
has_license = True

# AND - both must be True
if age >= 18 and has_license:
    print("\nYou can drive!")

# OR - at least one must be True
is_weekend = True
is_holiday = False

if is_weekend or is_holiday:
    print("No work today!")

# NOT - reverses True/False
is_raining = False

if not is_raining:
    print("Let's go outside!")

# ============================================
# CONCEPT 6: Nested if Statements
# ============================================

# You can put if statements inside other if statements

has_ticket = True
has_id = True
age = 20

if has_ticket:
    if age >= 18:
        if has_id:
            print("\nWelcome to the concert!")
        else:
            print("Need ID to enter")
    else:
        print("Must be 18+")
else:
    print("Need a ticket")

# ============================================
# CONCEPT 7: Checking Multiple Values
# ============================================

# Check if value is in a list
favorite_color = "blue"
valid_colors = ["red", "blue", "green"]

if favorite_color in valid_colors:
    print(f"\n{favorite_color} is a valid choice!")

# Check range
score = 75

if 70 <= score <= 79:  # Pythonic way!
    print("Score is in the 70s")

# ============================================
# CONCEPT 8: Truthy and Falsy Values
# ============================================

# Some values are considered "False" in conditions:
# - False, None, 0, "", [], {}

# Empty string
name = ""
if name:
    print(f"Hello, {name}")
else:
    print("Name is empty")

# Empty list
items = []
if items:
    print("Cart has items")
else:
    print("Cart is empty")

# ============================================
# CONCEPT 9: Real-World Examples
# ============================================

print("\n" + "="*50)
print("REAL-WORLD EXAMPLES")
print("="*50)

# Example 1: Login system
username = "alice"
password = "secret123"

if username == "alice" and password == "secret123":
    print("\n✓ Login successful!")
else:
    print("\n✗ Invalid credentials")

# Example 2: Shipping calculator
order_total = 75
free_shipping_threshold = 50

if order_total >= free_shipping_threshold:
    shipping_cost = 0
    print(f"\nOrder: ${order_total}")
    print("✓ Free shipping!")
else:
    shipping_cost = 5.99
    needed = free_shipping_threshold - order_total
    print(f"\nOrder: ${order_total}")
    print(f"Shipping: ${shipping_cost}")
    print(f"Add ${needed:.2f} for free shipping")

# Example 3: Age-based pricing
age = 12

if age < 3:
    price = 0
    category = "Free (under 3)"
elif age < 13:
    price = 10
    category = "Child"
elif age < 65:
    price = 15
    category = "Adult"
else:
    price = 12
    category = "Senior"

print(f"\nAge: {age}")
print(f"Category: {category}")
print(f"Price: ${price}")

# Example 4: Password strength checker
password = "MyPass123"

has_length = len(password) >= 8
has_upper = any(c.isupper() for c in password)
has_lower = any(c.islower() for c in password)
has_number = any(c.isdigit() for c in password)

print(f"\nPassword: {password}")

if has_length and has_upper and has_lower and has_number:
    print("✓ Strong password")
elif has_length and (has_upper or has_lower) and has_number:
    print("⚠ Medium password")
else:
    print("✗ Weak password")

# Example 5: Grade with feedback
score = 85

if score >= 90:
    grade = "A"
    feedback = "Excellent work!"
elif score >= 80:
    grade = "B"
    feedback = "Good job!"
elif score >= 70:
    grade = "C"
    feedback = "Satisfactory"
elif score >= 60:
    grade = "D"
    feedback = "Needs improvement"
else:
    grade = "F"
    feedback = "Please see instructor"

print(f"\nScore: {score}")
print(f"Grade: {grade}")
print(f"Feedback: {feedback}")

# ============================================
# CONCEPT 10: Common Patterns
# ============================================

print("\n" + "="*50)
print("COMMON PATTERNS")
print("="*50)

# Pattern 1: Default values
user_input = ""
name = user_input if user_input else "Guest"
print(f"\nWelcome, {name}!")

# Pattern 2: Ternary operator (one-line if-else)
age = 20
status = "Adult" if age >= 18 else "Minor"
print(f"Age {age}: {status}")

# Pattern 3: Multiple conditions
x = 15
if 10 < x < 20:  # Cleaner than: x > 10 and x < 20
    print(f"{x} is between 10 and 20")

# Pattern 4: Early return pattern (in functions)
def check_age(age):
    if age < 0:
        return "Invalid age"
    if age < 18:
        return "Minor"
    return "Adult"

print(f"\nAge 25: {check_age(25)}")
print(f"Age 15: {check_age(15)}")

# ============================================
# KEY TAKEAWAYS
# ============================================

print("\n" + "="*50)
print("KEY TAKEAWAYS")
print("="*50)
print("✓ if checks a condition")
print("✓ elif checks another condition")
print("✓ else handles everything else")
print("✓ == checks equality, != checks inequality")
print("✓ and requires both conditions True")
print("✓ or requires at least one True")
print("✓ not reverses True/False")
print("✓ 'in' checks if value is in list")
print("✓ Empty values ([], '', 0) are False")
print("✓ Use indentation to show what's inside if")
print("="*50)
