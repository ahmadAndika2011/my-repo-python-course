# format string
# lets to create variable
# 1. string
name = "ucup sarucup"
format_str = f"Hello {name}"
# output is Hello ucup sarucup, because value in variable name is "ucup sarucup"
print(format_str)

# 2. number
num = 11
format_str = f"Angka adalah {num}"
# output is Angka adalah 11, because value in variable num is eleven 11
print(format_str)

# 3. boolean
isSuccess = True
format_str = f"This is success = {isSuccess}"
# output is This is success = True, because value in variable isSuccess is true
print(format_str)

# 4. bilangan ribuan
num = 2500
format_str = f"ribuan = {num:,}"
# output is ribuan = 2,500, because we addition syntax :, in last before we declarated variable num
print(format_str)

# 5. bilangan desimal
num = 2500.87654321
format_str = f"desimal = {num:.3f}"
# output is desimal = 2500.877, because we slice and get three numbers after point
print(format_str)

# 6. leading zero
numbers = 11.030
format_str = f"{numbers:08.3f}"
# output is 0011.030, because we have two empty place, and if we have empty place we can fill the place with zero
print(format_str)

# 7. shows the minus sign and plus sign
# minus
num = -5
print(f"num is {num}")
# output is -5, and thats normal
# plus
num = 5
print(f"num is {num:+}")
# output is +5, because we addition syntax "+" after declarated variable num

# 8. octal, binary, and hexadesimal
num = 255
# output is 0o377, because we converted the desimal number to Octal
print(f"Octal = {oct(num)}")
# output is 0b11111111, because we converted the desimal number to Binary
print(f"Binary = {bin(num)}")
# output is 0xff, because we converted the desimal number to Hexadesimal
print(f"Hexadesimal = {hex(num)}")

# 9. format persen
percentage = 1/3
print(f"{percentage:.0%}")
