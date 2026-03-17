# operasi komparasi : > < >= <= == !=

# Lebih besar dari >
print("LEBIH BESAR DARI (>)")
a = 5
b = 3
hasil = a > b
print(f"{a} > {b} = {hasil}")
# output is true, because five greater than three
hasil = b > a
print(f"{b} > {a} = {hasil}")
# output is false, because should three less than five
hasil = b > 3
print(f"{b} > {a} = {hasil}\n")
# output is false, because we use greater than not greater than and equals

# lebih kecil dari <
print("LEBIH KECIL DARI (<)")
a = 5
b = 3
hasil = a < b
print(f"{a} < {b} = {hasil}")
# output is false, because five not less than three
hasil = b < a
print(f"{b} < {a} = {hasil}")
# output is true, because three less than five
hasil = a < 5
print(f"{a} < 5 = {hasil}\n")
# output is false, because we use less than not less than and equals

# lebih besar and sama dengan dari >=
print("LEBIH BESAR AND SAMA DENGAN DARI (>=)")
a = 5
b = 3
hasil = a >= b
print(f"{a} >= {b} = {hasil}")
# output is true, because five greater than three
hasil = b >= a
print(f"{b} >= {a} = {hasil}")
# output is false, because three is not greater than five
hasil = a >= 5
print(f"{a} >= 5 = {hasil}\n")
# output is true, because five is equals five too

# lebih kecil and sama dengan dari >=
print("LEBIH KECIL AND SAMA DENGAN DARI (<=)")
a = 5
b = 3
hasil = a <= b
print(f"{a} <= {b} = {hasil}")
# output is false, because 5 is not less tahn five
hasil = b <= a
print(f"{b} <= {a} = {hasil}")
# output is true, because three less than five
hasil = a <= 5
print(f"{a} <= 5 = {hasil}\n")
# output is true, because five is equals five too

# sama dengan ==
print("SAMA DENGAN DARI (==)")
a = 2
b = 3
hasil = a == 2
print(f"{a} == 2 = {hasil}")
# output is true, because two is equals two
hasil = b == 2
print(f"{b} == 2 = {hasil}\n")
# output is false, because three is not equals two

# tidak sama dengan !=
print("TIDAK SAMA DENGAN DARI (!=)")
a = 2
b = 3
hasil = a != 2
print(f"{a} != 2 = {hasil}")
# output is false, because two is equals two
hasil = b != 2
print(f"{b} != 2 = {hasil}\n")
# output is three, because three is not equals two

# object identity "is"
print("OBJECT IDENTITY (IS)")
a = 10
b = 10
hasil = a is b
print(F"{a} is {b} = {hasil}")
# output is true, because ten equals ten
a = 3
b = 5
hasil = a is b
print(f"{a} is {b} = {hasil}")
# output is true, because three is not equals five
