#Find missing keys in a JSON object..---Missing key find karne hai
data={
    "name":"shavan Singh",
    "age":24
}

key_list=["name","age","city"]
key_miss=[]

for i in key_list:
    if i not in data:
        key_miss.append(i)
print('missing key is :'," ".join(key_miss))
        

