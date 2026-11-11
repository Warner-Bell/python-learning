"""
SOLUTIONS 08: Error Handling
=============================
"""

print("EXERCISE 1: Safe Division")
print("-" * 40)

def safe_divide(a, b):
    try:
        result = a / b
        return result
    except ZeroDivisionError:
        return "Error: Cannot divide by zero"
    except TypeError:
        return "Error: Invalid types"

print(f"10 / 2 = {safe_divide(10, 2)}")
print(f"10 / 0 = {safe_divide(10, 0)}")
print(f"10 / 'a' = {safe_divide(10, 'a')}")


print("\n\nEXERCISE 2: Safe Number Input")
print("-" * 40)

def get_number():
    while True:
        try:
            value = input("Enter a number: ")
            number = int(value)
            return number
        except ValueError:
            print("That's not a valid number. Try again.")

# Uncomment to test:
# number = get_number()
# print(f"You entered: {number}")


print("\n\nEXERCISE 3: Safe List Access")
print("-" * 40)

def safe_get_item(my_list, index):
    try:
        return my_list[index]
    except IndexError:
        return None

my_list = [1, 2, 3, 4, 5]
print(f"Index 2: {safe_get_item(my_list, 2)}")
print(f"Index 10: {safe_get_item(my_list, 10)}")


print("\n\nEXERCISE 4: Safe Dictionary Lookup")
print("-" * 40)

def safe_get_value(dictionary, key):
    try:
        return dictionary[key]
    except KeyError:
        return "Not found"

user = {"name": "Alice", "age": 25}
print(f"Name: {safe_get_value(user, 'name')}")
print(f"Email: {safe_get_value(user, 'email')}")


print("\n\nEXERCISE 5: Multiple Error Types")
print("-" * 40)

def convert_and_divide(value):
    try:
        number = int(value)
        result = number / 2
        return result
    except ValueError:
        return "Error: Not a valid number"
    except ZeroDivisionError:
        return "Error: Division by zero"

print(f"'10' → {convert_and_divide('10')}")
print(f"'abc' → {convert_and_divide('abc')}")
print(f"'0' → {convert_and_divide('0')}")


print("\n\n" + "="*50)
print("KEY TAKEAWAYS:")
print("="*50)
print("1. try/except prevents program crashes")
print("2. Be specific about error types")
print("3. Provide helpful error messages")
print("4. Use while + try/except for user input")
print("5. Return sensible defaults on error")
print("="*50)
