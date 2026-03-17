"""DateTime"""
# import datetime
# data_time = datetime.datetime.now()
# print(f"date time NOW : {data_time}")
# print(f"Years NOW : {data_time.year}")
# print(f"Day NOW : {data_time.strftime("%A")}")

"""Collections"""
# from collections import Counter
# my_list = ["Ahmad", "Pratama", "Andika", "Pratama", "Andika", "Pratama", "Ahmad", "Andika"]
# print(Counter(my_list))
# print(Counter(my_list)["Andika"])

"""Io"""
import io
file = io.open("data/notes.txt", "r")
print(file.read())


