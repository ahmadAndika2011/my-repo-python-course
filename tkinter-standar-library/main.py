import tkinter as tk
from tkinter import ttk
from tkinter.messagebox import showinfo

# My Package
from package import btn_clicked

window = tk.Tk()

# Desain Window
window.configure(background="#7B86FF")
window.geometry("250x400")
window.resizable(False, False)
window.title("Belajar Tkinter")

# Frame Input
input_frame = ttk.Frame(window)
input_frame.pack(padx=10, pady=10, fill="x", expand=True)

# Add component to input frame
FIRST_NAME = tk.StringVar()
LAST_NAME = tk.StringVar()

# Input one
ttk.Label(input_frame, text="Enter Your First name:").pack(fill="x", expand=True)
ttk.Entry(input_frame, textvariable=FIRST_NAME).pack(pady=5, fill="x", expand=True)
# Input two
ttk.Label(input_frame, text="Enter Your Last name:").pack(fill="x", expand=True)
ttk.Entry(input_frame, textvariable=LAST_NAME).pack(pady=5, fill="x", expand=True)
# Button
ttk.Button(input_frame, text="Submit", command=lambda: btn_clicked.say_hello(FIRST_NAME, LAST_NAME, input_frame, ttk, showinfo)).pack(pady=5, padx=5, fill="x", expand=True)

window.mainloop()
