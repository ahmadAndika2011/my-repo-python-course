def submit(Take_Value, random_number):
    try:
        new_Take_Value = int(Take_Value)
        print(new_Take_Value)
        print(random_number)

        if new_Take_Value > random_number:
            print("Greater Than")
        elif new_Take_Value < random_number:
            print("Less Than")
        else:
            print("Congratulation You is Win")
    except ValueError:
        print("INvalid Input")