# perulangan for-loop

# 1. menggunakan list
print("=" * 5, "With List", "=" * 5)
data_id = [1, 2, 3, 4, 5]
for number in data_id:
    # number can change anything, and we can get value from index one until finish
    print(number)
print("=" * 5, "Ends With List", "=" * 5, "\n")

# 2. Use range
print("=" * 5, "With Range", "=" * 5)
range_5 = range(5)
for num in range_5:
    print(num)
print()
range_5 = range(1, 6)
for num in range_5:
    print(num)
print("=" * 5, "Ends With Range", "=" * 5, "\n")

# Use Strings
name = "Ahmad Andika Pratama"
for char in name:
    print(char)
