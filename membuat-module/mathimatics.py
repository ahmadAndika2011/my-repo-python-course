def div(*numbers):
    total = numbers[0]**2
    for number in numbers:
        total /= number

    return total


def mul(*numbers):
    total = 1
    for number in numbers:
        total *= number

    return total


my_data = ["user1", "user2", "user3", "user4", "user5", "user6"]
filtered = list(filter(lambda value: value.endswith(("1", "2", "3")), my_data))
