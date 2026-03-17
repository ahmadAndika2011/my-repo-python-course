# Args in function
# if we use args in function, we can easier to create lots of parameter
# example
def list_username(*datas):
    for index, data in enumerate(datas):
        print(f"{index+1}. {data}")
    return datas


# Output is ('Ahmad', 'Andika', 'Pratama'), and the output is tuples
list_user = list_username("Ahmad", "Andika", "Pratama")
# list_user[0] = "john" # and in tuples, we can't changed value in this
print(list_user)
