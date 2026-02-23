import random
print("snake=s","water=w","gun=g")

computer = random.choice([-1,0,1])
youstr = input("enter your choice: ")
youDict = ({"s": 1 , "w": -1 , "g": 0})

reversedict = {1: "snake", -1: "water", 0: "gun" }

you = youDict[youstr]
print(f"you choose {reversedict[you]} \n computer choose {reversedict[computer]}")

if(computer == you):
    print("It's Draw")

else:
    if(computer ==-1) and (you ==1):
        print("you win")
    elif(computer ==-1) and(you ==0):
        print("you lose!")
    elif(computer ==1 )and (you ==-1):
        print("you lose!")  
    elif(computer ==1) and (you ==0):
        print("you Win!")
    elif(computer ==0) and (you ==-1):
        print("you win!")
    elif(computer ==0) and( you ==1):
        print("you lose!")
    else:
        print("somthing went worng!")


