# Operasi List
my_list = ["John", "Ahmad", "ABC", "Ahmad", "Josh", "ABC", "Michael"]

# Count Data
count_data_john = my_list.count("John")
print(count_data_john)  # output is one, because we have one value is John
count_data_Ahmad = my_list.count("Ahmad")
print(count_data_Ahmad)  # Output is two, because we have two value is Ahmad
print("="*5, "COUNT DATA", "="*5, "\n")

# Get Index from List
index_ABC = my_list.index("ABC")
# Output is two, because ABC at index two in variable my_list
print(f"index value \"ABC\" at index {index_ABC}")
index_Josh = my_list.index("Josh")
# Output is four, because josh at index four in variable my_list
print(f"index value \"Josh\" at index {index_Josh}")
print("="*5, "GET INDEX FROM DATA", "="*5, "\n")

# Sorting Data based on letter
my_list.sort()
# output is ['ABC', 'ABC', 'Ahmad', 'Ahmad', 'John', 'Josh', 'Michael'], because we Sorting perData from letter
print(my_list)
print("="*5, "SORTING DATA", "="*5, "\n")

# reverse Data
my_list.reverse()
print(my_list)
print("="*5, "REVERSE DATA", "="*5, "\n")
