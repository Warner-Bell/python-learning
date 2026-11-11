"""
SOLUTIONS 01: Variables and Data Types
=======================================

Here are the solutions to exercises_01.py
Try to solve them yourself first!
"""

print("EXERCISE 1: Create Your Profile")
print("-" * 40)
# Solution:
my_name = "John Doe"
my_age = 28
my_city = "Seattle"
likes_python = True

print(f"Name: {my_name}")
print(f"Age: {my_age}")
print(f"City: {my_city}")
print(f"Likes Python: {likes_python}")


print("\n\nEXERCISE 2: Shopping Cart")
print("-" * 40)
# Solution:
item_name = "Laptop"
item_price = 999.99
quantity = 2
in_stock = True

print(f"Item: {item_name}")
print(f"Price: ${item_price}")
print(f"Quantity: {quantity}")
print(f"In Stock: {in_stock}")


print("\n\nEXERCISE 3: Type Detective")
print("-" * 40)
# Solution:
mystery_1 = 42
mystery_2 = "42"
mystery_3 = 42.0
mystery_4 = True

print("mystery_1 type:", type(mystery_1))  # <class 'int'>
print("mystery_2 type:", type(mystery_2))  # <class 'str'>
print("mystery_3 type:", type(mystery_3))  # <class 'float'>
print("mystery_4 type:", type(mystery_4))  # <class 'bool'>

print("\nExplanation:")
print("- mystery_1 is an integer (whole number)")
print("- mystery_2 is a string (text in quotes)")
print("- mystery_3 is a float (decimal number)")
print("- mystery_4 is a boolean (True/False)")


print("\n\nEXERCISE 4: Variable Math")
print("-" * 40)
# Solution:
score = 0
print("Starting score:", score)

score = score + 10
print("After adding 10:", score)

score = score + 5
print("Final score:", score)


print("\n\nEXERCISE 5: Fix the Errors")
print("-" * 40)
# Solution:
first_place = "Gold Medal"     # Fixed: Use underscore instead of dash
user_name = "Alice"            # Fixed: Use underscore instead of dash
my_age = 30                    # Fixed: Use underscore instead of space

print(f"First place: {first_place}")
print(f"User name: {user_name}")
print(f"My age: {my_age}")

print("\nExplanation:")
print("- Variable names can't start with numbers")
print("- Use underscores (_) instead of dashes (-)")
print("- Use underscores (_) instead of spaces")
print("- Use descriptive names like 'user_name' not 'un'")


print("\n\n" + "="*50)
print("KEY TAKEAWAYS:")
print("="*50)
print("1. Variables are containers that store data")
print("2. Python has different data types: str, int, float, bool")
print("3. Use type() to check what type a variable is")
print("4. Variable names use underscores, not spaces or dashes")
print("5. Variables can change their values")
print("="*50)
