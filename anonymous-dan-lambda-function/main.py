# Lambda Function
def say_hello(name): return f"Hello {name}"


# Output is "Hello John", because it is same as when we create function and return "hello John"
print(say_hello("John"))

# example sorting list with use lambda, with length of value in list
list_user = ["john", "MICHAEL", "Andika"]
list_user.sort(key=lambda name: len(name))
# Output is :
# ['john', 'Andika', 'MICHAEL'], because we sorted with length of value
print(list_user)

# example filtered list, we can filtered by even number
list_number = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_number = list(filter(lambda num: num % 2 == 0, list_number))
# Output is : [2, 4, 6, 8, 10], because we only take even number
print(even_number)
# * example two
list_user = ["ahmad andika pratama","kamrech johan", "john clous", "mate andrew aspo"]
# take value most have letter a
letter_a = list(filter(lambda letter: letter.count("a") > 2, list_user))
# Output is ['ahmad andika pratama', 'mate andrew aspo'], because this value have letter "a" greater than 2
print(letter_a)


"""Anonymous Function"""
