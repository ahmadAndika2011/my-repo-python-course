# Try and Except
# try:
#     input_age = int(input("How old are you? "))
#     print(f"You {input_age} Years old")
# except:
#     print("Masukkan dalam bentuk angka")

# Membuat Exception sendiri
# input_age = input("How old are you? ")
# if input_age.isdigit():
#     print(f"You {input_age} years old")
# else:
#     raise "Masukkan dalam format Angka"

# Mengambil Error message
try:
    input_age = int(input("How old are you? "))
    print(f"You {input_age} years old")
except Exception as error_message:
    print(error_message)
