# 🚀 Python Quick Reference Cheat Sheet

Your go-to reference for Python essentials!

---

## 📦 Variables & Data Types

```python
# Variables (no declaration needed!)
name = "Alice"          # String
age = 25                # Integer
price = 19.99           # Float
is_active = True        # Boolean

# Check type
type(name)              # <class 'str'>

# Multiple assignment
x, y, z = 1, 2, 3
```

---

## 🔢 Math Operations

```python
# Basic operations
10 + 5      # 15 (addition)
10 - 5      # 5 (subtraction)
10 * 5      # 50 (multiplication)
10 / 5      # 2.0 (division - always float)
10 // 3     # 3 (floor division - integer)
10 % 3      # 1 (modulo - remainder)
2 ** 3      # 8 (exponent - power)

# Shorthand
x += 5      # x = x + 5
x -= 3      # x = x - 3
x *= 2      # x = x * 2
x /= 4      # x = x / 4
```

---

## 📝 Strings

```python
# Creating strings
text = "Hello"
text = 'Hello'
long = """Multiple
lines"""

# String operations
"Hello" + " World"      # "Hello World" (concatenation)
"Ha" * 3                # "HaHaHa" (repetition)
len("Hello")            # 5 (length)

# String methods
text.upper()            # "HELLO"
text.lower()            # "hello"
text.strip()            # Remove whitespace
text.replace("H", "J")  # "Jello"
text.split(",")         # Split into list
"a" in text             # False (check if contains)

# F-strings (best way!)
name = "Alice"
age = 25
f"My name is {name} and I'm {age}"

# Indexing & Slicing
text[0]                 # "H" (first character)
text[-1]                # "o" (last character)
text[0:3]               # "Hel" (slice)
```

---

## 📋 Lists

```python
# Creating lists
fruits = ["apple", "banana", "orange"]
numbers = [1, 2, 3, 4, 5]
mixed = ["text", 42, True, 3.14]

# Accessing
fruits[0]               # "apple" (first item)
fruits[-1]              # "orange" (last item)
fruits[0:2]             # ["apple", "banana"] (slice)

# Adding items
fruits.append("grape")          # Add to end
fruits.insert(1, "mango")       # Add at position
fruits.extend(["kiwi", "pear"]) # Add multiple

# Removing items
fruits.remove("apple")  # Remove by value
fruits.pop(0)           # Remove by index (returns item)
fruits.clear()          # Remove all

# List operations
len(fruits)             # Length
max(numbers)            # Maximum
min(numbers)            # Minimum
sum(numbers)            # Sum
"apple" in fruits       # Check if exists

# Sorting
numbers.sort()          # Sort in place
sorted(numbers)         # Return sorted copy
numbers.reverse()       # Reverse in place
```

---

## 🔀 Conditionals

```python
# If statement
if age >= 18:
    print("Adult")

# If-else
if age >= 18:
    print("Adult")
else:
    print("Minor")

# If-elif-else
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "F"

# Comparison operators
==      # Equal to
!=      # Not equal to
>       # Greater than
<       # Less than
>=      # Greater or equal
<=      # Less or equal

# Logical operators
and     # Both must be True
or      # At least one True
not     # Reverse True/False

# Membership
"a" in "apple"          # True
5 in [1, 2, 3]          # False
```

---

## 🔁 Loops

```python
# For loop (iterate over sequence)
for item in [1, 2, 3]:
    print(item)

# For with range
for i in range(5):              # 0 to 4
    print(i)

for i in range(1, 6):           # 1 to 5
    print(i)

for i in range(0, 10, 2):       # 0, 2, 4, 6, 8
    print(i)

# For with enumerate (get index too)
for i, fruit in enumerate(fruits):
    print(f"{i}: {fruit}")

# While loop
count = 0
while count < 5:
    print(count)
    count += 1

# Loop control
break       # Exit loop immediately
continue    # Skip to next iteration
```

---

## 🎯 Functions

```python
# Basic function
def greet(name):
    print(f"Hello, {name}!")

greet("Alice")

# Function with return
def add(a, b):
    return a + b

result = add(5, 3)

# Default parameters
def greet(name, greeting="Hello"):
    print(f"{greeting}, {name}!")

greet("Alice")              # Uses default
greet("Bob", "Hi")          # Uses provided

# Multiple returns
def get_stats(numbers):
    return min(numbers), max(numbers), sum(numbers)

minimum, maximum, total = get_stats([1, 2, 3, 4, 5])
```

---

## 🛡️ Error Handling

```python
# Basic try-except
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Can't divide by zero!")

# Multiple exceptions
try:
    value = int("abc")
except ValueError:
    print("Not a number")
except TypeError:
    print("Wrong type")

# Try-except-else-finally
try:
    file = open("file.txt")
except FileNotFoundError:
    print("File not found")
else:
    print("File opened successfully")
finally:
    print("This always runs")

# Common exceptions
ValueError          # Wrong value
TypeError           # Wrong type
KeyError            # Dict key not found
IndexError          # List index out of range
FileNotFoundError   # File doesn't exist
ZeroDivisionError   # Division by zero
```

---

## 📚 Dictionaries

```python
# Creating dictionaries
person = {
    "name": "Alice",
    "age": 25,
    "city": "Seattle"
}

# Accessing
person["name"]              # "Alice"
person.get("email", "N/A")  # Safe access with default

# Adding/Modifying
person["email"] = "alice@example.com"
person.update({"phone": "555-1234"})

# Removing
del person["phone"]
person.pop("email")

# Dictionary methods
person.keys()       # All keys
person.values()     # All values
person.items()      # Key-value pairs

# Looping
for key in person:
    print(key, person[key])

for key, value in person.items():
    print(f"{key}: {value}")

# Check existence
"name" in person    # True
```

---

## 📁 File Operations

```python
# Reading files
with open("file.txt", "r") as file:
    content = file.read()           # Read all
    # OR
    line = file.readline()          # Read one line
    # OR
    lines = file.readlines()        # Read all lines as list
    # OR
    for line in file:               # Read line by line
        print(line)

# Writing files
with open("file.txt", "w") as file:
    file.write("Hello\n")
    file.write("World\n")

# Appending
with open("file.txt", "a") as file:
    file.write("New line\n")

# JSON
import json

# Save to JSON
with open("data.json", "w") as file:
    json.dump(data, file, indent=2)

# Load from JSON
with open("data.json", "r") as file:
    data = json.load(file)

# CSV
import csv

# Write CSV
with open("data.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Name", "Age"])
    writer.writerow(["Alice", 25])

# Read CSV
with open("data.csv", "r") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)
```

---

## 🎨 Useful Built-in Functions

```python
# Type conversion
int("42")           # String to integer
float("3.14")       # String to float
str(42)             # Integer to string
list("abc")         # String to list: ['a', 'b', 'c']

# Math functions
abs(-5)             # 5 (absolute value)
round(3.7)          # 4 (round to nearest)
pow(2, 3)           # 8 (power)

# Sequence functions
len([1, 2, 3])      # 3 (length)
max([1, 2, 3])      # 3 (maximum)
min([1, 2, 3])      # 1 (minimum)
sum([1, 2, 3])      # 6 (sum)

# Other useful functions
print("Hello")      # Output to console
input("Name: ")     # Get user input
range(5)            # Generate sequence
enumerate(list)     # Get index and value
zip(list1, list2)   # Combine lists
```

---

## 💡 Common Patterns

```python
# Check if list is empty
if my_list:
    print("Has items")
else:
    print("Empty")

# Ternary operator (one-line if-else)
status = "Adult" if age >= 18 else "Minor"

# List comprehension (create list from loop)
squares = [x**2 for x in range(5)]  # [0, 1, 4, 9, 16]

# Dictionary comprehension
squares_dict = {x: x**2 for x in range(5)}

# Multiple conditions
if 10 < x < 20:     # Cleaner than: x > 10 and x < 20
    print("In range")

# Swap variables
a, b = b, a

# Check multiple values
if x in [1, 2, 3, 4, 5]:
    print("Found")
```

---

## 🐛 Debugging Tips

```python
# Print debugging
print(f"Value: {variable}")
print(f"Type: {type(variable)}")

# Check if variable exists
try:
    print(variable)
except NameError:
    print("Variable doesn't exist")

# Inspect object
dir(object)         # See all methods/attributes
help(function)      # See documentation
```

---

## 🎯 Best Practices

```python
# ✅ DO
- Use descriptive variable names: user_name not un
- Use snake_case for variables: my_variable
- Use CAPS for constants: MAX_SIZE = 100
- Comment complex logic
- Use f-strings for formatting
- Handle errors with try-except
- Use 'with' for files

# ❌ DON'T
- Use single letters except in loops: x, y (bad)
- Start variables with numbers: 2fast (error!)
- Use reserved words: class, def, if (error!)
- Leave files open without 'with'
- Ignore errors silently
- Use bare except: (catches everything)
```

---

**💡 Pro Tip:** Keep this cheat sheet handy while coding. The more you use these patterns, the more natural they'll become!

**🔗 Need more help?** Check the lessons folder for detailed explanations!
