"""Number Guesing game"""
import random

secret_number = random.randint(1, 100)

while True:
    try:
        answer_user = input("Guesing the Number beetwen 1 and 100: ")
        if int(answer_user) < secret_number:
            print("Too Low")
        elif int(answer_user) > secret_number:
            print("Too High")
        else:
            print(f"Congratulation! you Guessed the Number")
            break
        # print(secret_number)
    except ValueError:
            print("please enter a valid number")
