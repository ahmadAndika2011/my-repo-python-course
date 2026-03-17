# lets talk about global var and local var

# Global Variable
name = "andika"  # Global Variable, and we can use function in everywhere


def say_hello():
    print(f"hello {name}")


say_hello()  # Output is "hello andika", because we use global variable with name is name

# Local Variable


def say_hi():
    # This is local variable and we can't use this variable in not function environment
    your_name = "John"
    print(f"Hello {your_name}")


say_hi()

# example for this matery
# We have variable name and age
name = "Antony"
age = 18
# now, lets we changed value in variable name and age, with use function


def change_value(new_name, new_age):
    global name # so bad it can access in global, because we wanna changed value this variable
    global age # so bad it can access in global, because we wanna changed value this variable
    name = new_name
    age = new_age
    print(f"name is : {name} | age is : {age}")


# output is "name is : John | age is : 20", and its True
change_value("John", 20)
# now, lets to check variable name and age, has be changed
print(name)  # Output is "John", and its changed YES
print(age)  # Output is 20, and its changed YES
