import random
import package

(value_r_p_s, emojis_r_p_s) = package.my_list.my_list()

def loops():
    while True:
        (computers_selected, user_selected) = package.input_selected.selected(random, value_r_p_s)
        
        if user_selected == "r" or user_selected == "p" or user_selected == "s":
            package.determination.determine(user_selected, emojis_r_p_s, value_r_p_s, computers_selected)
        else:
            print("Invalid! choice")
            continue
        
        # continue or break
        while True:
            is_go = input("Continue? (y/n): ").lower()
            if is_go == "y":
                break
            elif is_go == "n":
                exit()
            else:
                continue

loops()