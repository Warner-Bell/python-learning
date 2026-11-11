# Common Python Errors - Decoder Ring

When Python yells at you, look here first.

---

## SyntaxError

**You wrote something Python can't parse.**

```
SyntaxError: invalid syntax
```

Common causes:
- Missing colon after `if`, `for`, `def`, `class`
- Mismatched parentheses, brackets, or quotes
- Using `=` instead of `==` in conditions
- Forgetting to close a string

```python
# Wrong
if x == 5
    print("yes")

# Right
if x == 5:
    print("yes")
```

---

## IndentationError

**Your whitespace is wrong.**

```
IndentationError: expected an indented block
IndentationError: unexpected indent
```

Python uses indentation to define code blocks. Use 4 spaces consistently.

```python
# Wrong
def greet():
print("hello")

# Right
def greet():
    print("hello")
```

---

## NameError

**You're using a variable that doesn't exist.**

```
NameError: name 'x' is not defined
```

Common causes:
- Typo in variable name
- Using variable before assigning it
- Variable defined in different scope

```python
# Wrong
print(mesage)  # Typo

# Right
message = "hello"
print(message)
```

---

## TypeError

**You're using the wrong type for an operation.**

```
TypeError: can only concatenate str (not "int") to str
TypeError: 'int' object is not iterable
TypeError: unsupported operand type(s)
```

Common causes:
- Adding string + number without conversion
- Calling a non-function
- Wrong number of arguments to function

```python
# Wrong
age = 25
print("Age: " + age)

# Right
print("Age: " + str(age))
print(f"Age: {age}")
```

---

## IndexError

**You're accessing a list index that doesn't exist.**

```
IndexError: list index out of range
```

```python
items = ["a", "b", "c"]

# Wrong
print(items[5])  # Only indices 0, 1, 2 exist

# Right
print(items[2])  # "c"
print(items[-1]) # "c" (last item)

# Safe access
if len(items) > 5:
    print(items[5])
```

---

## KeyError

**You're accessing a dictionary key that doesn't exist.**

```
KeyError: 'missing_key'
```

```python
d = {"name": "file.txt"}

# Wrong
print(d["size"])

# Right
print(d.get("size"))           # Returns None
print(d.get("size", 0))        # Returns 0 (default)

# Or check first
if "size" in d:
    print(d["size"])
```

---

## AttributeError

**You're calling a method that doesn't exist on that type.**

```
AttributeError: 'int' object has no attribute 'append'
AttributeError: 'NoneType' object has no attribute 'split'
```

Common causes:
- Calling string method on number
- Variable is None when you expected something else
- Typo in method name

```python
# Wrong
x = 42
x.append(1)  # append is for lists

# Right
x = [42]
x.append(1)

# Watch for None
result = some_function()  # Might return None
if result:
    result.split(",")
```

---

## FileNotFoundError

**The file or directory doesn't exist.**

```
FileNotFoundError: [Errno 2] No such file or directory: 'missing.txt'
```

```python
# Wrong
with open("missing.txt") as f:
    content = f.read()

# Right - check first
import os
if os.path.exists("missing.txt"):
    with open("missing.txt") as f:
        content = f.read()

# Or handle the error
try:
    with open("missing.txt") as f:
        content = f.read()
except FileNotFoundError:
    content = ""
```

---

## ModuleNotFoundError

**Python can't find the module you're importing.**

```
ModuleNotFoundError: No module named 'requests'
```

Solutions:
1. Install the package: `pip install requests`
2. Check spelling of module name
3. Make sure you're in the right virtual environment

---

## ValueError

**The value is wrong type or format.**

```
ValueError: invalid literal for int() with base 10: 'hello'
ValueError: list.remove(x): x not in list
```

```python
# Wrong
int("hello")

# Right
int("42")

# Safe conversion
try:
    number = int(user_input)
except ValueError:
    print("Please enter a number")
```

---

## ZeroDivisionError

**You divided by zero.**

```
ZeroDivisionError: division by zero
```

```python
# Wrong
result = 100 / 0

# Right
if divisor != 0:
    result = 100 / divisor
else:
    result = 0
```

---

## Quick Debugging Steps

1. **Read the error message** - Python tells you the line number and error type
2. **Check that line** - Look for the common causes above
3. **Print variables** - Add `print(variable)` and `print(type(variable))` before the error
4. **Check your types** - Most errors are type mismatches
5. **Google the exact error** - Someone else had this problem

---

## The Universal Fix

When stuck:

```python
print(f"DEBUG: variable = {variable}, type = {type(variable)}")
```

Add this before the error line. Understanding what you have vs. what you expected usually reveals the problem.

---

*Errors are teachers. Read them carefully.*
