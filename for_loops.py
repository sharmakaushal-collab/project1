n = 10

sum = 0
for i in range(1, n+1):
    sum += i
print("total sum =",sum)    
     

# for loop

for i in range(0, 100, 4):
    print(i)    
    
# for loop in list

list = [1, 3, 4, 5, 100, 22, 234]    

for i in list:
    print(i)

t = (4, 5, 6, 7, 90, 100, 12)   
for i in t:
    print(i) 

# Same for string

# Problem 10 
# Print multiplication table using for loops in reversed order

n = int(input("Enter the number: "))
for i in range(1, 11):
    print(f"{n} X {11-i} = {n*(11-i)}")