"""
SOLUTIONS 04: Lists and Collections
====================================
"""

print("EXERCISE 1: Shopping List Manager")
print("-" * 40)

shopping_list = ["milk", "bread", "eggs"]
print("Starting list:", shopping_list)

shopping_list.append("butter")
print("After adding butter:", shopping_list)

shopping_list.insert(0, "cheese")
print("After adding cheese at start:", shopping_list)

shopping_list.remove("bread")
print("After removing bread:", shopping_list)

print(f"Final list has {len(shopping_list)} items")


print("\n\nEXERCISE 2: Grade Calculator")
print("-" * 40)

grades = [85, 92, 78, 95, 88, 91, 76]

print(f"Grades: {grades}")
print(f"Highest: {max(grades)}")
print(f"Lowest: {min(grades)}")
print(f"Average: {sum(grades) / len(grades):.1f}")

lowest = min(grades)
grades.remove(lowest)
print(f"\nAfter removing lowest ({lowest}):")
print(f"New grades: {grades}")
print(f"New average: {sum(grades) / len(grades):.1f}")


print("\n\nEXERCISE 3: Todo List")
print("-" * 40)

todos = []
todos.append("Buy groceries")
todos.append("Call dentist")
todos.append("Finish report")

print("Todo List:")
for i, task in enumerate(todos, 1):
    print(f"{i}. {task}")

completed = todos.pop(0)
print(f"\n✓ Completed: {completed}")

print("\nRemaining tasks:")
for i, task in enumerate(todos, 1):
    print(f"{i}. {task}")


print("\n\nEXERCISE 4: Top 5 Scores")
print("-" * 40)

scores = [78, 92, 85, 95, 88, 76, 91, 89, 94, 82]

print(f"All scores: {scores}")

scores.sort(reverse=True)  # Sort descending
top_5 = scores[:5]

print(f"Top 5 scores: {top_5}")


print("\n\nEXERCISE 5: List Comparison")
print("-" * 40)

list1 = ["apple", "banana", "orange", "grape"]
list2 = ["banana", "kiwi", "orange", "mango"]

common = []
for item in list1:
    if item in list2:
        common.append(item)

print(f"List 1: {list1}")
print(f"List 2: {list2}")
print(f"Common items: {common}")


print("\n\nEXERCISE 6: Price Calculator")
print("-" * 40)

items = ["Laptop", "Mouse", "Keyboard", "Monitor"]
prices = [999.99, 29.99, 79.99, 299.99]

print("Shopping Cart:")
total = 0
for i in range(len(items)):
    print(f"{items[i]}: ${prices[i]:.2f}")
    total += prices[i]

print(f"\nSubtotal: ${total:.2f}")

if total > 1000:
    discount = total * 0.10
    total = total - discount
    print(f"Discount (10%): -${discount:.2f}")

print(f"Final Total: ${total:.2f}")


print("\n\nEXERCISE 7: Duplicate Remover")
print("-" * 40)

numbers = [1, 2, 2, 3, 4, 4, 4, 5, 1, 6]

# Method 1: Using set (loses order)
unique_set = list(set(numbers))

# Method 2: Keeping order
unique_ordered = []
for num in numbers:
    if num not in unique_ordered:
        unique_ordered.append(num)

print(f"Original: {numbers}")
print(f"Unique (set): {unique_set}")
print(f"Unique (ordered): {unique_ordered}")


print("\n\nEXERCISE 8: List Reverser")
print("-" * 40)

original = [1, 2, 3, 4, 5]
reversed_list = original[::-1]  # Slice with step -1

print(f"Original: {original}")
print(f"Reversed: {reversed_list}")


print("\n\n" + "="*50)
print("KEY TAKEAWAYS:")
print("="*50)
print("1. Lists are ordered collections")
print("2. .append() adds to end, .insert() adds at position")
print("3. .remove() deletes by value, .pop() by index")
print("4. Use enumerate() to get index and value")
print("5. Slicing [start:end] gets portions")
print("6. [::-1] reverses a list")
print("7. 'in' checks membership")
print("8. len(), sum(), max(), min() are useful")
print("="*50)
