def result(display, re, showinfo, ttk, input_numbers):
    current = display.get()
    list_operations = re.findall(r'\D', current)
    list_numbers = re.split(r'\+|\*|-|/', current)
    list_numbers = list(map(lambda value : int(value), list_numbers))
    # Multipication
    i = 0
    while i < len(list_operations):
        if "*" in list_operations[i]:
            list_numbers[i] = list_numbers[i] * list_numbers[i+1]
            del list_numbers[i+1]
            del list_operations[i]
        elif "/" in list_operations[i]:
            list_numbers[i] = list_numbers[i] / list_numbers[i+1]
            del list_numbers[i+1]
            del list_operations[i]
        else:
            i+=1
    # Summation
    i = 0
    while i < len(list_operations):
        if "+" in list_operations[i]:
            list_numbers[i] = list_numbers[i] + list_numbers[i+1]
            del list_numbers[i+1]
            del list_operations[i]
        elif "-" in list_operations[i]:
            list_numbers[i] = list_numbers[i] - list_numbers[i+1]
            del list_numbers[i+1]
            del list_operations[i]
        else: 
            i+=1
    
    # Result
    showinfo(title="Result", message=f"Hasilnya adalah {list_numbers[0]}")
    ttk.Label(input_numbers, text=f"Hasilnya adalah {list_numbers[0]}").pack(padx=10, pady=10, fill="x", expand=True)
