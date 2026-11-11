"""
SOLUTIONS 05: Conditional Statements
=====================================
"""

print("EXERCISE 1: Voting Eligibility")
print("-" * 40)

age = 17

if age >= 18:
    print("You can vote!")
else:
    print("You cannot vote yet")


print("\n\nEXERCISE 2: Temperature Advisor")
print("-" * 40)

temp = 75

if temp > 80:
    print("Wear shorts")
elif temp >= 60:
    print("Wear light jacket")
else:
    print("Wear heavy coat")


print("\n\nEXERCISE 3: Grade Calculator")
print("-" * 40)

score = 87

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

print(f"Score {score} = Grade {grade}")


print("\n\nEXERCISE 4: Login System")
print("-" * 40)

username = "admin"
password = "pass123"

if username == "admin" and password == "pass123":
    print("✓ Login successful!")
else:
    print("✗ Invalid credentials")


print("\n\nEXERCISE 5: Discount Calculator")
print("-" * 40)

amount = 150

print(f"Original amount: ${amount}")

if amount >= 100:
    discount_percent = 20
elif amount >= 50:
    discount_percent = 10
else:
    discount_percent = 0

discount_amount = amount * (discount_percent / 100)
final_price = amount - discount_amount

print(f"Discount ({discount_percent}%): ${discount_amount:.2f}")
print(f"Final price: ${final_price:.2f}")


print("\n\nEXERCISE 6: Even or Odd")
print("-" * 40)

number = 17

if number % 2 == 0:
    print(f"{number} is Even")
else:
    print(f"{number} is Odd")


print("\n\nEXERCISE 7: Age Category")
print("-" * 40)

age = 35

if age <= 12:
    category = "Child"
elif age <= 19:
    category = "Teen"
elif age <= 64:
    category = "Adult"
else:
    category = "Senior"

print(f"Age {age}: {category}")


print("\n\nEXERCISE 8: Password Validator")
print("-" * 40)

password = "MyPass123"

has_length = len(password) >= 8
has_upper = any(c.isupper() for c in password)
has_lower = any(c.islower() for c in password)
has_number = any(c.isdigit() for c in password)

print(f"Password: {password}")
print(f"Length >= 8: {has_length}")
print(f"Has uppercase: {has_upper}")
print(f"Has lowercase: {has_lower}")
print(f"Has number: {has_number}")

if has_length and has_upper and has_lower and has_number:
    print("\n✓ Valid password")
else:
    print("\n✗ Invalid password")
    if not has_length:
        print("  - Must be at least 8 characters")
    if not has_upper:
        print("  - Must have uppercase letter")
    if not has_lower:
        print("  - Must have lowercase letter")
    if not has_number:
        print("  - Must have number")


print("\n\n" + "="*50)
print("KEY TAKEAWAYS:")
print("="*50)
print("1. if/elif/else makes decisions")
print("2. Use == for equality, != for inequality")
print("3. and requires both conditions True")
print("4. or requires at least one True")
print("5. Indentation shows what's inside if block")
print("6. Check ranges with: if 10 < x < 20")
print("="*50)
