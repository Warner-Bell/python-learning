"""
SOLUTIONS 06: Loops
====================
"""

print("EXERCISE 1: Print Numbers")
print("-" * 40)

for i in range(1, 11):
    print(i, end=" ")


print("\n\n\nEXERCISE 2: Sum Calculator")
print("-" * 40)

total = 0
for i in range(1, 101):
    total += i

print(f"Sum of 1 to 100 = {total}")


print("\n\nEXERCISE 3: Shopping Cart Total")
print("-" * 40)

prices = [19.99, 29.99, 9.99, 49.99, 15.99]
total = 0

for price in prices:
    total += price

print(f"Prices: {prices}")
print(f"Total: ${total:.2f}")


print("\n\nEXERCISE 4: Countdown")
print("-" * 40)

for i in range(10, 0, -1):
    print(f"{i}...")
print("Blast off!")


print("\n\nEXERCISE 5: Find Target")
print("-" * 40)

numbers = [3, 7, 2, 9, 4, 1, 8]
target = 9
found_index = -1

for i, num in enumerate(numbers):
    if num == target:
        found_index = i
        break

if found_index != -1:
    print(f"Found {target} at index {found_index}")
else:
    print(f"{target} not found")


print("\n\nEXERCISE 6: Even Numbers Only")
print("-" * 40)

for i in range(1, 21):
    if i % 2 != 0:  # If odd
        continue  # Skip it
    print(i, end=" ")


print("\n\n\nEXERCISE 7: Multiplication Table")
print("-" * 40)

for i in range(1, 6):
    for j in range(1, 6):
        result = i * j
        print(f"{result:3}", end=" ")  # :3 means 3 spaces wide
    print()  # New line


print("\nEXERCISE 8: Password Attempts")
print("-" * 40)

correct_password = "python123"
attempts = 0
max_attempts = 3

while attempts < max_attempts:
    password = input(f"Enter password (attempt {attempts + 1}/{max_attempts}): ")
    
    if password == correct_password:
        print("✓ Access granted!")
        break
    else:
        attempts += 1
        remaining = max_attempts - attempts
        if remaining > 0:
            print(f"✗ Wrong! {remaining} attempts remaining")
        else:
            print("✗ Locked out!")


print("\n\n" + "="*50)
print("KEY TAKEAWAYS:")
print("="*50)
print("1. for loops iterate over sequences")
print("2. while loops repeat while condition True")
print("3. range(start, stop, step) generates numbers")
print("4. break exits loop immediately")
print("5. continue skips to next iteration")
print("6. enumerate() gives index and value")
print("7. Always update while loop condition!")
print("="*50)
