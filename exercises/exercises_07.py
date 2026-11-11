"""
EXERCISES 07: Functions
========================

Complete these exercises to practice creating and using functions.
Remember: Define the function first, then call it!
"""

print("EXERCISE 1: Create a Calculator")
print("-" * 40)
# TODO: Create four functions:
# - multiply(a, b) - returns a * b
# - subtract(a, b) - returns a - b
# - divide(a, b) - returns a / b (handle division by zero!)
# - power(a, b) - returns a raised to power b

# YOUR CODE HERE:


# Test your functions (uncomment after creating them)
# print(f"5 * 3 = {multiply(5, 3)}")
# print(f"10 - 4 = {subtract(10, 4)}")
# print(f"20 / 5 = {divide(20, 5)}")
# print(f"2 ^ 3 = {power(2, 3)}")


print("\n\nEXERCISE 2: Temperature Converter")
print("-" * 40)
# TODO: Create two functions:
# - celsius_to_fahrenheit(celsius) - converts C to F
#   Formula: (celsius * 9/5) + 32
# - fahrenheit_to_celsius(fahrenheit) - converts F to C
#   Formula: (fahrenheit - 32) * 5/9

# YOUR CODE HERE:


# Test your functions (uncomment after creating them)
# print(f"0°C = {celsius_to_fahrenheit(0)}°F")
# print(f"100°C = {celsius_to_fahrenheit(100)}°F")
# print(f"32°F = {fahrenheit_to_celsius(32)}°C")


print("\n\nEXERCISE 3: String Formatter")
print("-" * 40)
# TODO: Create a function called format_name(first, last)
# It should return the full name in format: "Last, First"
# Example: format_name("John", "Doe") returns "Doe, John"

# YOUR CODE HERE:


# Test your function (uncomment after creating it)
# print(format_name("Alice", "Smith"))
# print(format_name("Bob", "Jones"))


print("\n\nEXERCISE 4: Age Calculator")
print("-" * 40)
# TODO: Create a function called calculate_age(birth_year)
# It should return how old someone is (use 2025 as current year)
# Example: calculate_age(1990) returns 35

# YOUR CODE HERE:


# Test your function (uncomment after creating it)
# print(f"Born in 1990, age: {calculate_age(1990)}")
# print(f"Born in 2000, age: {calculate_age(2000)}")


print("\n\nEXERCISE 5: Discount Calculator")
print("-" * 40)
# TODO: Create a function called apply_discount(price, discount_percent)
# It should return the final price after applying the discount
# Example: apply_discount(100, 20) returns 80.0 (20% off $100)
# Add a default parameter: discount_percent=10

# YOUR CODE HERE:


# Test your function (uncomment after creating it)
# print(f"$100 with 20% off: ${apply_discount(100, 20)}")
# print(f"$50 with default discount: ${apply_discount(50)}")


print("\n\nEXERCISE 6: Fix the Function")
print("-" * 40)
# TODO: This function has an error. Find and fix it!
# (Uncomment and fix)

# def calculate_total(10, 5):  # ❌ What's wrong here?
#     return 10 + 5

# YOUR FIXED CODE HERE:


print("\n\nEXERCISE 7: Build a Greeting Bot")
print("-" * 40)
# TODO: Create a function called greet_user(name, time_of_day="day")
# It should return different greetings based on time_of_day:
# - "morning" → "Good morning, [name]!"
# - "afternoon" → "Good afternoon, [name]!"
# - "evening" → "Good evening, [name]!"
# - default → "Hello, [name]!"

# YOUR CODE HERE:


# Test your function (uncomment after creating it)
# print(greet_user("Alice", "morning"))
# print(greet_user("Bob", "evening"))
# print(greet_user("Charlie"))  # Should use default


print("\n\n" + "="*50)
print("Great work! Check solutions_07.py for answers")
print("="*50)
