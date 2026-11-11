"""
SOLUTIONS 02: Basic Operations and Math
========================================
"""

print("EXERCISE 1: Restaurant Bill Calculator")
print("-" * 40)

meal_cost = 45.50
tip_percent = 18
tip_amount = meal_cost * tip_percent / 100
total = meal_cost + tip_amount

print(f"Meal cost: ${meal_cost:.2f}")
print(f"Tip ({tip_percent}%): ${tip_amount:.2f}")
print(f"Total: ${total:.2f}")


print("\n\nEXERCISE 2: Temperature Feelings")
print("-" * 40)

temperature = 72

if temperature >= 65 and temperature <= 75:
    print(f"{temperature}°F is comfortable!")
else:
    print(f"{temperature}°F is not comfortable")

# Test with different temperatures
for temp in [60, 70, 80]:
    if temp >= 65 and temp <= 75:
        print(f"{temp}°F is comfortable!")
    else:
        print(f"{temp}°F is not comfortable")


print("\n\nEXERCISE 3: Even or Odd Checker")
print("-" * 40)

numbers = [17, 24, 33, 100]

for number in numbers:
    if number % 2 == 0:
        print(f"{number} is even")
    else:
        print(f"{number} is odd")

print("\nExplanation:")
print("- If number % 2 equals 0, there's no remainder = even")
print("- If number % 2 equals 1, there's a remainder = odd")


print("\n\nEXERCISE 4: Bulk Discount Calculator")
print("-" * 40)

item_price = 12.99
quantity = 15

subtotal = item_price * quantity
print(f"Item price: ${item_price}")
print(f"Quantity: {quantity}")
print(f"Subtotal: ${subtotal:.2f}")

if quantity >= 10:
    discount = subtotal * 0.15  # 15% discount
    final_total = subtotal - discount
    print(f"Bulk discount (15%): -${discount:.2f}")
    print(f"Final total: ${final_total:.2f}")
    print(f"You saved: ${discount:.2f}!")
else:
    print(f"Final total: ${subtotal:.2f}")
    print("(No bulk discount - need 10+ items)")


print("\n\nEXERCISE 5: Time Converter")
print("-" * 40)

total_seconds = 3725

# Calculate hours (how many complete hours fit?)
hours = total_seconds // 3600  # 3600 seconds in an hour

# Calculate remaining seconds after removing hours
remaining_after_hours = total_seconds % 3600

# Calculate minutes from remaining seconds
minutes = remaining_after_hours // 60

# Calculate final remaining seconds
seconds = remaining_after_hours % 60

print(f"{total_seconds} seconds = {hours} hours, {minutes} minutes, {seconds} seconds")

print("\nStep-by-step:")
print(f"1. {total_seconds} // 3600 = {hours} hours")
print(f"2. {total_seconds} % 3600 = {remaining_after_hours} seconds left")
print(f"3. {remaining_after_hours} // 60 = {minutes} minutes")
print(f"4. {remaining_after_hours} % 60 = {seconds} seconds left")


print("\n\nEXERCISE 6: Circle Calculator")
print("-" * 40)

radius = 5
pi = 3.14159

circumference = 2 * pi * radius
area = pi * radius ** 2

print(f"Circle with radius {radius}:")
print(f"Circumference: {circumference:.2f}")
print(f"Area: {area:.2f}")

print("\nFormulas used:")
print("- Circumference = 2 × π × radius")
print("- Area = π × radius²")


print("\n\nEXERCISE 7: Savings Goal Tracker")
print("-" * 40)

savings_goal = 1000
current_savings = 0

print(f"Savings goal: ${savings_goal}")
print(f"Starting amount: ${current_savings}\n")

# Week 1
current_savings += 50
print(f"Week 1: Deposited $50 → Total: ${current_savings}")

# Week 2
current_savings += 75
print(f"Week 2: Deposited $75 → Total: ${current_savings}")

# Week 3
current_savings += 100
print(f"Week 3: Deposited $100 → Total: ${current_savings}")

# Week 4
current_savings += 80
print(f"Week 4: Deposited $80 → Total: ${current_savings}")

# Check progress
if current_savings >= savings_goal:
    print(f"\n🎉 Goal reached! You saved ${current_savings}!")
else:
    still_needed = savings_goal - current_savings
    print(f"\nStill need: ${still_needed} to reach goal")
    weeks_needed = still_needed // 75  # Assuming $75/week average
    print(f"At $75/week, need about {weeks_needed} more weeks")


print("\n\nEXERCISE 8: Order of Operations Challenge")
print("-" * 40)

expression1 = 10 + 5 * 2
expression2 = (10 + 5) * 2
expression3 = 10 + 5 * 2 ** 2
expression4 = (10 + 5) * 2 ** 2

print(f"10 + 5 * 2 = {expression1}")
print("  → Multiplication first: 5 * 2 = 10")
print("  → Then addition: 10 + 10 = 20\n")

print(f"(10 + 5) * 2 = {expression2}")
print("  → Parentheses first: 10 + 5 = 15")
print("  → Then multiplication: 15 * 2 = 30\n")

print(f"10 + 5 * 2 ** 2 = {expression3}")
print("  → Exponent first: 2 ** 2 = 4")
print("  → Then multiplication: 5 * 4 = 20")
print("  → Then addition: 10 + 20 = 30\n")

print(f"(10 + 5) * 2 ** 2 = {expression4}")
print("  → Parentheses first: 10 + 5 = 15")
print("  → Then exponent: 2 ** 2 = 4")
print("  → Then multiplication: 15 * 4 = 60")


print("\n\n" + "="*50)
print("KEY TAKEAWAYS:")
print("="*50)
print("1. Math operations follow PEMDAS order")
print("2. Use // for whole number division")
print("3. Use % to get remainders (great for even/odd)")
print("4. Shorthand operators (+=, -=) save time")
print("5. Always use parentheses when order matters")
print("6. Format numbers with :.2f for money")
print("="*50)
