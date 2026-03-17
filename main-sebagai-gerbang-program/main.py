import summation

# __main__ for gate program
# print(__name__)  # Output is __main__

# Run code from summation.py
if summation == "__main__":
    print(summation.sum(2, 3))
else:
    print("harus dijalankan di file summation")
# Output is "harus dijalankan di file summation", because we run this code in main.py not summation.py
