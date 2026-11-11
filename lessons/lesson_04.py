"""
LESSON 04: Lists and Collections
=================================

What you'll learn:
- How to store multiple items in one variable
- Adding, removing, and accessing list items
- Useful list operations
- When and why to use lists
"""

# ============================================
# CONCEPT 1: What is a List?
# ============================================

# A list is like a shopping cart - it holds multiple items
# Think of it as a container that keeps things in order

# Creating lists
fruits = ["apple", "banana", "orange"]
numbers = [1, 2, 3, 4, 5]
mixed = ["text", 42, True, 3.14]  # Can mix types!
empty = []  # Empty list

print("List examples:")
print("Fruits:", fruits)
print("Numbers:", numbers)
print("Mixed types:", mixed)

# ============================================
# CONCEPT 2: Accessing Items (Indexing)
# ============================================

# Lists are numbered starting from 0 (not 1!)
# Think of it like: 0 = first, 1 = second, 2 = third

colors = ["red", "green", "blue", "yellow"]

print("\nAccessing items:")
print(f"First color: {colors[0]}")   # "red"
print(f"Second color: {colors[1]}")  # "green"
print(f"Last color: {colors[-1]}")   # "yellow" (negative = from end)

# ============================================
# CONCEPT 3: Adding Items
# ============================================

shopping_cart = ["milk", "bread"]
print("\nStarting cart:", shopping_cart)

# Add to end
shopping_cart.append("eggs")
print("After append:", shopping_cart)

# Add at specific position
shopping_cart.insert(1, "butter")  # Insert at index 1
print("After insert:", shopping_cart)

# Add multiple items
shopping_cart.extend(["cheese", "yogurt"])
print("After extend:", shopping_cart)

# ============================================
# CONCEPT 4: Removing Items
# ============================================

tasks = ["email", "meeting", "lunch", "coding", "review"]
print("\nTasks:", tasks)

# Remove by value
tasks.remove("lunch")
print("After remove('lunch'):", tasks)

# Remove by position
removed_item = tasks.pop(0)  # Remove first item
print(f"Removed: {removed_item}")
print("After pop(0):", tasks)

# Remove last item
last_task = tasks.pop()
print(f"Removed last: {last_task}")
print("Final tasks:", tasks)

# Clear everything
# tasks.clear()  # Empties the list

# ============================================
# CONCEPT 5: List Information
# ============================================

scores = [85, 92, 78, 95, 88]

print("\nList information:")
print(f"Length: {len(scores)} items")
print(f"Highest score: {max(scores)}")
print(f"Lowest score: {min(scores)}")
print(f"Total: {sum(scores)}")
print(f"Average: {sum(scores) / len(scores):.1f}")

# Check if item exists
if 92 in scores:
    print("92 is in the list!")

# Count occurrences
numbers = [1, 2, 2, 3, 2, 4]
print(f"\nNumber 2 appears {numbers.count(2)} times")

# Find position
print(f"First 2 is at index {numbers.index(2)}")

# ============================================
# CONCEPT 6: Slicing (Getting Portions)
# ============================================

letters = ["a", "b", "c", "d", "e", "f"]

print("\nSlicing:")
print(f"First 3: {letters[0:3]}")    # ['a', 'b', 'c']
print(f"From index 2: {letters[2:]}")  # ['c', 'd', 'e', 'f']
print(f"Up to index 4: {letters[:4]}")  # ['a', 'b', 'c', 'd']
print(f"Last 2: {letters[-2:]}")       # ['e', 'f']

# ============================================
# CONCEPT 7: Modifying Items
# ============================================

prices = [10, 20, 30, 40]
print("\nOriginal prices:", prices)

# Change single item
prices[0] = 15
print("After changing first:", prices)

# Change multiple items
prices[1:3] = [25, 35]
print("After changing middle:", prices)

# ============================================
# CONCEPT 8: Sorting and Reversing
# ============================================

numbers = [5, 2, 8, 1, 9]
print("\nOriginal:", numbers)

# Sort (changes the list)
numbers.sort()
print("After sort():", numbers)

# Reverse order
numbers.reverse()
print("After reverse():", numbers)

# Sort without changing original (creates new list)
original = [5, 2, 8, 1, 9]
sorted_copy = sorted(original)
print(f"\nOriginal: {original}")
print(f"Sorted copy: {sorted_copy}")

# ============================================
# CONCEPT 9: Copying Lists
# ============================================

# WRONG WAY - This doesn't copy!
list1 = [1, 2, 3]
list2 = list1  # This just creates another name for same list!
list2.append(4)
print(f"\nlist1: {list1}")  # Both changed!
print(f"list2: {list2}")

# RIGHT WAY - Actually copy
list3 = [1, 2, 3]
list4 = list3.copy()  # or list3[:]
list4.append(4)
print(f"\nlist3: {list3}")  # Only list4 changed
print(f"list4: {list4}")

# ============================================
# CONCEPT 10: Real-World Examples
# ============================================

print("\n" + "="*50)
print("REAL-WORLD EXAMPLES")
print("="*50)

# Example 1: Todo list manager
todos = []
todos.append("Buy groceries")
todos.append("Call dentist")
todos.append("Finish report")

print("\nTodo List:")
for i, task in enumerate(todos, 1):  # enumerate adds numbers
    print(f"{i}. {task}")

# Complete a task
completed = todos.pop(0)
print(f"\n✓ Completed: {completed}")
print(f"Remaining: {len(todos)} tasks")

# Example 2: Grade calculator
grades = [85, 92, 78, 95, 88, 91]

print(f"\nGrades: {grades}")
print(f"Highest: {max(grades)}")
print(f"Lowest: {min(grades)}")
print(f"Average: {sum(grades) / len(grades):.1f}")

# Remove lowest grade
grades.remove(min(grades))
print(f"After dropping lowest: {grades}")
print(f"New average: {sum(grades) / len(grades):.1f}")

# Example 3: Shopping cart with prices
cart_items = ["Laptop", "Mouse", "Keyboard"]
cart_prices = [999.99, 29.99, 79.99]

print("\nShopping Cart:")
total = 0
for i in range(len(cart_items)):
    print(f"{cart_items[i]}: ${cart_prices[i]}")
    total += cart_prices[i]
print(f"Total: ${total:.2f}")

# Example 4: User management
users = ["alice", "bob", "charlie"]

# Add new user
new_user = "diana"
if new_user not in users:
    users.append(new_user)
    print(f"\n✓ Added user: {new_user}")

# Remove user
users.remove("bob")
print(f"Active users: {users}")

# ============================================
# CONCEPT 11: Common Patterns
# ============================================

print("\n" + "="*50)
print("COMMON PATTERNS")
print("="*50)

# Pattern 1: Check if list is empty
my_list = []
if my_list:
    print("List has items")
else:
    print("List is empty")

# Pattern 2: Get unique items
numbers = [1, 2, 2, 3, 3, 3, 4]
unique = list(set(numbers))  # Convert to set and back
print(f"\nOriginal: {numbers}")
print(f"Unique: {unique}")

# Pattern 3: Combine lists
list_a = [1, 2, 3]
list_b = [4, 5, 6]
combined = list_a + list_b
print(f"\nCombined: {combined}")

# Pattern 4: Repeat items
repeated = ["hello"] * 3
print(f"Repeated: {repeated}")

# ============================================
# KEY TAKEAWAYS
# ============================================

print("\n" + "="*50)
print("KEY TAKEAWAYS")
print("="*50)
print("✓ Lists store multiple items in order")
print("✓ Index starts at 0: [0] = first, [-1] = last")
print("✓ .append(item) adds to end")
print("✓ .insert(index, item) adds at position")
print("✓ .remove(item) removes by value")
print("✓ .pop(index) removes by position and returns it")
print("✓ len() gets count, sum() adds numbers")
print("✓ .sort() arranges items")
print("✓ 'in' checks if item exists")
print("✓ Use .copy() to duplicate lists")
print("="*50)
