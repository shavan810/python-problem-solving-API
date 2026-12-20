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

x = response["data"]["users"][1]["name"]
print(x)