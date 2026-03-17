def say_hello(FIRST_NAME, LAST_NAME, input_frame, ttk, showinfo):
    # Show to Window
    FULL_NAME = f"Hello {FIRST_NAME.get().strip()} {LAST_NAME.get().strip()}"

    ttk.Label(input_frame, text=FULL_NAME).pack(padx=10, pady=10, fill="x", expand=True)

    # Show to Alert
    showinfo(title="say Hi", message=f"Hello {FIRST_NAME.get().strip()} {LAST_NAME.get().strip()}")