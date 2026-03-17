import tkinter
from tkinter import ttk
import random
import package

list_r_p_s = {"r": "🪨", "p": "📃", "s": "✂️"}
keys_r_p_s = tuple(list_r_p_s.keys())

# Computers Selected
computer_selected = random.choice(keys_r_p_s)

window = tkinter.Tk()

# Styling
package.styling.style(window)

# Card Item
card_item = package.card_item.card_item(ttk, window)

# Title Card
package.title_card.title_card(ttk, card_item)

# Input Card
input_user = package.input_card.input_card(tkinter, ttk, card_item)

# Button


def btn_response():
    if list_r_p_s[input_user.get()] == list_r_p_s[computer_selected]:
        print("You Draw")
    elif (list_r_p_s[input_user.get()] == "🪨" and list_r_p_s[computer_selected] == "📃") or (list_r_p_s[input_user.get()] == "📃" and list_r_p_s[computer_selected] == "✂️") or (list_r_p_s[input_user.get()] == "✂️" and list_r_p_s[computer_selected] == "🪨"):
        print("You Lose")
    else:
        print("You Win")
btn = ttk.Button(card_item, text="Enter", command=btn_response)
btn.pack(padx=10, pady=10, fill="x", expand=True)

window.mainloop()
