from copy import deepcopy
# Deep Copy in nested List

my_list = [[1, "Ahmad", 15], [2, "Andika", 13], [3, "Pratama", 17]]
deep_copy_list = deepcopy(my_list)

print(f"address code my_list : {hex(id(my_list))}")
print(f"address code deep_copy_list : {hex(id(deep_copy_list))}\n")

# if value in my_list we changed, thats no problem with deep_copy_list
# example
my_list[0][1] = "Jordan"
# Output is Jordan, and deep_copy_list unaffected to change array value too
print(my_list[0][1])
# Output is Ahmad, because this unaffected to change value
print(deep_copy_list[0][1])

print(deep_copy_list.sort())
