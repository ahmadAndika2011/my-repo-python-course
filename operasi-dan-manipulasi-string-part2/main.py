# operator dalam method

# # case in string
# # upper
# say_hello = "hello dudes 👋👋👋"
# print(say_hello)
# # output is "HELLO DUDES 👋👋👋", because we changed words from lowercase to uppercase
# print(say_hello.upper(), "\n")
# # lower
# say_nigga = "WHASSUP NIGGA 👋👋👋"
# print(say_nigga)
# # output is "whassup nigga 👋👋👋", because we changed words from uppercase to lowercase
# print(say_nigga.lower(), "\n")
# # title
# first_conversation = "hELLO tHERE, iAM aNDIKA"
# print(first_conversation)
# # output is "Hello There, Iam Andika", because we changed to title structure
# print(first_conversation.title(), "\n")

# pengecekan string
# islower or all words in str is equals lowercase
name = "andika"
# output is True, because variable name is have lowercase in all words
print(name.islower())
# output is False, because variable name is have lowercase in all words
print(name.isupper())

# isupper or all words in str is equals uppercase
name = "ANDIKA"
# output is False, because variable name is have uppercase in all words
print(name.islower())
# output is True, because variable name is have uppercase in all words
print(name.isupper())

# istitle or first words in str is equals uppercase
name = "Andika"
# output is True, because variable name is have uppercase in first words
print(name.istitle())

# check with startswith and endswith
name = "Kim Jong Un"
# output is True, because first words in variable name is "Kim"
print(name.startswith("Kim"))
# output is True, because last words in variable name is "Un"
print(name.endswith("Un"))

# method split and join
# split, for create list from normal string
fruit = "Apple, Banana, pier"
print(fruit.split(", "))

# join, for create string from list
fruit = ['Apple', 'Banana', 'pier']
print(f"I have three fruits, I have ({", ".join(fruit)})")

# rjust, ljust, center
say_hi = 'hi dudes'
# output is "============hi dudes", because we have 20 place for words and if there is have a space so we use this space with "=" equals sign in right
print(f'{say_hi.rjust(20, "=")}')
# output is "hi dudes============", because we have 20 place for words and if there is have a space so we use this space with "=" equals sign in left
print(f'{say_hi.ljust(20, "=")}')
# output is "======hi dudes======", because we have 20 place for words and if there is have a space so we use this space with "=" equals sign and we placed th words in center
print(f'{say_hi.center(20, "=")}')

# strip
say_hi = "     whassup bro-----"
print(say_hi.strip(" ").strip("-")) # output is "whassup bro", because we delete its space and strip in this variable
