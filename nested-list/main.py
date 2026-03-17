# Nested List

# regular List
reg_list = ["Ahmad", 15, True]
print(reg_list)  # output is ['Ahmad', 15, True], and this is Normal Output

# nested List
nstd_list = [["John", 18, True], ["Jack", 15, False], ["Michael", 20, True]]
print(nstd_list)
# print menggunakan Looping
for data in nstd_list:
    print(f"Name : {data[0]}")
    # Name: John
    # Name: Jack
    # Name: Michael
