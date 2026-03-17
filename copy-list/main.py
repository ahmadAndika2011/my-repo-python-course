# COPY LIST

my_list = ["Ahmad", "Andika", "Pratama"]

# cara copy yang salah
new_list1 = my_list
# If both list we print, so address code from both list is same
print(hex(id(my_list)))  # address code from my_list : 0x200731fb7c0
print(hex(id(new_list1)))  # address code from new_list1 : 0x200731fb7c0

print("jika index 0 di rubah")
new_list1[0] = "John"
print(f"nilai di new list \"{new_list1[0]}\"")
print(f"nilai di my list juga akan menjadi \"{my_list[0]}\"")
print("="*10, "\n")

# True copy method
new_list2 = my_list.copy()
# if we use copy() method, then this copy method is True, and address code from both list is not same
print(hex(id(my_list)))  # address code from my_list : 0x20ec412efc0
print(hex(id(new_list2)))  # address code from new_list2 : 0x20ec412efc0
print("jika index 1 di rubah")
new_list2[1] = "Jackson"
print(f"nilai di new list \"{new_list2[1]}\"")
print(f"nilai di my list Tidak akan Berubah, tetap menjadi \"{my_list[1]}\"")
print("="*10, "\n")
