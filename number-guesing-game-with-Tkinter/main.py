import tkinter as tk
from tkinter import ttk
import random
import package

random_number = random.randint(1, 100)

window = tk.Tk()

package.styling.style(window)

# Styling
input_number = package.frame_input.frame_input(ttk, window)

# Label
package.label.label(ttk, input_number)

# form
Take_Value = package.form.form(tk, ttk, input_number)

# Submit Button
package.btn.btn(ttk, input_number, lambda: package.submit_btn.submit(
    Take_Value.get(), random_number))


window.mainloop()
