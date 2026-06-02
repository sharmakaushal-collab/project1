a = int(input("enter your age: "))

# If statement no: 1
if(a%2 == 0):
    print("a is even")
# End of if statement no.1

#If statement no: 2
if(a>=18):
    print("You can eligible for driving license: ")
    print("You can drive car")

elif(a<0):
    print("you are entering an invaid age")

else:
    print("you cannot drive car get jail if caught")    


# practise Qstn no.1
# Wap to find the greatest of four numbers enter by user

a1 = int(input("enter no 1: "))
a2 = int(input("enter no 2: "))
a3 = int(input("enter no 3: "))
a4 = int(input("enter no 4: "))

if(a1>a2 and a1>a3 and a1>a4):
    print("Greatest no is a1: ", a1)

elif(a2>a1 and a2>a3 and a2>a4):
    print("Greatest no is a2: ", a2)

elif(a3>a1 and a3>a2 and a3>a4):
    print("Greatest no is a3: ", a3)

else:
    print("Greatest no is a4:")

# Problem no. 2

marks1 = int (input("Enter marks 1: "))  
marks2 = int (input("Enter marks 2: "))  
marks3 = int (input("Enter marks 3: "))

# Check for total percentage
total_percentage = (100*(marks1 + marks2 + marks3))/300

if(total_percentage >= 40 and marks1>=33 and marks2>=33 and marks3>=33):
    print("You are passed: ", total_percentage)

else:
    print("You failed, try again next year:", total_percentage)    



