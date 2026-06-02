# problem 4 (to find sum of n natural numbers)

n = int(input("Enter the number:"))
i = 1
sum = 0
while(i <= n):
    sum += 1
    i += 1

print(sum)   

# to calculate factorial of given number using for loop

n = int(input("Enter the number: "))
product = 1
for i in range(1, n+1):
    product = product * i

print(f"The factorial of {n} is {product}")

# Star problem
'''
For n = 3
  *
  ***
*****
'''
n = int(input("Enter the number: "))
for i in range(1, n+1):
    print(" "* (n-i), end="") # end="" gives a new line by default
    print("*"* (2*i-1), end="")
    print("")

# problem 8 

n = int(input("Enter the number: "))
for i in range(1, n+1):
    print("*"* i, end="")
    print("")

# Problem 9
'''
***
* * for n = 3
***
'''
n = int(input("Enter the number: "))
for i in range(1, n+1):
    if(i==1 or i==n):
        print("*"* n, end="")
    else:
        print("*", end="")
        print(" "* (n-2), end="")
        print("*", end="")
    print("")



