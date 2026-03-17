import re

# input User
input_user = input("> ")

number = re.split(r'[+\-*/]', input_user)
operation = re.findall(r'[+\-*/]', input_user)
number = [int(i) for i in number]

# count multiply and division
x = 0
while x < len(operation):
    if operation[x] == "*":
        number[x] = number[x] * number[x+1]
        del number[x+1]
        del operation[x]
        print(f"dari kali{number}")
    elif operation[x] == "/":
        number[x] = number[x] / number[x+1]
        del number[x+1]
        del operation[x]
        print(f"dari bagi {number}")
    else:
        x += 1

# count summation and substraction
x = 0
while x < len(operation):
    if operation[x] == "+":
        number[x] = number[x] + number[x+1]
        del number[x+1]
        del operation[x]
        print(f"dari tambah {number}")
    elif operation[x] == "-":
        number[x] = number[x] - number[x+1]
        del number[x+1]
        del operation[x]
        print(f"dari kurang {number}")
    else:
        x += 1

result = number[x]
print(f"Hasilnya adalah {result}")
