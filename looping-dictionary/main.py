"""Looping for Dictionary"""

data = {
    "data1": {"id": 1, "username": "Ahmad"},
    "data2": {"id": 2, "username": "Andika"},
    "data3": {"id": 3, "username": "Pratama"},
}

# Get Keys
keys = data.keys()
print(keys)
# Output is dict_keys(['data1', 'data2', 'data3']), because we take keys from data

# Get Values
values = data.values()
print(values)
# Output is dict_values([{'id': 1, 'username': 'Ahmad'}, {'id': 2, 'username': 'Andika'}, {'id': 3, 'username': 'Pratama'}])
# Because we take values from keys[data1, data2, data3]

# Get all items
items = data.items()
print(items)
# Output is dict_items([('data1', {'id': 1, 'username': 'Ahmad'}), ('data2', {'id': 2, 'username': 'Andika'}), ('data3', {'id': 3, 'username': 'Pratama'})])
# because we create new tuples

# For Loop
print("\n", "="*5, "With keys() Method", "="*5)
for key in data.keys():
    print(f"{key} : {data.get(key)}")
    # Output is:
    # data1 : {'id': 1, 'username': 'Ahmad'}
    # data2 : {'id': 2, 'username': 'Andika'}
    # data3 : {'id': 3, 'username': 'Pratama'}

print("\n", "="*5, "With values() Method", "="*5)
for value in data.values():
    print(f"id : {value.get("id")} - username : {value.get("username")}")
    # Output is:
    # id : 1 - username : Ahmad
    # id : 2 - username : Andika
    # id : 3 - username : Pratama

print("\n", "="*5, "With items() Method", "="*5)
for key, value in data.items():
    print(f"{key} : ID : {value.get("id")} | USERNAME : {value.get("username")}")
    # Output is:
    # data1 : ID : 1 | USERNAME : Ahmad
    # data2 : ID : 2 | USERNAME : Andika
    # data3 : ID : 3 | USERNAME : Pratama
