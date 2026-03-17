# Operator bitwise : & | ^
a = 8
b = 3
print(f"a = {format(a, "08b")}")
print(f"b = {format(b, "08b")}")

# AND &
hasil = a & b
# print(f"a & b hasilnya adalah : {format(hasil, "08b")} - {hasil}")
# output is zero 0, because binary value in eight and three is not have same value

# OR |
hasil = a | b
# print(f"a | b hasilnya adalah : {format(hasil, "08b")} - {hasil}")
# output is eleven 11, because we have three True Value and if thats value we sum, the result is eleven

# XOR ^
hasil = a ^ b
# print(f"a ^ b hasilnya adalah : {format(hasil, "08b")} - {hasil}")
# output is eleven 11, because we have three True Value and if thats value we sum, the result is eleven

# NOT ~
hasil = ~a
# print(f"~{a} hasilnya adalah : {format(hasil, "08b")} - {hasil}")
# output is mines nine -9, because value a is 8, and then value a + 1 and return in minus, so the value is a equals minus nine -9

# Shifting
# shift right >>
hasil = a >> 2
print(f"{format(a, "08b")} shift to right is {format(hasil, "08b")}")
# shift left <<
hasil = a << 2
print(f"{format(a, "08b")} shift to left is {format(hasil, "08b")}")
