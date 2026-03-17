# KeyWord Args for create dictionary

def math_operation(*numbers, **operation):
    if (operation["option"]) == "sum":
        total = 0
        for number in numbers:
            total += number
        return total
    elif (operation["option"]) == "sub":
        total = numbers[0]
        for number in numbers:
            total -= number
        total += numbers[0]
        return total
    elif (operation["option"]) == "mul":
        total = 1
        for number in numbers:
            total *= number
        return total
    elif (operation["option"]) == "div":
        total = numbers[0]**2
        for number in numbers:
            total /= number
        return int(total)


print(math_operation(10, 3, option="div"))
