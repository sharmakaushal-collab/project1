import random

computer = random.choice([-1, 0, 1])
my_choice = input("enter your choice: ")
youdict = {"s": 1, "w": -1, "g": 0}
reversedict = {1: "snake", -1: "water", 0: "gun"}

you = youdict[my_choice]

print(f"You chose {reversedict[you]}\nComputer chose {reversedict[computer]}")

if(computer == you):
    print("it,s a draw!")

else:    
    if(computer == -1 and you == 1):
        print("you win!")

    elif(computer == -1 and you == 0):
        print("you lose!")

    elif(computer == 1 and you == -1):
        print("you lose!")        

    elif(computer == 0 and you == 1):
        print("you lose!")        

    elif(computer == 1 and you == 0):
        print("you win!")        

    elif(computer == 0 and you == -1):
        print("you win!")        

    elif(computer == -1 and you == 1):
        print("you win!")        

    else:
        print("something went wrong ")


     




        
        



