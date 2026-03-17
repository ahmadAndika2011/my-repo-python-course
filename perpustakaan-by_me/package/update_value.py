def update():
    full_data = []
    update_input = int(input("Update No Berapa: "))
    add = input("Masukkan Nama Penulis: ")
    book = input("Masukkan Judul Buku: ")
    years = input("Masukkan Tahun Penerbitan: ")

    with open("index.txt", "r") as read_file:
        list_index = list(map(lambda v : int(v.strip()), read_file.readlines()))
        for i in list_index:
            try:
                with open(f"data/data{i}.txt", "r") as data:
                    list_data = list(map(lambda v : v.strip(), data.readlines()))
                    full_data.append(list_data)
            except Exception:
                Exception

        for x in list_index:
            try:
                with open(f"data/data{x}.txt", "r") as file:
                    list_value = list(map(lambda v: v.strip(), file.readlines()))

                if list_value == full_data[update_input - 1]:
                    # ✅ Tulis data baru ke file
                    with open(f"data/data{x}.txt", "w") as file:
                        if add == "":
                            file.write(f"{list_value[0]}\n")
                        else:
                            file.write(f"{add}\n")

                        if book == "":
                            file.write(f"{list_value[1]}\n")
                        else:
                            file.write(f"{book}\n")

                        if years == "":
                            file.write(f"{list_value[2]}\n")
                        else:
                            file.write(f"{years}\n")

                    break  # ✅ stop setelah ketemu
            except FileNotFoundError:
                pass