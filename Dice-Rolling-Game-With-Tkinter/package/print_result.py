def print_result(result, random):
    if result.get().isdigit():
        list_dice = []
        i = 0
        for i in range(int(result.get())):
            dice = random.randint(1, 6)
            list_dice.append(dice)
        list_dice = tuple(list_dice)
        print(list_dice)
    else:
        print("Invalid! Input")