# Remove duplicate records based on user ID. 
users = [
    {"user_id": 101, "name": "Rahul"},
    {"user_id": 102, "name": "Amit"},
    {"user_id": 101, "name": "Rahul"},
    {"user_id": 103, "name": "Priya"},
    {"user_id": 102, "name": "Amit"}
]

all_keys=[]
unique=set()

for i in users:
    if i["user_id"] not in unique:
        all_keys.append(i["user_id"])
        # unique.add(all_keys)
        unique.add(i["user_id"])
print("all key is :- ", all_keys)
print("unique key is :- ",unique)