# continue, pass, break

# pass
i = 1
while i <= 5:
    if i == 2:
        pass  # only to placeholder
    print(i)
    i += 1
print("=" * 5, "PASS", "=" * 5, "\n")

# continue
i = 0
while i < 5:
    i += 1
    if i == 3:
        print("You Passed three") # if i equals three, so "this is 3" not printed in console, because we declarated continiue if this statement True
        continue
    print(f"this is {i}")

print("=" * 5, "CONTINUE", "=" * 5, "\n")
