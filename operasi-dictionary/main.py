"""
data_dict for save my data
"""
data_dict = {
    "name": "Ahmad Andika",
    "age": 15,
    "is active": True
}

# Checking length of dictionary
LEN_DICT = len(data_dict)
print(LEN_DICT)  # Output is three 3, because we have three data in data_dict

# Check key is exist or not
CHECK_KEY = "name" in data_dict
print(CHECK_KEY)  # output is True, because we have say key in data_dict

# accesst key with get() method
GET_KEY = data_dict.get("age", "say tidak ada")
# Output is 15, because we have age key in data_dict and age have value 15
print(GET_KEY)
GET_KEY = data_dict.get("say", "say tidak ada")
print(GET_KEY)  # Output is "say tidak ada", because we not have say key in data_dict

# Update value with keys
data_dict.update({"name": "John Cena"})
print(data_dict["name"]) # Output is John Cena, because we changed value to "John Cena"

# Delete data
del data_dict["is active"]
print(data_dict) # Output is {'name': 'John Cena', 'age': 15}, because we already delete keys "is active" in data_dict
