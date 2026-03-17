# LIST

# create LIST
# we can add anything data types, like a String, Number, and Boolean
my_list = ["Ahmad", 15, True]
print(my_list)

# Create List only to Number
# range(start, stop, step), and step is opsional
list_num = list(range(1, 11, 2))
# output is [1, 3, 5, 7, 9], because start at one 1 and stop at eleven, and every up we use two step
print(list_num)

# Create List with For Loop
# range(start, stop, step), and step is opsional
my_list = [li for li in range(1, 11, 2)]
# output is [1, 3, 5, 7, 9], because start at one 1 and stop at eleven, and every up we use two step
print(my_list)

# Create List with For loop and if statement
# We can get even number, because we declarated if statement with statement if i modulo two equals zero
my_list = [i for i in range(1, 11) if i % 2 == 0]
# output is [2,4,6,8,10], because we only take a even number
print(my_list)
