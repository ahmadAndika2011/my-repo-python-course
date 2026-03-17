# Dice Rolling Games

# Import Random Module
import random

times = 0
while True:
    number_one = random.randint(1, 6)
    number_two = random.randint(1, 6)

    input_user = input("Roll the dice? (y/n): ").lower()
    if input_user == "y":
        times+= 1
        input_user = input("How many dice: ")
        list_dice = []
        for i in range(int(input_user)):
            list_dice.append(random.randint(1, 6))
        list_dice = tuple(list_dice)
        print(list_dice)
        continue
    elif input_user == "n":
        print("Thanks for Playing")
        print(f"you have already thrown the dice as many times as you can {times}")
        break
    else:
        print("Invalid choice!")
        continue
