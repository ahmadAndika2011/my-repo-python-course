def input_dice(tkinter, ttk, input_form):
    result = tkinter.StringVar()
    input_user = ttk.Entry(input_form, textvariable=result)
    input_user.pack(padx=10, pady=10, fill="x", expand=True)
    return result