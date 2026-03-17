def form(tk, ttk, input_number):
    Take_Value = tk.StringVar()
    form = ttk.Entry(input_number, textvariable=Take_Value)
    form.pack(padx=10, pady=10, fill="x", expand=True)
    return Take_Value