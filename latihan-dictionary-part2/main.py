# Program Input data Mahasiswa

# import
import datetime
import os
import string
import random

template_mahasiswa = {
    "name": "....",
    "nim": "...",
    "sks": "...",
    "lahir": datetime.date(2011, 3, 11)
}
full_data_mahasiswa = {}

while True:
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

    # Update dictionary full_data_mahasiswa
    KEY = "".join(random.choice(string.ascii_uppercase) for i in range(6))
    full_data_mahasiswa.update({KEY: data_mahasiswa})

    print(f"\n========={"Data Input is Success":^25}=========")
    for key, value in full_data_mahasiswa.items():
        print(f"{key} : {value}")

    # sudah atau belum
    is_done = input("\nSudah atau Belum :> ")
    if is_done == "SUDAH".lower():
        break
    else:
        continue
