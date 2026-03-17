# MULTY KEYS and NESTING DICTIONARY
mhs1 = {
    "id": 1,
    "name": "Ahmad",
    "beasiswa": True
}
mhs2 = {
    "id": 2,
    "name": "Andika",
    "beasiswa": True
}
mhs3 = {
    "id": 3,
    "name": "Pratama",
    "beasiswa": False
}

data_mahasiswa = {
    "MAH1": mhs1,
    "MAH2": mhs2,
    "MAH3": mhs3
}
for key in data_mahasiswa:
    ID = data_mahasiswa[key]["id"]
    NAME = data_mahasiswa[key]["name"]
    if data_mahasiswa[key]["beasiswa"] == True:
        data_mahasiswa[key]["beasiswa"] = "Anda Mendapatkan Beasiswa"
        BEASISWA = data_mahasiswa[key]["beasiswa"]
    else:
        data_mahasiswa[key]["beasiswa"] = "Anda Tidak Mendapatkan Beasiswa"
        BEASISWA = data_mahasiswa[key]["beasiswa"]

    print(f"{key} (ID : {ID} - NAME : {NAME} - BEASISWA : {BEASISWA})")
