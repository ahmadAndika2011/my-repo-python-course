# ---0+++5---8+++11---

input_user = int(input("Masukkan angka: "))

# check greater than zero 0
zero = 0
isGreater_than_zero = input_user > zero or input_user is zero
# print(isGreater_than_zero)

# check less than five
five = 5
isLess_than_five = input_user < five or input_user is five
# print(isLess_than_five)

# check greater than eight 8
eight = 8
isGreater_than_eight = input_user > eight or input_user is eight
# print(isGreater_than_eight)

# check less than eleven
eleven = 11
isLess_than_eleven = input_user < eleven or input_user is eleven
# print(isLess_than_eleven)

# hasil akhir
hasil = (isGreater_than_zero and isLess_than_five) or (isGreater_than_eight and isLess_than_eleven)
print(f"hasilnya adalah : {hasil}")