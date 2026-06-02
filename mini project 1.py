import random
target = random.randint(1, 100)

while True:
    userChoice = int(input("Guess the target or Quit(Q) :"))
    if(userChoice == "Q"):
        break

    userChoice = int(userChoice)
    if(userChoice == target):
        print("Success : Correct guess!!")
        break
    elif(userChoice < target):
        print("your no. is too small. Choose a big no...")
    else:
        print("your no. is too big. Choose a small no...")    


print("-----GAME OVER-----")        