# Program Data Siswa

# database = {'1': {'name': 'abc',
#                   'nisn': 'Salah',
#                   'lulus': 'Anda telah dinyatakan Lulus dari Sekolah ini'},
#             '2': {'name': 'andika',
#                   'nisn': 1092,
#                   'lulus': 'Anda telah dinyatakan Lulus dari Sekolah ini'}
#             }
database = {}
i = 0

while True:
    print("1 = LIHAT\n2 = INPUT")
    input_user = input("> ")

    if input_user == "1":
        for key in database:
            print(f"{key} : {database[key]}")
        input_selanjutnya = input("Lanjut atau Keluar (L/K): ")
        if input_selanjutnya == "L" or input_selanjutnya == "l":
            continue
        elif input_selanjutnya == "K" or input_selanjutnya == "k":
            break
    elif input_user == "2":
        # 💯
        # buat input nama
        input_name = input("Masukkan Nama murid: ")

        # 💯
        # buat input nisn, catatan(harus 4 angka)
        input_nisn = input("Masukkan NISN murid: ")
        if len(input_nisn) == 4 and input_nisn.isdigit():
            input_nisn = int(input_nisn)
        else:
            input_nisn = "Salah"

        # 💯
        # buat input Lulus, catatan(harus di ubah ke bentuk kata-kata)
        input_lulus = input("Masukkan Keterangan Lulus atau Tidak (L/T): ")
        if input_lulus == "L" or input_lulus == "l":
            input_lulus = "Anda telah dinyatakan Lulus dari Sekolah ini"
        elif input_lulus == "T" or input_lulus == "t":
            input_lulus = "Anda telah dinyatakan Tidak Lulus dari Sekolah ini"
        else:
            input_lulus = "Input yang Admin lakukan salah"

        database.update(
            {str(i+1): {"name": input_name, "nisn": input_nisn, "lulus": input_lulus}})

        print("\nAda yang mau di ubah, jika tidak masukkan tidak")
        pernyataan = input("ubah yang no berapa: ")
        keys = database.keys()
        if pernyataan == "tidak":
            input_selanjutnya = input("Lanjut atau Keluar (L/K): ")
            if input_selanjutnya == "L" or input_selanjutnya == "l":
                i += 1
                continue
            elif input_selanjutnya == "K" or input_selanjutnya == "k":
                break
        elif pernyataan in keys:
            pernyataan_2 = input("ubah yang mana: ")
            if pernyataan_2 == "nisn":
                pernyataan_3 = input("> ")
                if len(pernyataan_3) == 4 and pernyataan_3.isdigit():
                    database[pernyataan]["nisn"] = int(pernyataan_3)
                else:
                    database[pernyataan]["nisn"] = "input yang Admin lakukan Salah"
            elif pernyataan_2 == "lulus":
                pernyataan_3 = input("(L/T) > ")
                if pernyataan_3 == "L" or pernyataan_3 == "l":
                    database[pernyataan]["lulus"] = "Anda telah dinyatakan Lulus dari Sekolah ini"
                elif pernyataan_3 == "T" or pernyataan_3 == "t":
                    database[pernyataan]["lulus"] = "Anda telah dinyatakan Tidak Lulus dari Sekolah ini"
                else:
                    database[pernyataan]["lulus"] = "Input yang Admin lakukan salah"
            else:
                print(
                    "\nAda Kesalahan, dan untuk mengantisipasi maka program dimulai dari ulang!!!")
                continue

            input_selanjutnya = input("Lanjut atau Keluar (L/K): ")
            if input_selanjutnya == "L" or input_selanjutnya == "l":
                i += 1
                continue
            elif input_selanjutnya == "K" or input_selanjutnya == "k":
                break
        else:
            print("\nInput Salah")

    
"""
    notes : 'Masih banyak sekali fitur yang harus di perbaiki'
"""