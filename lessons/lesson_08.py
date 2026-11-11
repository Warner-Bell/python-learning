"""
LESSON 08: Error Handling (try/except)
=======================================

What you'll learn:
- Why errors happen and how to handle them
- try/except blocks
- Different types of errors
- Making your programs crash-proof
- Best practices for error handling
"""

# ============================================
# CONCEPT 1: Why Error Handling Matters
# ============================================

# Without error handling, one mistake crashes your entire program
# With error handling, your program can recover gracefully

# This would crash:
# result = 10 / 0  # ZeroDivisionError!

# This handles it gracefully:
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Can't divide by zero!")
    result = None

# ============================================
# CONCEPT 2: Basic try/except
# ============================================

# try: attempt risky code
# except: handle the error if it happens

print("\nBasic error handling:")
try:
    number = int("abc")  # This will fail!
except ValueError:
    print("That's not a valid number!")
    number = 0

print(f"Number: {number}")

# ============================================
# CONCEPT 3: Multiple except Blocks
# ============================================

# Handle different errors differently

def safe_divide(a, b):
    try:
        result = a / b
        return result
    except ZeroDivisionError:
        return "Error: Cannot divide by zero"
    except TypeError:
        return "Error: Invalid types for division"

print("\nMultiple error types:")
print(f"10 / 2 = {safe_divide(10, 2)}")
print(f"10 / 0 = {safe_divide(10, 0)}")
print(f"10 / 'a' = {safe_divide(10, 'a')}")

# ============================================
# CONCEPT 4: Catching All Errors
# ============================================

# Use bare except to catch anything (use sparingly!)

def risky_operation(value):
    try:
        # Multiple things that could go wrong
        result = int(value) / 2
        return result
    except ValueError:
        return "Not a number"
    except ZeroDivisionError:
        return "Division error"
    except Exception as e:  # Catch anything else
        return f"Unexpected error: {e}"

print("\nCatching all errors:")
print(risky_operation("10"))
print(risky_operation("abc"))

# ============================================
# CONCEPT 5: try/except/else
# ============================================

# else runs if NO error occurred

def process_number(value):
    try:
        number = int(value)
    except ValueError:
        print(f"'{value}' is not a number")
    else:
        print(f"Successfully converted: {number}")
        print(f"Double: {number * 2}")

print("\ntry/except/else:")
process_number("42")
process_number("abc")

# ============================================
# CONCEPT 6: try/except/finally
# ============================================

# finally ALWAYS runs, error or not
# Great for cleanup (closing files, connections)

def read_file(filename):
    try:
        file = open(filename, 'r')
        content = file.read()
        return content
    except FileNotFoundError:
        print(f"File '{filename}' not found")
        return None
    finally:
        print("Cleanup: Closing file if open")
        try:
            file.close()
        except:
            pass  # File wasn't opened

print("\ntry/except/finally:")
read_file("nonexistent.txt")

# ============================================
# CONCEPT 7: Common Error Types
# ============================================

print("\n" + "="*50)
print("COMMON ERROR TYPES")
print("="*50)

# ValueError - wrong value type
try:
    int("not a number")
except ValueError as e:
    print(f"\nValueError: {e}")

# TypeError - wrong data type
try:
    "text" + 5
except TypeError as e:
    print(f"TypeError: {e}")

# KeyError - dictionary key doesn't exist
try:
    data = {"name": "Alice"}
    print(data["age"])
except KeyError as e:
    print(f"KeyError: {e}")

# IndexError - list index out of range
try:
    numbers = [1, 2, 3]
    print(numbers[10])
except IndexError as e:
    print(f"IndexError: {e}")

# FileNotFoundError - file doesn't exist
try:
    open("missing.txt")
except FileNotFoundError as e:
    print(f"FileNotFoundError: {e}")

# ============================================
# CONCEPT 8: Real-World Examples
# ============================================

print("\n" + "="*50)
print("REAL-WORLD EXAMPLES")
print("="*50)

# Example 1: Safe user input
def get_age():
    while True:
        try:
            age = int(input("Enter your age: "))
            if age < 0 or age > 150:
                print("Please enter a realistic age")
                continue
            return age
        except ValueError:
            print("Please enter a number")

# Example 2: Safe list access
def get_item(items, index):
    try:
        return items[index]
    except IndexError:
        return f"Index {index} out of range (0-{len(items)-1})"

items = ["apple", "banana", "orange"]
print(f"\nItem at index 1: {get_item(items, 1)}")
print(f"Item at index 10: {get_item(items, 10)}")

# Example 3: Safe dictionary access
def get_user_info(user_data, key):
    try:
        return user_data[key]
    except KeyError:
        return f"'{key}' not found in user data"

user = {"name": "Alice", "age": 25}
print(f"\nName: {get_user_info(user, 'name')}")
print(f"Email: {get_user_info(user, 'email')}")

# Example 4: Safe calculation
def calculate_average(numbers):
    try:
        if not numbers:
            return "Error: Empty list"
        total = sum(numbers)
        count = len(numbers)
        return total / count
    except TypeError:
        return "Error: List must contain numbers"
    except Exception as e:
        return f"Error: {e}"

print(f"\nAverage of [1,2,3]: {calculate_average([1, 2, 3])}")
print(f"Average of []: {calculate_average([])}")

# Example 5: API call simulation
def fetch_data(url):
    try:
        # Simulate API call
        if "api.example.com" not in url:
            raise ValueError("Invalid API URL")
        
        # Simulate network error
        if "timeout" in url:
            raise ConnectionError("Request timed out")
        
        return {"status": "success", "data": "Sample data"}
    
    except ValueError as e:
        return {"status": "error", "message": str(e)}
    except ConnectionError as e:
        return {"status": "error", "message": str(e)}
    except Exception as e:
        return {"status": "error", "message": f"Unexpected: {e}"}

print("\nAPI calls:")
print(fetch_data("https://api.example.com/data"))
print(fetch_data("https://bad-url.com"))

# ============================================
# CONCEPT 9: Best Practices
# ============================================

print("\n" + "="*50)
print("BEST PRACTICES")
print("="*50)

# ✓ DO: Be specific about errors
try:
    value = int("abc")
except ValueError:  # Specific!
    print("✓ Caught specific ValueError")

# ✗ DON'T: Catch everything blindly
try:
    value = int("abc")
except:  # Too broad!
    print("✗ Something went wrong (but what?)")

# ✓ DO: Provide helpful error messages
def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: Cannot divide by zero. Please use a non-zero divisor."

# ✓ DO: Log errors for debugging
def process_data(data):
    try:
        result = data["value"] * 2
        return result
    except KeyError as e:
        print(f"Debug: Missing key {e} in data: {data}")
        return None

# ============================================
# KEY TAKEAWAYS
# ============================================

print("\n" + "="*50)
print("KEY TAKEAWAYS")
print("="*50)
print("✓ try/except prevents crashes")
print("✓ Be specific: catch exact error types")
print("✓ else runs if no error")
print("✓ finally always runs (cleanup)")
print("✓ Provide helpful error messages")
print("✓ Don't hide errors - handle them properly")
print("✓ Common errors: ValueError, TypeError, KeyError")
print("✓ Use error handling for user input")
print("✓ Test error cases, not just happy path")
print("="*50)
