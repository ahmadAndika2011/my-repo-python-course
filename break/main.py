# Break
finish_num = int(input("Enter a finish Number: "))
i = 0
while True:
    i+=1
    if i == finish_num:
        print(f"We it's up to {finish_num}")
        break
    print(f'Now You have {i}')

