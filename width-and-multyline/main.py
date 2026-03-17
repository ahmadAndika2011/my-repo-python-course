# width and multyline
# lets to create variable

name = "ucup"
age = 12
grade = 7
is_passed = True

# String Standart
data_str = f"name : {name}, age : {age}, grade : {grade}, isPassed : {is_passed}"
print(5*"=", "DATA STRING", 5*"=")
print(data_str, "\n")

# String Multyline (\n, enter)
data_str = f"name : {name}\nage : {age}\ngrade : {grade}\nisPassed : {is_passed}"
print(5*"=", "DATA STRING", 5*"=")
print(data_str, "\n")

# string multyline (kutip tiga)
data_str = f"""name : {name}
age : {age}
grade : {grade}
isPassed : {is_passed}
"""
print(5*"=", "DATA STRING", 5*"=")
print(data_str)

# settings width
data_str = f"""name     : {name:>10}
age      : {age}
grade    : {grade}
isPassed : {is_passed}
"""
print(5*"=", "DATA STRING", 5*"=")
print(data_str)
