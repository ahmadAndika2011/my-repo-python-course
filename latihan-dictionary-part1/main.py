# Program Input data Mahasiswa

# import
import datetime
import os

template_mahasiswa = {
    "name": "....",
    "nim": "...",
    "sks": "...",
    "lahir": datetime.date(2011, 3, 11)
}

data_mahasiswa = {}
os.system("cls")

data_mahasiswa = dict.fromkeys(template_mahasiswa)

# input (name, nim, sks, lahir)
data_mahasiswa["name"] = input("Enter name :> ")
data_mahasiswa["nim"] = input("Enter NIM :> ")
data_mahasiswa["sks"] = input("Enter SKS :> ")
lahir = input("Enter lahir (y, m, d) :> ").split(",")
data_mahasiswa["lahir"] = datetime.date(
    int(lahir[0]), int(lahir[1]), int(lahir[2])).strftime("%x")

print(f"\n========={"Data Input is Success":^25}=========")
for key, value in data_mahasiswa.items():
    print(f"{key} : {value}")
