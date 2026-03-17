# Manipulasi List

data = ["Ahmad", "Andika", "Pratama"]

# Get Value from variable data
print(data[0])  # output is 'Ahmad', because index zero in data equals 'Ahmad
# output is 'Pratama', because if we use minus, so it started from last
print(data[-1])

# Get legngth variable data
print(len(data))  # output is three, because variable data have three value

# Add value to variable data according to what we want
data.insert(2, "Jackson")
# output is ['Ahmad', 'Andika', 'Jackson', 'Pratama'], because we insert Jackson in index two 2
print(data)

# add value to last
data.append("Mackwo")
# output is ['Ahmad', 'Andika', 'Jackson', 'Pratama', 'Mackwo'], because we add "Mackwo" in the last value
print(data)

# Combine The two list
new_data = ["bmw", "mercy", "aston martin"]
data.extend(new_data)
# output is ['Ahmad', 'Andika', 'Jackson', 'Pratama', 'Mackwo', 'bmw', 'mercy', 'aston martin'], because we combine a two list or more
print(data)

# Edit Data
data[-1] = "Jesko Absolute"
# output is ['Ahmad', 'Andika', 'Jackson', 'Pratama', 'Mackwo', 'bmw', 'mercy', 'Jesko Absolute'], because, we changed value from aston martin to Jesko Absolute
print(data)

# Remove Data
data.remove("Mackwo")
# output is ['Ahmad', 'Andika', 'Jackson', 'Pratama', 'bmw', 'mercy', 'Jesko Absolute'], because we remove value Mackwo in data
print(data)

# Remove Data from last
data.pop()
print(data) # output is ['Ahmad', 'Andika', 'Jackson', 'Pratama', 'bmw', 'mercy'], because we remove data from last so "Jesko Absolute" is lost