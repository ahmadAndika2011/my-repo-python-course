# elif statement

# create input for user 
name = input("Enter your name Buddy... ")

if len(name) == 0:
    print("Enter your name")
elif len(name) > 10:
    print(f"your name so long {name.split(" ")[0]}")
else:
    print(f"Hello {name}")

print("Programs is ends in here")