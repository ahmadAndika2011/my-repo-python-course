def add():
    """Function ini unntuk membuat fungsi untuk menambahkan value ke sebuah file"""
    add = input("Masukkan Nama Penulis: ")
    book = input("Masukkan Judul Buku: ")
    years = input("Masukkan Tahun Penerbitan: ")

    with open("index.txt", "r+") as file:
        if file.read() == "":
            file.write("1")

    while True:
        with open("index.txt", "r+") as append_file:
            read = list(map(lambda value: int(
                value.strip()), append_file.readlines()))
            append_file.write(f"{read[-1]+1}\n")
            with open(f"data/data{read[-1]}.txt", "w", encoding="utf-8") as write_file:
                write_file.write(f"{add}\n")
                write_file.write(f"{book}\n")
                write_file.write(f"{years}\n")
            break