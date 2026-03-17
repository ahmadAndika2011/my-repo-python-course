def selected(random, value_r_p_s):
    computers_selected = random.choice(value_r_p_s)
    user_selected = input("Rock, Paper, and Scissor? (r/p/s): ")

    return (computers_selected, user_selected)