def determine(user_selected, emojis_r_p_s, value_r_p_s, computers_selected):
    # Get Emojis
    computers_emojis = emojis_r_p_s[value_r_p_s.index(computers_selected)]
    user_emojis = emojis_r_p_s[value_r_p_s.index(user_selected)]

    if (user_selected == "r" and computers_selected == "s") or (user_selected == "s" and computers_selected == "p") or (user_selected == "p" and computers_selected == "r"):
        print(f"you {user_emojis}\ncomputer {computers_emojis}\nYou Win")
    elif (user_selected == "r" and computers_selected == "p") or (user_selected == "s" and computers_selected == "r") or (user_selected == "p" and computers_selected == "s"):
        print(f"you {user_emojis}\ncomputer {computers_emojis}\nYou Lose")
    else:
        print(f"you {user_emojis}\ncomputer {computers_emojis}\nYou Draw")
