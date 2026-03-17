# agar halaman cmd bersih
import os
os.system("cls")

# function with Argument

# example


def peserta(list_peserta):
    data_peserta = list_peserta.copy()
    for index, value in enumerate(data_peserta):
        print(f"{index+1}. {value}")


peserta(["johan", "tretan", "Mannatpu"])
