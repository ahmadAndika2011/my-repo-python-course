import tkinter
from tkinter import ttk
import random
import package

window = tkinter.Tk()

# Styling Window
package.styling_window.styling(window)

# Input Form
input_form = ttk.Frame(window)
input_form.pack(padx=10, pady=10, fill="x", expand=True)

# Title
package.title_form.title(ttk, input_form)

# input
result = package.input_dice.input_dice(tkinter, ttk, input_form)

# Button
package.button.button(ttk, input_form, lambda: package.print_result.print_result(result, random))

window.mainloop()
