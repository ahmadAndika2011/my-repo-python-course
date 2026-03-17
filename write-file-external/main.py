# Write

# Write and Create File
with open("data.txt", mode="w") as write_data:
    print("Data Sudah di Write")

# append or adding value to data.txt
with open("data.txt", mode="w") as append_data:
    append_data.write("Value 1" + "\n")
with open("data.txt", mode="w") as append_data:
    append_data.write("Value 2" + "\n")
with open("data.txt", mode="w") as append_data:
    append_data.write("Value 3" + "\n")
# if we use mode="w", so every we add new value, previous value is automatically deleting

# append or adding value to data.txt
with open("data.txt", mode="a") as append_data:
    append_data.write("Value 1" + "\n")
with open("data.txt", mode="a") as append_data:
    append_data.write("Value 2" + "\n")
with open("data.txt", mode="a") as append_data:
    append_data.write("Value 3" + "\n")
# if we use mode="a", so every we add new value, previous value is not deleting

# Read and Write
with open("data_r+.txt", mode="r+", encoding="utf-8") as file:
    print(file.read())
    file.write("With r+ 1" + "\n")  # We can Print
with open("data_r+.txt", mode="r+", encoding="utf-8") as file:
    print(file.read())
    file.write("With r+ 2" + "\n")  # We can Print
with open("data_r+.txt", mode="r+", encoding="utf-8") as file:
    print(file.read())
    file.write("With r+ 3" + "\n")  # We can Print
