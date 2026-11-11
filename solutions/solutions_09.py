"""
SOLUTIONS 09: Dictionaries and Data Structures
===============================================
🏆 Total Points: 80 points
"""

print("🎮 EXERCISE 1: User Profile Builder (10 points)")
print("-" * 40)

user_profile = {
    "username": "alice123",
    "email": "alice@example.com",
    "age": 25,
    "premium": True,
    "login_count": 42
}

print("User Profile:")
for key, value in user_profile.items():
    print(f"  {key}: {value}")

print("\n✅ +10 points earned!")


print("\n\n🎮 EXERCISE 2: Shopping Cart System (15 points)")
print("-" * 40)

cart = {
    "items": [
        {"name": "Laptop", "price": 999.99, "quantity": 1},
        {"name": "Mouse", "price": 29.99, "quantity": 2}
    ]
}

total = 0
print("Shopping Cart:")
for item in cart["items"]:
    item_total = item["price"] * item["quantity"]
    print(f"  {item['name']} x{item['quantity']}: ${item_total:.2f}")
    total += item_total

print(f"\nTotal: ${total:.2f}")
print("\n✅ +15 points earned!")


print("\n\n🎮 EXERCISE 3: Grade Book Manager (15 points)")
print("-" * 40)

gradebook = {
    "Alice": [85, 92, 88, 95],
    "Bob": [78, 85, 80, 88],
    "Charlie": [92, 95, 90, 93]
}

print("Grade Averages:")
highest_avg = 0
top_student = ""

for student, grades in gradebook.items():
    average = sum(grades) / len(grades)
    print(f"  {student}: {average:.1f}")
    
    if average > highest_avg:
        highest_avg = average
        top_student = student

print(f"\n🏆 Top Student: {top_student} with {highest_avg:.1f} average")
print("\n✅ +15 points earned!")


print("\n\n🎮 EXERCISE 4: Word Counter (10 points)")
print("-" * 40)

sentence = "python is awesome and python is fun"
word_count = {}

for word in sentence.split():
    word_count[word] = word_count.get(word, 0) + 1

print(f"Sentence: '{sentence}'")
print("\nWord counts:")
for word, count in word_count.items():
    print(f"  '{word}': {count}")

print("\n✅ +10 points earned!")


print("\n\n🎮 EXERCISE 5: Contact Book (15 points)")
print("-" * 40)

contacts = {
    "Alice": {"phone": "555-1234", "email": "alice@example.com", "city": "Seattle"},
    "Bob": {"phone": "555-5678", "email": "bob@example.com", "city": "Portland"},
    "Charlie": {"phone": "555-9012", "email": "charlie@example.com", "city": "Seattle"}
}

# Search for contact
search_name = "Alice"
if search_name in contacts:
    print(f"Found {search_name}:")
    for key, value in contacts[search_name].items():
        print(f"  {key}: {value}")

# Find all in Seattle
print("\nContacts in Seattle:")
for name, info in contacts.items():
    if info["city"] == "Seattle":
        print(f"  {name}: {info['phone']}")

print("\n✅ +15 points earned!")


print("\n\n🎮 EXERCISE 6: Inventory System (15 points)")
print("-" * 40)

inventory = [
    {"name": "Laptop", "quantity": 3, "price": 999.99, "category": "Electronics"},
    {"name": "Mouse", "quantity": 15, "price": 29.99, "category": "Electronics"},
    {"name": "Desk", "quantity": 2, "price": 299.99, "category": "Furniture"}
]

# Calculate total value
total_value = 0
for item in inventory:
    item_value = item["quantity"] * item["price"]
    total_value += item_value

print(f"Total Inventory Value: ${total_value:,.2f}")

# Find low stock items
print("\n⚠️  Low Stock Items (< 5):")
for item in inventory:
    if item["quantity"] < 5:
        print(f"  {item['name']}: {item['quantity']} units")

print("\n✅ +15 points earned!")


print("\n\n🏆 BONUS CHALLENGE: Nested Data Master (20 points)")
print("-" * 40)

company = {
    "departments": {
        "Engineering": {
            "employees": [
                {"name": "Alice", "role": "Senior Dev", "salary": 120000},
                {"name": "Bob", "role": "Junior Dev", "salary": 80000}
            ],
            "budget": 500000
        },
        "Sales": {
            "employees": [
                {"name": "Charlie", "role": "Sales Manager", "salary": 90000}
            ],
            "budget": 300000
        }
    }
}

# Calculate statistics
total_employees = 0
total_salaries = 0

print("Department Analysis:")
for dept_name, dept_data in company["departments"].items():
    dept_employees = len(dept_data["employees"])
    dept_salaries = sum(emp["salary"] for emp in dept_data["employees"])
    dept_avg = dept_salaries / dept_employees if dept_employees > 0 else 0
    
    total_employees += dept_employees
    total_salaries += dept_salaries
    
    print(f"\n{dept_name}:")
    print(f"  Employees: {dept_employees}")
    print(f"  Total Salaries: ${dept_salaries:,}")
    print(f"  Average Salary: ${dept_avg:,.2f}")
    print(f"  Budget: ${dept_data['budget']:,}")

company_avg = total_salaries / total_employees if total_employees > 0 else 0
print(f"\nCompany Totals:")
print(f"  Total Employees: {total_employees}")
print(f"  Total Salaries: ${total_salaries:,}")
print(f"  Company Average: ${company_avg:,.2f}")

print("\n✅ +20 BONUS points earned!")


print("\n\n" + "="*50)
print("🎊 CONGRATULATIONS!")
print("="*50)
print("📊 Total Points Earned: 80/80")
print("🏆 Achievement Unlocked: Dictionary Master!")
print("💡 Key Takeaways:")
print("   • Dictionaries organize data with key-value pairs")
print("   • Use .get() for safe access")
print("   • .items() loops through both keys and values")
print("   • Nested structures model complex data")
print("   • Perfect for JSON-like data")
print("="*50)
