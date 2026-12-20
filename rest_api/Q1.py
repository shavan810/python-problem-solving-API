
import json
from collections import defaultdict

"""

# =====================================================
# Q1. Parse a complex nested JSON response and extract
#     specific values.
# =====================================================

data = {
    "user": {
        "id": 101,
        "name": "Rahul",
        "address": {
            "city": "Nashik",
            "state": "Maharashtra"
        }
    }
}

# Access nested values using keys
user_id = data["user"]["id"]
name = data["user"]["name"]
city = data["user"]["address"]["city"]

print("Q1:", user_id, name, city)
# 101 Rahul Nashik
"""



# =====================================================
# Q2. Find missing keys in a JSON object.
# =====================================================

user = {
    "id": 101,
    "name": "Rahul",
    "email": "rahul@gmail.com"
}

required_keys = ["id", "name", "email", "age", "phone"]

missing_keys = []

for key in required_keys:
    if key not in user:
        missing_keys.append(key)

print("Q2:", missing_keys)


# =====================================================
# Q3. Remove duplicate records based on user ID.
# =====================================================

users = [
    {"id": 1, "name": "Rahul"},
    {"id": 2, "name": "Amit"},
    {"id": 1, "name": "Rahul"},
    {"id": 3, "name": "Priya"},
    {"id": 2, "name": "Amit"}
]

unique_users = []
seen_ids = set()

for user in users:
    if user["id"] not in seen_ids:
        unique_users.append(user)
        seen_ids.add(user["id"])

print("Q3:", unique_users)


# =====================================================
# Q4. Merge two JSON objects without overwriting
#     existing values incorrectly.
# =====================================================

obj1 = {
    "id": 1,
    "name": "Rahul",
    "address": {"city": "Nashik"}
}

obj2 = {
    "name": "Amit",
    "age": 25,
    "address": {"state": "Maharashtra"}
}

def merge_json(a, b):
    result = a.copy()

    for key, value in b.items():

        if key not in result:
            result[key] = value

        elif isinstance(result[key], dict) and isinstance(value, dict):
            result[key] = merge_json(result[key], value)

    return result

merged = merge_json(obj1, obj2)

print("Q4:", merged)


# =====================================================
# Q5. Sort JSON records based on multiple fields.
# =====================================================

students = [
    {"name": "Rahul", "age": 22, "marks": 80},
    {"name": "Amit", "age": 21, "marks": 90},
    {"name": "Priya", "age": 22, "marks": 95},
    {"name": "Neha", "age": 21, "marks": 85}
]

# First sort by age, then marks (descending)
sorted_students = sorted(
    students,
    key=lambda x: (x["age"], -x["marks"])
)

print("Q5:", sorted_students)


# =====================================================
# Q6. Group JSON records by category.
# =====================================================

products = [
    {"name": "Laptop", "category": "Electronics"},
    {"name": "Mobile", "category": "Electronics"},
    {"name": "Shirt", "category": "Clothing"},
    {"name": "Jeans", "category": "Clothing"},
    {"name": "Book", "category": "Education"}
]

grouped = defaultdict(list)

for product in products:
    category = product["category"]
    grouped[category].append(product)

grouped = dict(grouped)

print("Q6:", grouped)


# =====================================================
# Q7. Convert a list of JSON objects into a dictionary
#     using ID as key.
# =====================================================

users = [
    {"id": 101, "name": "Rahul"},
    {"id": 102, "name": "Amit"},
    {"id": 103, "name": "Priya"}
]

user_dict = {}

for user in users:
    user_dict[user["id"]] = user

print("Q7:", user_dict)


# =====================================================
# Q8. Handle deeply nested JSON using recursion.
#     Find a particular key at any nesting level.
# =====================================================

data = {
    "user": {
        "name": "Rahul",
        "details": {
            "address": {
                "city": "Nashik"
            }
        }
    },
    "company": {
        "location": {
            "city": "Pune"
        }
    }
}

def find_key(data, target):

    if isinstance(data, dict):

        for key, value in data.items():

            if key == target:
                print(value)

            find_key(value, target)

    elif isinstance(data, list):

        for item in data:
            find_key(item, target)

print("Q8:")
find_key(data, "city")


# =====================================================
# Q9. Flatten nested JSON into a single-level dictionary.
# =====================================================

data = {
    "user": {
        "name": "Rahul",
        "address": {
            "city": "Nashik",
            "pin": 422001
        }
    },
    "age": 22
}

def flatten_json(data, parent_key=""):

    result = {}

    for key, value in data.items():

        new_key = f"{parent_key}.{key}" if parent_key else key

        if isinstance(value, dict):

            result.update(flatten_json(value, new_key))

        else:
            result[new_key] = value

    return result

flattened = flatten_json(data)

print("Q9:", flattened)


# =====================================================
# Q10. Compare two JSON objects and identify changed
#      fields.
# =====================================================

old_data = {
    "id": 101,
    "name": "Rahul",
    "age": 22,
    "address": {
        "city": "Nashik"
    }
}

new_data = {
    "id": 101,
    "name": "Rahul Singh",
    "age": 23,
    "address": {
        "city": "Pune"
    },
    "email": "rahul@gmail.com"
}

def compare_json(old, new, parent=""):

    changes = {}

    all_keys = set(old.keys()) | set(new.keys())

    for key in all_keys:

        path = f"{parent}.{key}" if parent else key

        if key not in old:
            changes[path] = {
                "status": "Added",
                "new": new[key]
            }

        elif key not in new:
            changes[path] = {
                "status": "Removed",
                "old": old[key]
            }

        elif isinstance(old[key], dict) and isinstance(new[key], dict):

            changes.update(
                compare_json(old[key], new[key], path)
            )

        elif old[key] != new[key]:

            changes[path] = {
                "status": "Changed",
                "old": old[key],
                "new": new[key]
            }

    return changes

result = compare_json(old_data, new_data)

print("Q10:", result)

