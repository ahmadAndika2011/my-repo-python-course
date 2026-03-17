# function with return

# with one return
def sum(first_number, second_number):
    result = first_number + second_number
    return result


# print(sum(10, 5))  # Output is fiften 15, because ten plus five is fiften

# with more than one return


def all_operation(first_number, second_number):
    sum = first_number + second_number
    sub = first_number - second_number
    mul = first_number * second_number
    div = first_number / second_number

    return sum, sub, mul, div


summation, substraction, multiplication, division = all_operation(30, 5)

print(summation) # Output is 35 because 30 plus 5 is thirtyfive 35
print(substraction) # Output is 25 because 30 minus 5 is twentyfive 25
print(multiplication) # Output is 150 because 30 multiply 5 is oneHundred fifty 150
print(division) # Output is 6 because 30 for 5 is six 6
