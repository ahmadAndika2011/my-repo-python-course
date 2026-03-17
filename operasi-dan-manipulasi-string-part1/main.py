# menyambungkan string
name_1 = "Ahmad"
name_2 = "Andika"
print(name_1 + " " + name_2)

# hitung panjang string
name = "Ahmad Andika Pratama"
length_of_name = len(name)
print(f"panjang dari \"{name}\" = {length_of_name}")

# operators for string
name = "Ahmad Andika Pratama"
# 1. check the string there is in string or no
print("d" in name)  # output is True, because character "d" there is variable name
# output is False, because character "c" there is not variable name
print("c" in name)
# output is True, because character "c" there is not variable name
print("c" not in name)

# 2. mengulang string
print("wk" * 10)

# 3. indexing
print(f"index-0: {name[0]}")
print(f"index-2: {name[2]}")
print(f"index-(-1): {name[-1]}")
print(f"index-(-2): {name[-2]}")
print(f"index-(0,4): {name[0:4+1]}")
print(f"index-(0,2,4,6,8,--20): {name[0:20:2]}")

# get word paling kecil
print(min(name)) # word or character the smallest in variable name is " " atau space
# get word paling besar
print(max(name)) # word or character the bigger in variable name is t

ascii_code = "t"
print(ord(ascii_code))  # 116
data = 116
print(chr(data))  # t

# Operator dalam bentuk method
name = "Ahmad Andika Pratama"
print(f"jumlah huruf a atau A di \"{name}\" = {name.count("A") + name.count("a")}") # output is seven 7, because in variable name have seven character "A"