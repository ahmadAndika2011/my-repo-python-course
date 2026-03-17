def input_card(tkinter, ttk, card_item):
    from_input_user = tkinter.StringVar()
    input_card = ttk.Entry(card_item, textvariable=from_input_user)
    input_card.pack(padx=10, pady=10, fill="x", expand=True)
    return from_input_user