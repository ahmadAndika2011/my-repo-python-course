# Assignment opperators is a operators for give assignment, example

a = 5  # it is a Assignment opperators, it save value five

# plus and equals (+=), function this assignment operator is a value one plus and equals value two
# example :
a += 2  # just the same (a = a + 2) and the result is seven 7
print(a)

# less than and equals (-=), function this assignment operator is a value one less than and equals value two
# example :
a -= 2  # it's just same with (a = a - 2) and the result is five 5
print(a)

# multiply and equals (*=), function this assignment operator is a value one multiply than and equals value two
# example :
a *= 2  # it's just same with (a = a * 2) and the result is ten 10
print(a)

# division and equals (/=), function this assignment operator is a value one division and equals value two
# example :
a /= 2  # it's just same with (a = a / 2) and the result is five 5
print(a)

# modules or remainder for (%=), function this assignment operator is a remainder is value one is ....
# example :
a = 15
# its just same with (a = a % 4) and the result is 3, because remainder for 15 is 3
a %= 4
print(a)

# round of division (//=), function this assignment operator is a rounded the division, example 3.5 is rounded to 3
# example :
a = 15
# it's just same with (a = a / 2) and the result is five 3, because the real result is three point seventy five 3.75 and rounded and the result is changed to three 3
a //= 4
print(a)

# rank and equals (**=), function this assignment operator is a rank the value
# example :
a = 2
# it's just same with (a = a ** 3) and the result is eight, because two is multiply with same value three times
a **= 3
print(a)

# AND (&), function this assignment operator is a Boll_one and to Bol_two and the result can True or False, depends on Bool_one and Bool_two
b = True
b &= False
# output is false, because there is one value False
print(f"true & False = {b}")
b = True
b &= True
# output is True, because there is two value True, and there is not one or more value False
print(f"true & True = {b}")

# OR (|), function this assignment operator is a Boll_one and to Bol_two and the result can True or False, depends on Bool_one and Bool_two
b = True
b |= False
# output is True, because there is have one value True
print(f"true | False = {b}")
b = True
b |= True
# output is True, because there is have two value True
print(f"true | True = {b}")

# XOR (^), function this assignment operator is a Boll_one and to Bol_two and the result can True or False, depends on Bool_one and Bool_two
b = True
b ^= False
# output is True, because there is have two value not same
print(f"true ^ False = {b}")
b = True
b ^= True
# output is True, because there is have two value same
print(f"true ^ True = {b}")

# Shift Right and equals (>>=), function this assignment operator is a binary value si shift to right as much ...
# example :
c = 0b00001000
c >>= 2 # its just same with (c = c >> 2) and the result is 2 and with binary format is 00000010, because its shift to right as much two 2
print(f"00001000 is shift to right as much 2, and the result is : {c} - {format(c, "08b")}")

# Shift Left and equals (<<=), function this assignment operator is a binary value si shift to Left as much ...
# example :
c = 0b00001000
c <<= 2 # its just same with (c = c << 2) and the result is 2 and with binary format is 00100000, because its shift to left as much two 2
print(f"00001000 is shift to left as much 2, and the result is : {c} - {format(c, "08b")}")
