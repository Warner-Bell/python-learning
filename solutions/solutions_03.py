"""
SOLUTIONS 03: Strings and Text Manipulation
============================================
"""

print("EXERCISE 1: Name Formatter")
print("-" * 40)

raw_input = "  jOhN dOe  "
formatted_name = raw_input.strip().title()

print(f"Raw: '{raw_input}'")
print(f"Formatted: '{formatted_name}'")


print("\n\nEXERCISE 2: Email Validator")
print("-" * 40)

emails = ["user@example.com", "invalid.email", "test@site.co"]

for email in emails:
    if "@" in email and "." in email:
        print(f"✓ '{email}' is valid")
    else:
        print(f"✗ '{email}' is invalid")


print("\n\nEXERCISE 3: Username Generator")
print("-" * 40)

full_name = "Alice Marie Johnson"
username = full_name.lower().replace(" ", ".")

print(f"Full name: {full_name}")
print(f"Username: {username}")


print("\n\nEXERCISE 4: Password Strength Checker")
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
    print("Strength: Strong ✓")
else:
    print("Strength: Weak ✗")


print("\n\nEXERCISE 5: Text Statistics")
print("-" * 40)

sentence = "The quick brown fox jumps over the lazy dog"

char_count = len(sentence)
word_count = len(sentence.split())
the_count = sentence.lower().count("the")

print(f"Sentence: '{sentence}'")
print(f"Characters: {char_count}")
print(f"Words: {word_count}")
print(f"'the' appears: {the_count} times")


print("\n\nEXERCISE 6: CSV Parser")
print("-" * 40)

data = "John,Doe,35,Engineer,Seattle"
parts = data.split(",")

first_name = parts[0]
last_name = parts[1]
age = parts[2]
job = parts[3]
city = parts[4]

print(f"Name: {first_name} {last_name}")
print(f"Age: {age}")
print(f"Job: {job}")
print(f"City: {city}")


print("\n\nEXERCISE 7: URL Builder")
print("-" * 40)

base_url = "https://example.com/search?q="
search_term = "Python Programming"
encoded_term = search_term.replace(" ", "+")
full_url = base_url + encoded_term

print(f"Search term: '{search_term}'")
print(f"Full URL: {full_url}")


print("\n\n" + "="*50)
print("KEY TAKEAWAYS:")
print("="*50)
print("1. .strip() removes whitespace")
print("2. .title() capitalizes properly")
print("3. .lower() and .upper() change case")
print("4. .replace() swaps text")
print("5. .split() breaks strings into lists")
print("6. 'in' checks if text contains something")
print("7. len() counts characters")
print("="*50)
