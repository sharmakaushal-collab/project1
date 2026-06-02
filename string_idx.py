# x = float(input("what,s x? "))
# y = float(input("what,s y? "))

# z = x / y

# print(f"{z:.2f}")

name = ("kaushal")

nameshort = name[0:5] #start from index 0 all the way till 3(excluding 3)
print(nameshort)

print(name.endswith("hal"))
print(name.startswith("ka"))
print(name.capitalize())

# problem 1
name = input("enter your name: ")

print(f"Good afternoon, {name}")

# problem 3
name = "kaushal moving forward and  growing in  spirituality"

print(name.replace("  "," ")) # strings are immutable which means that you cannot change them 
# by running functions on them