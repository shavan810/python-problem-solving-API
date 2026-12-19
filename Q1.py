# basic practise 
#Parse a complex nested JSON response and extract specific values.

import json
with open("api_practice_data.json",'r') as fl:
    res=json.load(fl)


# print(res["users"])
# print(res["users"][0]["name"])

#it will give all data 
# print(res)

#it will give only limited data 
# print(res["products"][:3])
# print(json.dumps(res["products"][:1], indent=4))

# print(res["products"][0]["title"])
# print(res["products"][0]["price"])
# print(res["users"][0]["address"]["city"])