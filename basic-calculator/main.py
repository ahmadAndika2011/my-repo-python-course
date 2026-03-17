# kalkulator

input_1 = float(input("Enter first Number... "))
operator = input("Enter operator... ")
input_2 = float(input("Enter second Number... "))

# statement
if operator == "+":
    hasil = input_1 + input_2
    print(f"Hasilnya adalah {hasil:.0f}")
elif operator == "-":
    hasil = input_1 - input_2
    print(f"Hasilnya adalah {hasil:.0f}")
elif operator == "x" or operator == "*":
    hasil = input_1 * input_2
    print(f"Hasilnya adalah {hasil:.0f}")
elif operator == ":" or operator == "/":
    hasil = input_1 / input_2
    print(f"Hasilnya adalah {hasil:.0f}")

print("\nProgram Selesai 😁😁😁\n")