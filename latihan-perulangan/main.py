# Lets Create this
#      *
#     ***
#    *****
#   *******

# i = 0
# while i < 5:
#     print(" " * (5 - i), "*" * ((2*i) - 1))
#     i += 1

i = 0
batas = int(input("Masukkan tinggi segitiga : ")) * 2
spasi = int(batas/2)
while i < batas:
    i += 1
    if i % 2 == 1:
        spasi -= 1
        print(" " * spasi, "*"*i)
        continue

# for num in range(1, 6):
#     print("Hello")
#     print(num)
