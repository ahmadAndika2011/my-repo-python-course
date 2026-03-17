# Latihan Function
# Hitung LUAS dan KELILING Persegi panjang

# Check and Change to int
def check_all(value):
    value = value.lower()
    if "cm" in value:
        value = value.split("cm")
        value = int("".join(value))
        return value
    elif "m" in value:
        value = value.split("m")
        value = int("".join(value)) * 100
        return value


def count_rectangle(input_panjang, input_lebar):
    # 💯
    if input_panjang.strip() == "" and input_lebar.strip() == "":
        return "Input Tidak Boleh Kosong"
    elif check_all(input_panjang) == None or check_all(input_lebar) == None:
        return "Masukkan dalam format (cm atau m)"
    elif input_panjang and input_lebar:
        funct_check_panjang = check_all(input_panjang)
        funct_check_lebar = check_all(input_lebar)

        # Rumus Luas : L = p x l
        L = funct_check_panjang * funct_check_lebar
        # Rumus Keliling : K = 2 (p + l)
        K = 2 * (funct_check_panjang + funct_check_lebar)

        return f"Luas Adalah : {L}\nKeliling Adalah : {K}"


# Call the Function
result_count_rectangle = count_rectangle(
    input_panjang=input("Panjang > "), 
    input_lebar=input("Lebar > ")
)
print(result_count_rectangle)
