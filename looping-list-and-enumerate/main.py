# Looping and Enumerate

# For Loop
print("="*5, "With For Loop", "="*5)
my_list = ["Ahmad", "Andika", "Pratama"]
for i in my_list:
    print(i)
    # Output is: Because i = value one per one in my list
    # Ahmad
    # Andika
    # Pratama

# For Loop And Range
print("\n", "="*5, "With For Loop And Range", "="*5)
my_list = ["Ahmad", "Andika", "Pratama"]
for i in range(len(my_list)):
    print(my_list[i])
    # Output is: Because i is index, so we printed my_list[i] and i will up one per one
    # Ahmad
    # Andika
    # Pratama

# While Loop
print("\n", "="*5, "While Loop", "="*5)
my_list = ["Ahmad", "Andika", "Pratama"]
i = 0
while i < len(my_list):
    print(my_list[i])
    i += 1
    # Output is: Because i is index, so we printed my_list[i] and i will up one per one
    # Ahmad
    # Andika
    # Pratama

# List Comprehension
print("\n", "="*5, "List Comprehension", "="*5)
my_list = ["Ahmad", "Andika", "Pratama"]
[print(i) for i in my_list]
# Output is: Because i is value and value will printed one per one
# Ahmad
# Andika
# Pratama

# Enumerate
print("\n", "="*5, "Enumerate", "="*5)
my_list = ["Ahmad", "Andika", "Pratama"]

for index, value in enumerate(my_list):
    print(f"{index + 1}. {value}")
    # Output is: Because i is index, and value is value from my_list, so we printed and value and index will up one per one
    # 1. Ahmad
    # 2. Andika
    # 3. Pratama