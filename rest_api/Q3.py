response = {
    "status": "success",
    "data": {
        "users": [
            {"id": 1, "name": "Rahul", "active": True},
            {"id": 2, "name": "Amit", "active": False},
            {"id": 3, "name": "Priya", "active": True}
        ]
    }
}

# x = response["data"]["users"][1]["name"]
# print(x)

# active_users = [
#     user["name"]
#     for user in response["data"]["users"]
#     if user["active"] == True
# ]

active_users = []

for user in response["data"]["users"]:
    if user["active"] == True:
        active_users.append(user["name"])

print("Active users:", active_users)
print("Count:", len(active_users))

