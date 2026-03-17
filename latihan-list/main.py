# database buku

list_book = []
while True:
    print("------------\nLIHAT = (1)\nTAMBAH = (2)\n------------")
    input_user = input("pilih (1) atau (2): ")

    if "1" in input_user:
        print()
        for i, v in enumerate(list_book):
            print(f"{i+1}. Judul: {v[0]} - Pencipta: {v[1]}")
        print()
        return_program = input("Lanjut atau Tidak (y/n): ")
        if "y" in return_program:
            print()
            continue
        elif "n" in return_program:
            print("Good Bye\n")
            break
    elif "2" in input_user:
        print()
        print("Masukkan Data Buku".title())
        book_input = input("Masukkan Judul Buku: ")
        work_input = input("Masukkan Penulis Buku: ")

        if len(book_input) > 0 or len(work_input) > 0:
            list_book.append([book_input, work_input])
            print("\nSuccess \n")
        else:
            print("\nAnda Belum MengInput apa-apa\n")

        return_program = input("Lanjut atau Tidak (y/n): ")
        if "y" in return_program:
            print()
            continue
        elif "n" in return_program:
            print("Good Bye\n")
            break
