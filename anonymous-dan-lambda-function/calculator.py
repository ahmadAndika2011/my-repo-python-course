# Contoh Program calcullator dengan anonymous function, dengan teknik currying
def math_ops(num1):
    return lambda num2: num1 + num2


# call one
print(math_ops(2)(3)) # Output is five, because we declarated two for parameter num1 and three for paratemer num2 at return lambda

# call Two
math_ops_1 = math_ops(10)
print(math_ops_1(20)) # Output is thirty, because first we declarated ten for parameter math_ops, and second we declarated twenty for parameter in return lambda
