# +++0---5+++8---11+++

input_user = int(input("Masukkan angka: "))

# check Less than zero 0
zero = 0
isLess_than_zero = input_user < zero or input_user is zero
# print(isLess_than_zero)

# check Greater than five
five = 5
isGreater_than_five = input_user > five or input_user is five
# print(isGreater_than_five)

# check Less than eight 8
eight = 8
isLess_than_eight = input_user < eight or input_user is eight
# print(isLess_than_eight)

# check Greater than eleven
eleven = 11
isGreater_than_eleven = input_user > eleven or input_user is eleven
# print(isGreater_than_eleven)

# hasil akhir
hasil = (isLess_than_zero or isGreater_than_five) and (isLess_than_eight or isGreater_than_eleven)
print(f"hasilnya adalah : {hasil}")