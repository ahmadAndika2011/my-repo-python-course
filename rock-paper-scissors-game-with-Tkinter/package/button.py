from . import button_response

def button(ttk, card_item, input_user, keys_r_p_s):
    btn = ttk.Button(card_item, text="Enter", command=lambda : button_response.btn_response(input_user, keys_r_p_s))
    btn.pack(padx=10, pady=10, fill="x", expand=True)