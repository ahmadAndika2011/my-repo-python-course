# Tuples
my_data = ("Ahmad", "Andika", "Andika")
print(my_data)

# my_data[0] = "John" # We Can't chnage data in Tuples

# Set
my_data = {"Ahmad", "Andika", "Pratama"}
print(my_data)
# print(my_data[0]) # We can't see with index
for i, v in enumerate(my_data):
    print(f"{i+1}. {v}")
    # output is:
    # 1. Pratam
    # 2. Ahmad
    # 3. Andika

my_data.add("Hello There")  # This is for adding value to variable sets my_data
print(my_data)

my_data.update(["Johnson", "Djanggo"])
print(my_data)
