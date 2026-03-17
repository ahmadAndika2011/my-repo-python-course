# Default Argument

# example
def say_hello(name="Andika", age=None):
    return f"Hello I'm {name}, I'm {age} years old"


# Access value which will changed
print(say_hello(age=15))
