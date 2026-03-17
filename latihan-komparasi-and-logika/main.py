# +++++3------10+++++
input_user = float(input(
    "Masukkan angka kurang dari sama dengan 3 atau lebih dari sama dengan 10: "))

# kurang dari sama dengan 3
three = 3.0
kurang_dari_tiga = input_user < three or input_user is three or input_user == three
# lebih dari sama dengan 10
ten = 10.0
lebih_dari_sepuluh = input_user > ten or input_user is ten or input_user == ten

# hasil akhir
hasil = lebih_dari_sepuluh or kurang_dari_tiga
print(f'hasilnya adalah : {hasil}\n')

# +++++3------10+++++
input_user = float(input(
    "Masukkan angka lebih dari sama dengan 3 atau kurang dari sama dengan 10: "))

# lebih dari 3
three = 3.0
lebih_dari_tiga = input_user is three or input_user == three or input_user >= three
# kurang dari 10
ten = 10.0
kurang_dari_sepuluh = input_user is ten or input_user == ten or input_user <= ten

# hasil akhir
hasil = lebih_dari_tiga and kurang_dari_sepuluh
print(f"hasilnya adalah : {hasil}")
