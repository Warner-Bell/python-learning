# Week 3, Day 1: List Comprehensions - Python's Superpower

**Goal**: Master list comprehensions for clean, efficient data transformations.

---

## The Concept (5 min)

List comprehensions are Python's way of creating lists from other iterables in a single, readable line.

**Basic syntax**:
```python
# Traditional loop
squares = []
for x in range(10):
    squares.append(x ** 2)

# List comprehension (same result)
squares = [x ** 2 for x in range(10)]
```

**With condition**:
```python
# Traditional
evens = []
for x in range(10):
    if x % 2 == 0:
        evens.append(x)

# Comprehension
evens = [x for x in range(10) if x % 2 == 0]
```

**With transformation and condition**:
```python
# Get squares of even numbers only
even_squares = [x ** 2 for x in range(10) if x % 2 == 0]
# [0, 4, 16, 36, 64]
```

---

## Comprehension Patterns

**Transform each item**:
```python
names = ["alice", "bob", "charlie"]
upper_names = [name.upper() for name in names]
# ["ALICE", "BOB", "CHARLIE"]
```

**Filter items**:
```python
numbers = [1, -2, 3, -4, 5]
positives = [n for n in numbers if n > 0]
# [1, 3, 5]
```

**Transform and filter**:
```python
# Square only positive numbers
squared_positives = [n ** 2 for n in numbers if n > 0]
# [1, 9, 25]
```

**Conditional expression (ternary)**:
```python
# Transform differently based on condition
labels = ["even" if n % 2 == 0 else "odd" for n in range(5)]
# ["even", "odd", "even", "odd", "even"]
```

**Nested loops**:
```python
# Flatten a matrix
matrix = [[1, 2], [3, 4], [5, 6]]
flat = [num for row in matrix for num in row]
# [1, 2, 3, 4, 5, 6]

# All combinations
colors = ["red", "blue"]
sizes = ["S", "M", "L"]
combos = [(c, s) for c in colors for s in sizes]
# [("red", "S"), ("red", "M"), ("red", "L"), ("blue", "S"), ...]
```

---

## Dict and Set Comprehensions

**Dictionary comprehension**:
```python
# Create dict from lists
names = ["alice", "bob"]
ages = [25, 30]
people = {name: age for name, age in zip(names, ages)}
# {"alice": 25, "bob": 30}

# Transform dict
prices = {"apple": 1.0, "banana": 0.5}
doubled = {k: v * 2 for k, v in prices.items()}
# {"apple": 2.0, "banana": 1.0}

# Filter dict
expensive = {k: v for k, v in prices.items() if v > 0.75}
# {"apple": 1.0}
```

**Set comprehension**:
```python
# Unique values with transformation
words = ["hello", "world", "hello", "python"]
unique_lengths = {len(w) for w in words}
# {5, 6}
```

---

## Exercise 1: Comprehension Practice

Create `week-3/project/comprehensions.py`:

```python
"""
List Comprehension Practice
"""

# Sample data
files = [
    {"name": "report.pdf", "size": 1024, "type": "document"},
    {"name": "photo.jpg", "size": 2048, "type": "image"},
    {"name": "data.csv", "size": 512, "type": "data"},
    {"name": "script.py", "size": 256, "type": "code"},
    {"name": "backup.zip", "size": 4096, "type": "archive"},
    {"name": "notes.txt", "size": 128, "type": "document"},
    {"name": "logo.png", "size": 1536, "type": "image"},
]

print("=== List Comprehension Exercises ===\n")

# 1. Get all filenames
filenames = [f["name"] for f in files]
print(f"1. Filenames: {filenames}")

# 2. Get files larger than 1000 bytes
large_files = [f["name"] for f in files if f["size"] > 1000]
print(f"2. Large files (>1KB): {large_files}")

# 3. Get total size of all files
total_size = sum(f["size"] for f in files)  # Generator expression
print(f"3. Total size: {total_size} bytes")

# 4. Group files by type (dict comprehension)
types = {f["type"] for f in files}  # Get unique types first
by_type = {t: [f["name"] for f in files if f["type"] == t] for t in types}
print(f"4. By type: {by_type}")

# 5. Create size labels
size_labels = [
    f"{f['name']}: {'large' if f['size'] > 1000 else 'small'}"
    for f in files
]
print(f"5. Size labels: {size_labels}")

# 6. Get extensions
extensions = [f["name"].split(".")[-1] for f in files]
print(f"6. Extensions: {extensions}")

# 7. Unique extensions (set comprehension)
unique_ext = {f["name"].split(".")[-1] for f in files}
print(f"7. Unique extensions: {unique_ext}")

# 8. Files with size in KB
files_kb = [
    {**f, "size_kb": f["size"] / 1024}
    for f in files
]
print(f"8. First file with KB: {files_kb[0]}")

# 9. Filter and transform in one
image_sizes = {
    f["name"]: f["size"]
    for f in files
    if f["type"] == "image"
}
print(f"9. Image sizes: {image_sizes}")

# 10. Nested: flatten file info
flat_info = [
    (f["name"], key, value)
    for f in files
    for key, value in f.items()
    if key != "name"
]
print(f"10. Flat info (first 3): {flat_info[:3]}")
```

---

## Exercise 2: Real-World Transformations

Create `week-3/project/transformations.py`:

```python
"""
Real-World Data Transformations
Using comprehensions for practical tasks
"""
import json

# Simulated API response
api_response = {
    "users": [
        {"id": 1, "name": "Alice", "email": "alice@example.com", "active": True},
        {"id": 2, "name": "Bob", "email": "bob@example.com", "active": False},
        {"id": 3, "name": "Charlie", "email": "charlie@example.com", "active": True},
        {"id": 4, "name": "Diana", "email": "diana@example.com", "active": True},
    ],
    "posts": [
        {"id": 1, "user_id": 1, "title": "Hello World", "likes": 10},
        {"id": 2, "user_id": 1, "title": "Python Tips", "likes": 25},
        {"id": 3, "user_id": 2, "title": "My Journey", "likes": 5},
        {"id": 4, "user_id": 3, "title": "Tech News", "likes": 15},
        {"id": 5, "user_id": 1, "title": "Best Practices", "likes": 30},
    ]
}

users = api_response["users"]
posts = api_response["posts"]

print("=== Data Transformation Examples ===\n")

# 1. Extract specific fields
user_emails = [{"name": u["name"], "email": u["email"]} for u in users]
print(f"1. User emails: {user_emails}")

# 2. Filter active users
active_users = [u["name"] for u in users if u["active"]]
print(f"2. Active users: {active_users}")

# 3. Create lookup dict (id -> user)
user_lookup = {u["id"]: u for u in users}
print(f"3. User lookup[1]: {user_lookup[1]['name']}")

# 4. Count posts per user
post_counts = {
    u["name"]: len([p for p in posts if p["user_id"] == u["id"]])
    for u in users
}
print(f"4. Post counts: {post_counts}")

# 5. Get popular posts (likes > 10)
popular = [p["title"] for p in posts if p["likes"] > 10]
print(f"5. Popular posts: {popular}")

# 6. Join users and posts
user_posts = [
    {
        "user": user_lookup[p["user_id"]]["name"],
        "title": p["title"],
        "likes": p["likes"]
    }
    for p in posts
]
print(f"6. User posts: {user_posts[:2]}")

# 7. Aggregate: total likes per user
likes_per_user = {
    u["name"]: sum(p["likes"] for p in posts if p["user_id"] == u["id"])
    for u in users
}
print(f"7. Likes per user: {likes_per_user}")

# 8. Top poster
top_poster = max(post_counts.items(), key=lambda x: x[1])
print(f"8. Top poster: {top_poster[0]} ({top_poster[1]} posts)")

# 9. Normalize data (lowercase emails)
normalized_users = [
    {**u, "email": u["email"].lower()}
    for u in users
]
print(f"9. Normalized: {normalized_users[0]}")

# 10. Create index (email -> user_id)
email_index = {u["email"].lower(): u["id"] for u in users}
print(f"10. Email index: {email_index}")
```

---

## Exercise 3: Utility Module

Create `week-3/project/utils.py`:

```python
"""
Utility Functions Using Comprehensions
Reusable data transformation utilities
"""
from typing import List, Dict, Any, Callable, Optional

def pluck(items: List[Dict], key: str) -> List[Any]:
    """Extract a single field from list of dicts."""
    return [item[key] for item in items if key in item]

def where(items: List[Dict], **conditions) -> List[Dict]:
    """Filter items matching all conditions."""
    def matches(item):
        return all(item.get(k) == v for k, v in conditions.items())
    return [item for item in items if matches(item)]

def group_by(items: List[Dict], key: str) -> Dict[Any, List[Dict]]:
    """Group items by a key value."""
    keys = {item[key] for item in items if key in item}
    return {k: [item for item in items if item.get(key) == k] for k in keys}

def index_by(items: List[Dict], key: str) -> Dict[Any, Dict]:
    """Create lookup dict indexed by key."""
    return {item[key]: item for item in items if key in item}

def unique(items: List, key: Optional[Callable] = None) -> List:
    """Get unique items, optionally by key function."""
    if key is None:
        return list(dict.fromkeys(items))
    seen = set()
    result = []
    for item in items:
        k = key(item)
        if k not in seen:
            seen.add(k)
            result.append(item)
    return result

def flatten(nested: List[List]) -> List:
    """Flatten one level of nesting."""
    return [item for sublist in nested for item in sublist]

def chunk(items: List, size: int) -> List[List]:
    """Split list into chunks of given size."""
    return [items[i:i + size] for i in range(0, len(items), size)]

def transform(items: List[Dict], mapping: Dict[str, str]) -> List[Dict]:
    """Rename keys in list of dicts."""
    return [
        {mapping.get(k, k): v for k, v in item.items()}
        for item in items
    ]

def select(items: List[Dict], keys: List[str]) -> List[Dict]:
    """Select only specified keys from dicts."""
    return [
        {k: item[k] for k in keys if k in item}
        for item in items
    ]

def reject(items: List[Dict], keys: List[str]) -> List[Dict]:
    """Remove specified keys from dicts."""
    return [
        {k: v for k, v in item.items() if k not in keys}
        for item in items
    ]


# Test the utilities
if __name__ == "__main__":
    users = [
        {"id": 1, "name": "Alice", "role": "admin", "active": True},
        {"id": 2, "name": "Bob", "role": "user", "active": False},
        {"id": 3, "name": "Charlie", "role": "user", "active": True},
        {"id": 4, "name": "Diana", "role": "admin", "active": True},
    ]
    
    print("=== Utility Functions Test ===\n")
    
    print(f"pluck names: {pluck(users, 'name')}")
    print(f"where role=admin: {pluck(where(users, role='admin'), 'name')}")
    print(f"group_by role: {group_by(users, 'role')}")
    print(f"index_by id: {index_by(users, 'id')[1]['name']}")
    
    items = [1, 2, 2, 3, 3, 3]
    print(f"unique: {unique(items)}")
    
    nested = [[1, 2], [3, 4], [5, 6]]
    print(f"flatten: {flatten(nested)}")
    
    print(f"chunk: {chunk([1,2,3,4,5,6,7], 3)}")
    
    renamed = transform(users, {"name": "username", "role": "permission"})
    print(f"transform: {renamed[0]}")
    
    selected = select(users, ["name", "role"])
    print(f"select: {selected[0]}")
    
    rejected = reject(users, ["id", "active"])
    print(f"reject: {rejected[0]}")
```

---

## When NOT to Use Comprehensions

```python
# Too complex - use regular loop
# Bad:
result = [
    transform(x) 
    for x in items 
    if condition1(x) and condition2(x) 
    for y in x.children 
    if y.active
]

# Better:
result = []
for x in items:
    if not (condition1(x) and condition2(x)):
        continue
    for y in x.children:
        if y.active:
            result.append(transform(x))

# Side effects - use regular loop
# Bad (doesn't work as expected):
[print(x) for x in items]  # Creates useless list of Nones

# Good:
for x in items:
    print(x)
```

**Rule of thumb**: If it doesn't fit on one line or requires mental gymnastics to understand, use a regular loop.

---

## Key Takeaways

1. `[expr for item in iterable]` - basic comprehension
2. `[expr for item in iterable if condition]` - with filter
3. `{key: value for item in iterable}` - dict comprehension
4. `{expr for item in iterable}` - set comprehension
5. Comprehensions are faster than equivalent loops
6. Keep them simple; complex logic belongs in regular loops

---

## Tomorrow's Preview

Day 2: String formatting with f-strings. We'll build clean output formatting for our utility module.

---

*Rewrite loops from your Week 1-2 code as comprehensions. See what's cleaner.*
