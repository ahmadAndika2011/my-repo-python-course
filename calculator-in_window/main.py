import tkinter as tk
from tkinter import ttk
from tkinter.messagebox import showinfo
import re
import package

Window = tk.Tk()

# Styling Window
package.styling_window.styling(Window)

# Calculator Frame
input_numbers = ttk.Frame(Window)
# Styling Calculator Form
input_numbers.pack(padx=10, pady=10, fill="x", expand=True)

# Button 1 One
display = tk.StringVar()
ttk.Entry(input_numbers, textvariable=display).pack(padx=10, pady=10, fill="x", expand=True)
def btn_clicked(value):
    current = display.get()
    display.set(current + str(value))

btn_one = ttk.Button(input_numbers, text="1", command=lambda: btn_clicked(1)).pack(padx=10, pady=10, fill="x", expand=True)
btn_two = ttk.Button(input_numbers, text="2", command=lambda: btn_clicked(2)).pack(padx=10, pady=10, fill="x", expand=True)
btn_three = ttk.Button(input_numbers, text="3", command=lambda: btn_clicked(3)).pack(padx=10, pady=10, fill="x", expand=True)
btn_four = ttk.Button(input_numbers, text="4", command=lambda: btn_clicked(4)).pack(padx=10, pady=10, fill="x", expand=True)
btn_five = ttk.Button(input_numbers, text="5", command=lambda: btn_clicked(5)).pack(padx=10, pady=10, fill="x", expand=True)
btn_six = ttk.Button(input_numbers, text="6", command=lambda: btn_clicked(6)).pack(padx=10, pady=10, fill="x", expand=True)
btn_seven = ttk.Button(input_numbers, text="7", command=lambda: btn_clicked(7)).pack(padx=10, pady=10, fill="x", expand=True)
btn_eight = ttk.Button(input_numbers, text="8", command=lambda: btn_clicked(8)).pack(padx=10, pady=10, fill="x", expand=True)
btn_nine = ttk.Button(input_numbers, text="9", command=lambda: btn_clicked(9)).pack(padx=10, pady=10, fill="x", expand=True)
btn_zero = ttk.Button(input_numbers, text="0", command=lambda: btn_clicked(0)).pack(padx=10, pady=10, fill="x", expand=True)

# Operation
plus_operation = ttk.Button(input_numbers, text="+", command=lambda: btn_clicked("+")).pack(padx=10, pady=10, fill="x", expand=True)
multiply_operation = ttk.Button(input_numbers, text="*", command=lambda: btn_clicked("*")).pack(padx=10, pady=10, fill="x", expand=True)
Subs_operation = ttk.Button(input_numbers, text="-", command=lambda: btn_clicked("-")).pack(padx=10, pady=10, fill="x", expand=True)
division_operation = ttk.Button(input_numbers, text="/", command=lambda: btn_clicked("/")).pack(padx=10, pady=10, fill="x", expand=True)

# Enter
btn_result = ttk.Button(input_numbers, text="SEE RESULT", command=lambda: package.mathematics.result(display, re, showinfo, ttk, input_numbers)).pack(padx=10, pady=15, fill="x", expand=True)

# LOOP Window
Window.mainloop()