# 🔧 Python Learning Troubleshooting Guide

Having issues? Don't worry - every programmer faces errors! This guide helps you solve common problems quickly.

---

## 🚨 Common Error Messages

### NameError: name 'X' is not defined

**What it means:** You're trying to use a variable that doesn't exist yet.

**Example:**
```python
print(name)  # ❌ Error if 'name' not defined
```

**Solutions:**
1. Define the variable first:
```python
name = "Alice"  # ✅ Define it
print(name)     # ✅ Now it works
```

2. Check for typos:
```python
user_name = "Bob"
print(username)  # ❌ Wrong! Missing underscore
print(user_name) # ✅ Correct
```

---

### SyntaxError: invalid syntax

**What it means:** Python doesn't understand your code structure.

**Common causes:**

1. **Missing colon:**
```python
if age > 18  # ❌ Missing colon
    print("Adult")

if age > 18:  # ✅ Correct
    print("Adult")
```

2. **Wrong indentation:**
```python
if age > 18:
print("Adult")  # ❌ Not indented

if age > 18:
    print("Adult")  # ✅ Correct (4 spaces)
```

3. **Unclosed quotes:**
```python
name = "Alice  # ❌ Missing closing quote
name = "Alice"  # ✅ Correct
```

---

### IndentationError: unexpected indent

**What it means:** Your indentation is inconsistent.

**Solution:** Use 4 spaces consistently (not tabs!)

```python
def greet():
  print("Hello")  # ❌ 2 spaces
    print("World")  # ❌ 4 spaces - inconsistent!

def greet():
    print("Hello")  # ✅ 4 spaces
    print("World")  # ✅ 4 spaces - consistent!
```

---

### TypeError: unsupported operand type(s)

**What it means:** You're trying to combine incompatible types.

**Example:**
```python
age = "25"
next_year = age + 1  # ❌ Can't add string and number
```

**Solution:** Convert types:
```python
age = "25"
next_year = int(age) + 1  # ✅ Convert to int first
```

---

### IndexError: list index out of range

**What it means:** You're trying to access a list position that doesn't exist.

**Example:**
```python
fruits = ["apple", "banana"]
print(fruits[5])  # ❌ Only 2 items (index 0-1)
```

**Solutions:**
1. Check list length:
```python
if len(fruits) > 5:
    print(fruits[5])
else:
    print("Not enough items")
```

2. Use negative indexing for last item:
```python
print(fruits[-1])  # ✅ Gets last item safely
```

---

### KeyError: 'key_name'

**What it means:** Dictionary key doesn't exist.

**Example:**
```python
user = {"name": "Alice"}
print(user["age"])  # ❌ No 'age' key
```

**Solution:** Use .get() with default:
```python
print(user.get("age", "Not provided"))  # ✅ Safe
```

---

### ValueError: invalid literal for int()

**What it means:** Can't convert string to number.

**Example:**
```python
age = int("twenty")  # ❌ Not a number
```

**Solution:** Validate input:
```python
try:
    age = int(input("Age: "))
except ValueError:
    print("Please enter a number")
    age = 0
```

---

### FileNotFoundError

**What it means:** File doesn't exist at specified path.

**Solution:** Check file exists first:
```python
import os

if os.path.exists("file.txt"):
    with open("file.txt", "r") as f:
        content = f.read()
else:
    print("File not found")
```

---

### ZeroDivisionError

**What it means:** Trying to divide by zero.

**Solution:** Check before dividing:
```python
if b != 0:
    result = a / b
else:
    print("Cannot divide by zero")
```

---

## 🐛 Debugging Strategies

### 1. Print Debugging
Add print statements to see what's happening:

```python
def calculate_total(prices):
    print(f"Prices: {prices}")  # See input
    total = sum(prices)
    print(f"Total: {total}")    # See result
    return total
```

### 2. Check Variable Types
Use type() to verify data types:

```python
value = "42"
print(type(value))  # <class 'str'>
value = int(value)
print(type(value))  # <class 'int'>
```

### 3. Test Small Pieces
Test functions individually:

```python
# Test with simple input first
result = my_function(1, 2)
print(result)

# Then test with complex input
result = my_function([1,2,3], {"key": "value"})
print(result)
```

### 4. Read Error Messages Carefully
Error messages tell you:
- **What** went wrong
- **Where** it happened (line number)
- **Why** it failed

```
Traceback (most recent call last):
  File "script.py", line 5, in <module>
    print(name)
NameError: name 'name' is not defined
         ↑           ↑
      What?      Details
```

---

## 💡 Problem-Solving Checklist

When stuck, try this order:

1. ☐ **Read the error message** - What does it say?
2. ☐ **Check the line number** - Where did it fail?
3. ☐ **Look for typos** - Variable names, function names
4. ☐ **Check indentation** - Is it consistent?
5. ☐ **Verify types** - Are you mixing strings and numbers?
6. ☐ **Print variables** - What values do they have?
7. ☐ **Test smaller pieces** - Break problem into parts
8. ☐ **Check CHEAT_SHEET.md** - Review syntax
9. ☐ **Review lesson** - Go back to relevant lesson
10. ☐ **Google the error** - You're not alone!

---

## 🎯 Exercise-Specific Issues

### "YOUR CODE HERE" appears in output

**Problem:** You haven't completed the exercise yet.

**Solution:** Replace the comment with actual code:
```python
# YOUR CODE HERE:  # ❌ Remove this

name = "Alice"     # ✅ Add your code
print(name)
```

---

### Code runs but gives wrong answer

**Problem:** Logic error, not syntax error.

**Solution:**
1. Print intermediate values
2. Check your math/logic
3. Compare with solution file
4. Test with simple inputs first

---

### "Module not found" error

**Problem:** Missing import or wrong module name.

**Solution:**
```python
# Check spelling
import jason  # ❌ Wrong
import json   # ✅ Correct

# Install if needed (in terminal)
pip install module_name
```

---

## 🔍 Testing Your Code

### Quick Test Checklist

```python
# 1. Does it run without errors?
python my_script.py

# 2. Does it handle normal input?
# Test with typical values

# 3. Does it handle edge cases?
# Test with: 0, negative numbers, empty strings, empty lists

# 4. Does it handle bad input?
# Test with: wrong types, None, invalid values
```

---

## 🆘 Still Stuck?

### Resources:

1. **Check Solutions**
   ```bash
   python solutions/solutions_XX.py
   ```

2. **Review Lesson**
   ```bash
   python lessons/lesson_XX.py
   ```

3. **Check Cheat Sheet**
   - Open `CHEAT_SHEET.md`
   - Search for relevant topic

4. **Run Tests**
   ```bash
   python scripts/test_runner.py
   ```

5. **Google It**
   - Copy exact error message
   - Add "python" to search
   - Check Stack Overflow results

6. **Take a Break**
   - Fresh eyes solve problems
   - Come back in 15 minutes

---

## 🎓 Learning from Errors

**Remember:**
- ✅ Errors are **normal** - every programmer gets them
- ✅ Errors are **helpful** - they tell you what's wrong
- ✅ Errors are **learning opportunities** - you'll remember the fix
- ✅ Errors make you **better** - debugging is a crucial skill

**Pro Tip:** Keep a "bug journal" - write down errors you solved and how. You'll learn patterns!

---

## 🚀 Prevention Tips

### Write Better Code from the Start:

1. **Use descriptive names**
   ```python
   x = 5  # ❌ What is x?
   user_age = 5  # ✅ Clear meaning
   ```

2. **Add comments**
   ```python
   # Calculate total with 8% tax
   total = subtotal * 1.08
   ```

3. **Test as you go**
   - Don't write 100 lines then test
   - Test after each function

4. **Use consistent style**
   - 4 spaces for indentation
   - snake_case for variables
   - Clear function names

5. **Handle errors early**
   ```python
   try:
       # Risky code
   except SpecificError:
       # Handle it
   ```

---

**💪 You've got this! Every error you fix makes you a better programmer!**

**🎯 Remember: The goal isn't to avoid errors - it's to fix them quickly!**
