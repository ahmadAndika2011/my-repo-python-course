# lets to learn type convertion

# Truthy
print(bool(1))  # thats True, because thats one not zero
print(bool("Hello"))  # "Hello" is True, because String "Hello" is not empty
print(bool(not None))  # not None is True, because thats not equals None

# Falsy
print(bool(0))  # zero is False, because zero is including falsy
print(bool(""))  # "" is false, because this is empty String
print(bool(None))  # None is false, because this is None or there isn't any

# lets to convert string number to Number
x = "10"
y = int(x) + 15
print(y) # output is twenty five, if we not declarated int method thats can make Error

# lets to convert Number to str
x = 10
print(type(x)) # output is int, because data type of x is Number
print(type(str(x))) # output is str, because we convert variable x to str or String

# lets to convert Number to float
x = 15
print(float(x)) # output is 15.0, because we change data types before int to float
print(type(float(x))) # output is float, because we change data types before int to after float
