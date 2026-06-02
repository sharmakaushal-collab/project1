# MAKING A SPAM MESSAGE DETECTING USING IF-ELSE LOOP
# problem 3

p1 = "Make a lot of money "
p2 = "by doing wrong things"
p3 = "like doing gambling"
p4 = "and all the money that earned is black money"

message = input("Enter your comment: ")

if((p1 in message) or (p2 in message) or (p3 in message) or (p4 in message)):
    print("This comment is spam")

else:
    print("This comment is not a spam")    


# problem 4

username = input("enter username")

if(len(username)<10):
    print("Username contain less than 10 characters")

else:
    print("All is well")

#    Problem 5

marks = int(input("Enter your marks: "))

if(marks<= 100 and marks<= 90):
    grade = "Ex"
elif(marks<= 90 and marks>=80):
    grade = "A" 
elif(marks<= 80 and marks>=70):
    grade = "B" 
elif(marks<= 70 and marks>=60):
    grade = "C" 
elif(marks<= 60 and marks>=50):
    grade = "D" 
elif(marks<= 50):
    grade = "F" 

print("Your grade is: ", grade)