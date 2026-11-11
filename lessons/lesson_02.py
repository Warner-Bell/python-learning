"""
LESSON 02: Basic Operations and Math
=====================================

What you'll learn:
- How to do math in Python
- Different types of math operations
- Order of operations (like in school math)
- Useful math tricks for real programs
"""

# ============================================
# CONCEPT 1: Basic Math Operations
# ============================================

# Python is like a super-powered calculator
# You can do all the math you learned in school

# Addition (+)
total = 10 + 5
print("10 + 5 =", total)  # Output: 15

# Subtraction (-)
difference = 20 - 8
print("20 - 8 =", difference)  # Output: 12

# Multiplication (*)
product = 6 * 7
print("6 * 7 =", product)  # Output: 42

# Division (/)
quotient = 15 / 3
print("15 / 3 =", quotient)  # Output: 5.0 (always gives decimal)

# ============================================
# CONCEPT 2: Special Math Operations
# ============================================

# Floor Division (//) - Division but throw away the decimal
# Useful when you want whole numbers only
whole_division = 17 // 5
print("\n17 // 5 =", whole_division)  # Output: 3 (not 3.4)

# Modulo (%) - Get the REMAINDER after division
# Super useful for checking if numbers are even/odd
remainder = 17 % 5
print("17 % 5 =", remainder)  # Output: 2 (because 17 = 5*3 + 2)

# Real-world example: Is a number even?
number = 10
if number % 2 == 0:
    print(f"{number} is even!")  # Remainder is 0 when divided by 2

# Exponent (**) - Raise to a power
power = 2 ** 3
print("\n2 ** 3 =", power)  # Output: 8 (2 * 2 * 2)

# ============================================
# CONCEPT 3: Order of Operations (PEMDAS)
# ============================================

# Python follows the same math rules you learned in school:
# Parentheses, Exponents, Multiplication/Division, Addition/Subtraction

result1 = 2 + 3 * 4
print("\n2 + 3 * 4 =", result1)  # Output: 14 (not 20!)
# Why? Multiplication happens first: 3 * 4 = 12, then 2 + 12 = 14

result2 = (2 + 3) * 4
print("(2 + 3) * 4 =", result2)  # Output: 20
# Parentheses first: 2 + 3 = 5, then 5 * 4 = 20

# ============================================
# CONCEPT 4: Combining Operations
# ============================================

# You can do complex calculations in one line
price = 19.99
quantity = 3
tax_rate = 0.08  # 8% tax

# Calculate total with tax
subtotal = price * quantity
tax = subtotal * tax_rate
total = subtotal + tax

print(f"\nPrice: ${price}")
print(f"Quantity: {quantity}")
print(f"Subtotal: ${subtotal}")
print(f"Tax: ${tax:.2f}")  # .2f means 2 decimal places
print(f"Total: ${total:.2f}")

# ============================================
# CONCEPT 5: Shorthand Operations
# ============================================

# Instead of writing: score = score + 10
# You can write: score += 10

score = 0
print(f"\nStarting score: {score}")

score += 10  # Same as: score = score + 10
print(f"After +10: {score}")

score -= 3   # Same as: score = score - 3
print(f"After -3: {score}")

score *= 2   # Same as: score = score * 2
print(f"After *2: {score}")

score //= 4  # Same as: score = score // 4
print(f"After //4: {score}")

# ============================================
# CONCEPT 6: Real-World Examples
# ============================================

print("\n" + "="*50)
print("REAL-WORLD EXAMPLES")
print("="*50)

# Example 1: Split a bill evenly
bill_total = 87.50
number_of_people = 4
per_person = bill_total / number_of_people
print(f"\nBill: ${bill_total}")
print(f"Split {number_of_people} ways: ${per_person:.2f} each")

# Example 2: Calculate age in days
age_in_years = 25
days_per_year = 365
age_in_days = age_in_years * days_per_year
print(f"\nAge: {age_in_years} years")
print(f"That's approximately {age_in_days:,} days!")  # :, adds commas

# Example 3: Convert hours to minutes and seconds
hours = 2
minutes = hours * 60
seconds = minutes * 60
print(f"\n{hours} hours = {minutes} minutes = {seconds:,} seconds")

# Example 4: Check if a year is a leap year (divisible by 4)
year = 2024
if year % 4 == 0:
    print(f"\n{year} is a leap year!")
else:
    print(f"\n{year} is not a leap year")

# ============================================
# CONCEPT 7: Common Mistakes to Avoid
# ============================================

print("\n" + "="*50)
print("COMMON MISTAKES")
print("="*50)

# Mistake 1: Integer vs Float division
print("\n1. Division always gives float:")
print(f"   10 / 2 = {10 / 2} (not 5, but 5.0)")

# Mistake 2: Forgetting order of operations
print("\n2. Order matters:")
print(f"   2 + 3 * 4 = {2 + 3 * 4} (not 20!)")
print(f"   (2 + 3) * 4 = {(2 + 3) * 4} (use parentheses)")

# Mistake 3: Modulo confusion
print("\n3. Modulo gives REMAINDER:")
print(f"   17 % 5 = {17 % 5} (remainder, not quotient)")

# ============================================
# KEY TAKEAWAYS
# ============================================

print("\n" + "="*50)
print("KEY TAKEAWAYS")
print("="*50)
print("✓ Python can do all basic math operations")
print("✓ / gives float, // gives integer")
print("✓ % gives remainder (great for even/odd checks)")
print("✓ ** raises to a power")
print("✓ Use parentheses to control order")
print("✓ Shorthand: +=, -=, *=, /= saves typing")
print("="*50)
