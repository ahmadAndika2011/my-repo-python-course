# operasi logikan : not, or, and, xor

# not
print("NOT")
a = True
b = not a
print(f"b is {b}\n")
# output is False, because we take the opposite to True

# or
print("OR")
a = False
b = False
c = a or b
print(f"{a} or {b} = {c}")
# output is False, because we not have one or more value True
a = False
b = True
c = a or b
print(f"{a} or {b} = {c}")
# output is False, because we have one or more value True
a = True
b = False
c = a or b
print(f"{a} or {b} = {c}")
# output is False, because we have one or more value True
a = True
b = True
c = a or b
print(f"{a} or {b} = {c} \n")
# output is False, because we have one or more value True

# and
print("AND")
a = False
b = False
c = a and b
print(f"{a} and {b} = {c}")
# output is False, because we have one or more value False
a = False
b = True
c = a and b
print(f"{a} and {b} = {c}")
# output is False, because we have one or more value False
a = True
b = False
c = a and b
print(f"{a} or {b} = {c}")
# output is False, because we have one or more value False
a = True
b = True
c = a and b
print(f"{a} and {b} = {c} \n")
# output is False, because we not have one or more value False

# xor
print("XOR")
a = False
b = False
c = a ^ b
print(f"{a} xor {b} = {c}")
# output is False, because we have two same boolean value
a = False
b = True
c = a ^ b
print(f"{a} xor {b} = {c}")
# output is True, because we have two not same boolean value
a = True
b = False
c = a ^ b
print(f"{a} xor {b} = {c}")
# output is true, because we have two not same boolean value
a = True
b = True
c = a ^ b
print(f"{a} xor {b} = {c} \n")
# output is False, because we have two same boolean value
