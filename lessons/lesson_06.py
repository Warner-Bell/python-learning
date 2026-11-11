"""
LESSON 06: Loops (for and while)
=================================

What you'll learn:
- How to repeat actions automatically
- for loops for known repetitions
- while loops for unknown repetitions
- Loop control (break, continue)
- Real-world automation patterns
"""

# ============================================
# CONCEPT 1: What are Loops?
# ============================================

# Loops let you repeat code without writing it multiple times
# Think: "Do this 10 times" or "Keep doing this until..."

# Without loop (repetitive!)
print("Hello 1")
print("Hello 2")
print("Hello 3")

# With loop (clean!)
print("\nWith loop:")
for i in range(1, 4):
    print(f"Hello {i}")

# ============================================
# CONCEPT 2: for Loop - Looping Through Lists
# ============================================

# Most common use: go through each item in a list

fruits = ["apple", "banana", "orange"]

print("\nFruits:")
for fruit in fruits:
    print(f"- {fruit}")

# With index numbers
print("\nNumbered list:")
for i, fruit in enumerate(fruits, 1):
    print(f"{i}. {fruit}")

# ============================================
# CONCEPT 3: for Loop - Using range()
# ============================================

# range(stop) - counts from 0 to stop-1
print("\nrange(5):")
for i in range(5):
    print(i, end=" ")  # 0 1 2 3 4

# range(start, stop) - counts from start to stop-1
print("\n\nrange(1, 6):")
for i in range(1, 6):
    print(i, end=" ")  # 1 2 3 4 5

# range(start, stop, step) - counts with custom step
print("\n\nrange(0, 10, 2):")
for i in range(0, 10, 2):
    print(i, end=" ")  # 0 2 4 6 8

# ============================================
# CONCEPT 4: while Loop - Repeat Until Condition
# ============================================

# while keeps going as long as condition is True
# Use when you don't know how many times to loop

count = 0
print("\n\nCounting to 5:")
while count < 5:
    print(count, end=" ")
    count += 1  # IMPORTANT: Must change condition!

# Real example: Keep asking until valid input
print("\n\nPassword entry:")
password = ""
attempts = 0
while password != "secret" and attempts < 3:
    password = input("Enter password: ") if attempts == 0 else "wrong"
    attempts += 1
    if password == "secret":
        print("✓ Access granted!")
    elif attempts < 3:
        print(f"✗ Wrong! {3 - attempts} attempts left")
    else:
        print("✗ Locked out!")

# ============================================
# CONCEPT 5: break - Exit Loop Early
# ============================================

# break stops the loop immediately

print("\nSearching for target:")
numbers = [1, 5, 3, 8, 2, 9]
target = 8

for num in numbers:
    print(f"Checking {num}...")
    if num == target:
        print(f"✓ Found {target}!")
        break  # Stop searching
else:
    print(f"✗ {target} not found")

# ============================================
# CONCEPT 6: continue - Skip to Next Iteration
# ============================================

# continue skips the rest of current iteration

print("\nPrint only even numbers:")
for i in range(10):
    if i % 2 != 0:  # If odd
        continue  # Skip to next number
    print(i, end=" ")  # Only prints even numbers

# ============================================
# CONCEPT 7: Nested Loops
# ============================================

# Loops inside loops - useful for grids, tables

print("\n\nMultiplication table:")
for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i}x{j}={i*j}", end="  ")
    print()  # New line after each row

# ============================================
# CONCEPT 8: Loop with else
# ============================================

# else runs if loop completes without break

print("\nChecking for prime number:")
number = 17
for i in range(2, number):
    if number % i == 0:
        print(f"{number} is not prime")
        break
else:
    print(f"{number} is prime!")

# ============================================
# CONCEPT 9: Real-World Examples
# ============================================

print("\n" + "="*50)
print("REAL-WORLD EXAMPLES")
print("="*50)

# Example 1: Calculate total
prices = [19.99, 29.99, 9.99, 49.99]
total = 0

print("\nShopping cart:")
for price in prices:
    print(f"${price}")
    total += price
print(f"Total: ${total:.2f}")

# Example 2: Find maximum
numbers = [45, 23, 67, 12, 89, 34]
max_num = numbers[0]

for num in numbers:
    if num > max_num:
        max_num = num
print(f"\nNumbers: {numbers}")
print(f"Maximum: {max_num}")

# Example 3: Count occurrences
text = "hello world"
letter = "l"
count = 0

for char in text:
    if char == letter:
        count += 1
print(f"\n'{text}' contains '{letter}' {count} times")

# Example 4: Build a string
words = ["Python", "is", "awesome"]
sentence = ""

for word in words:
    sentence += word + " "
print(f"\nSentence: {sentence.strip()}")

# Example 5: Filter list
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evens = []

for num in numbers:
    if num % 2 == 0:
        evens.append(num)
print(f"\nNumbers: {numbers}")
print(f"Evens: {evens}")

# Example 6: Countdown timer
print("\nCountdown:")
for i in range(5, 0, -1):
    print(f"{i}...")
print("Blast off!")

# Example 7: Process until condition
print("\nProcessing items:")
items = ["item1", "item2", "STOP", "item3"]

for item in items:
    if item == "STOP":
        print("Stop signal received")
        break
    print(f"Processing {item}")

# ============================================
# CONCEPT 10: Common Patterns
# ============================================

print("\n" + "="*50)
print("COMMON PATTERNS")
print("="*50)

# Pattern 1: Sum of list
numbers = [1, 2, 3, 4, 5]
total = 0
for num in numbers:
    total += num
print(f"\nSum of {numbers} = {total}")

# Pattern 2: Build new list
numbers = [1, 2, 3, 4, 5]
doubled = []
for num in numbers:
    doubled.append(num * 2)
print(f"Doubled: {doubled}")

# Pattern 3: Find first match
names = ["Alice", "Bob", "Charlie", "David"]
target = "Charlie"
found_index = -1

for i, name in enumerate(names):
    if name == target:
        found_index = i
        break
print(f"\n'{target}' found at index {found_index}")

# Pattern 4: Count matches
numbers = [1, 2, 3, 2, 4, 2, 5]
target = 2
count = 0

for num in numbers:
    if num == target:
        count += 1
print(f"\n{target} appears {count} times in {numbers}")

# ============================================
# KEY TAKEAWAYS
# ============================================

print("\n" + "="*50)
print("KEY TAKEAWAYS")
print("="*50)
print("✓ for loop: repeat for each item")
print("✓ while loop: repeat while condition True")
print("✓ range(n): numbers 0 to n-1")
print("✓ enumerate(): get index and value")
print("✓ break: exit loop immediately")
print("✓ continue: skip to next iteration")
print("✓ Always update condition in while loops!")
print("✓ Use for when you know iterations")
print("✓ Use while when condition-based")
print("="*50)
