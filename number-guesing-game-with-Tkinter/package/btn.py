def btn(ttk, input_number, submit):
    submit_button = ttk.Button(input_number, text="SUBMIT", command=submit)
    submit_button.pack(padx=10, pady=10, fill="x", expand=True)