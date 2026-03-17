def button(ttk, input_form, print_result):
    btn = ttk.Button(input_form, text="Submit", command=print_result)
    btn.pack(padx=10, pady=10, fill="x", expand=True)