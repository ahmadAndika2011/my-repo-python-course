# Read File External

r_file = open("data.txt", mode="r")
print(r_file.read())
# Output is "Hello Semuanya nama saya ahmad andika pratama", because we read all value at data.txt is this

# check r_file for Read or for Write
# Output is True, because r_file is for Read
print(f"Read = {r_file.readable()}")
# Output is False, because r_file is not for Write
print(f"Write = {r_file.writable()}")

# check r_file is close or no
print(r_file.closed) # Output is False, because we not close this variable
# Close r_file
r_file.close()
print(r_file.closed) # Output is Truealse, because we already close this variable


# one of teknik to read file with easy
with open("list.txt") as list_file:
    # Read All Value
    # print(list_file.read(), "\n")

    # Read value per rows
    # print(list_file.readline()) # Output is "ahmad"
    # print(list_file.readline()) # Output is "andika"
    # print(list_file.readline()) # Output is "Pratama"

    # Read and Convert to list
    my_list = list(map(lambda value: value.strip(), list_file.readlines()))
    # output is ['ahmad', 'andika', 'pratama'], because we convert to list and we delete "\n" in every value in my_list
    print(my_list)

# Check list_file is closed or no
print(list_file.closed) # Output is True, because if we use "with", so it is automatically to close list_file