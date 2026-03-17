# copy and pop dictionary

data_user = {
    "user1": "Ahmad",
    "user2": "Andika",
    "user3": "Pratama"
}

# How to Copy is True
copy_data_user = data_user.copy()

print(f"ID Real Data : {hex(id(data_user))}")
print(f"ID Copying from Real Data : {hex(id(copy_data_user))}")
# ID data_user and copy_data_user is not same, so this method is True

# pop()
print("\n", "="*5, "POP Method", "="*5)
user_1 = copy_data_user.pop("user1")
print(user_1)  # Output is Ahmad, because we cut items with keys "user1", and then "user1" is missing in copy_data_user

# popitem(), only for last items, and made into tuples
last_user = copy_data_user.popitem()
print(last_user) # Output is ('user3', 'Pratama'), because we cut keys and value, and then put in tuples

