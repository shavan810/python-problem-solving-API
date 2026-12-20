import json
from collections import defaultdict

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