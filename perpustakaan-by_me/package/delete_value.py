import os

def delete():
    full_data = []
    delete_input = int(input("Delete No Berapa: "))

    with open("index.txt", "r") as read_file:
        list_index = list(map(lambda v : int(v.strip()), read_file.readlines()))
        for i in list_index:
            try:
                with open(f"data/data{i}.txt", "r") as data:
                    list_data = list(map(lambda v : v.strip(), data.readlines()))
                    full_data.append(list_data)
            except Exception:
                Exception

    del_data = full_data[delete_input-1]
    
    for x in list_index:
        try:
            with open(f"data/data{x}.txt", "r") as file:
                list_value = list(map(lambda v : v.strip(), file.readlines()))
                
                if del_data == list_value:
                    del_file = f"data/data{x}.txt"
                    with open("index.txt", "r") as index_file:
                        list_index = list(map(lambda v : int(v.strip()), index_file.readlines()))
                        if list_index[delete_input - 1] == x:
                            del list_index[delete_input - 1]
                        with open("index.txt", "w") as writes:
                            for y in list_index:
                                writes.write(f"{y}\n")
        except Exception:
            Exception
    os.remove(del_file)
