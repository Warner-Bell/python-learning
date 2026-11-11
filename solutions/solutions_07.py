"""
SOLUTIONS 07: Functions
========================

Here are the solutions to exercises_07.py
"""

print("EXERCISE 1: Create a Calculator")
print("-" * 40)

def multiply(a, b):
    return a * b

def subtract(a, b):
    return a - b

def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero"
    return a / b

def power(a, b):
    return a ** b

print(f"5 * 3 = {multiply(5, 3)}")
print(f"10 - 4 = {subtract(10, 4)}")
print(f"20 / 5 = {divide(20, 5)}")
print(f"10 / 0 = {divide(10, 0)}")
print(f"2 ^ 3 = {power(2, 3)}")


print("\n\nEXERCISE 2: Temperature Converter")
print("-" * 40)

def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9

print(f"0°C = {celsius_to_fahrenheit(0)}°F")
print(f"100°C = {celsius_to_fahrenheit(100)}°F")
print(f"32°F = {fahrenheit_to_celsius(32)}°C")
print(f"212°F = {fahrenheit_to_celsius(212)}°C")


print("\n\nEXERCISE 3: String Formatter")
print("-" * 40)

def format_name(first, last):
    return f"{last}, {first}"

print(format_name("Alice", "Smith"))
print(format_name("Bob", "Jones"))
print(format_name("Charlie", "Brown"))


print("\n\nEXERCISE 4: Age Calculator")
print("-" * 40)

def calculate_age(birth_year):
    current_year = 2025
    return current_year - birth_year

print(f"Born in 1990, age: {calculate_age(1990)}")
print(f"Born in 2000, age: {calculate_age(2000)}")
print(f"Born in 1985, age: {calculate_age(1985)}")


print("\n\nEXERCISE 5: Discount Calculator")
print("-" * 40)

def apply_discount(price, discount_percent=10):
    discount_amount = price * (discount_percent / 100)
    final_price = price - discount_amount
    return final_price

print(f"$100 with 20% off: ${apply_discount(100, 20)}")
print(f"$50 with default 10% off: ${apply_discount(50)}")
print(f"$200 with 15% off: ${apply_discount(200, 15)}")


print("\n\nEXERCISE 6: Fix the Function")
print("-" * 40)

# ❌ WRONG:
# def calculate_total(10, 5):  # Can't use actual numbers in definition!
#     return 10 + 5

# ✅ CORRECT:
def calculate_total(a, b):  # Use placeholder names
    return a + b

print(f"10 + 5 = {calculate_total(10, 5)}")
print(f"20 + 30 = {calculate_total(20, 30)}")

print("\nExplanation:")
print("- Function DEFINITIONS use placeholder names (a, b)")
print("- Function CALLS use actual values (10, 5)")


print("\n\nEXERCISE 7: Build a Greeting Bot")
print("-" * 40)

def greet_user(name, time_of_day="day"):
    if time_of_day == "morning":
        return f"Good morning, {name}!"
    elif time_of_day == "afternoon":
        return f"Good afternoon, {name}!"
    elif time_of_day == "evening":
        return f"Good evening, {name}!"
    else:
        return f"Hello, {name}!"

print(greet_user("Alice", "morning"))
print(greet_user("Bob", "evening"))
print(greet_user("Charlie"))  # Uses default
print(greet_user("Diana", "afternoon"))


print("\n\n" + "="*50)
print("KEY TAKEAWAYS:")
print("="*50)
print("1. Functions are reusable blocks of code")
print("2. DEFINE with placeholder names: def func(a, b)")
print("3. CALL with actual values: func(10, 5)")
print("4. Use 'return' to send back a result")
print("5. Default parameters make functions flexible")
print("6. Always handle potential errors (like division by zero)")
print("="*50)
