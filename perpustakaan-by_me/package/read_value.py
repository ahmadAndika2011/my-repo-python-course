def read():
    full_data = []

    with open("index.txt", "r") as file:
        index = list(map(lambda value: value.strip(), file.readlines()))

    for i in index:
        try:
            with open(f"data/data{i}.txt", "r") as read_file:
                full_data.append(list(map(lambda v : v.strip(), read_file.readlines())))
                
        except Exception:
            Exception

    # return list(filter(lambda value : type(value) == list, full_data))
    return full_data
