# problem 1

n = int(input("Enter a number: "))

for i in range(1, 11):
    print(f"{n} X {i} = {n * i}")

# problem 2

list = ["millie", "henry", "harry", "eleven"]

for name in list:
    if(name.startswith("h")):
        print(f"hello {name}")
    
# problem 3    

n = int(input("Enter a number: "))

i =1
while (i < 11):
    print(f"{n} X {i} = {n * i}")
    i += 1

# Problem 4 (wap to find whether a given no. is prime or not)

n = int(input("Enter a number: "))

for i in range(2, n):
    if(n % i) == 0:
        print("Number is not prime")
        break
else:
    print("Number is prime")    



    