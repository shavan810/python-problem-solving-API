import json

with open("api_practice_data.json","r") as fl:
    res=json.load(fl)
# print(len(res))

value=[]
for i in res:
    value.append(i)

# print(" , ".join(value))

names = []

for user in res["users"]:
    names.append(user["name"])

print(names)