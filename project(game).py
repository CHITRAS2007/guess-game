import random

randomNumber=random.randint(1,100)
Attempts=10

print("Welcome to number guess game.....")
print("Guess the number between 1 to 100")

while Attempts>0:
    guess=int(input("Enterr your guess:"))
    
    if guess==randomNumber:
        print("You won the game")
        break
    elif guess>randomNumber:
        print("high")
    else:
        print("Low")
        
    Attempts-=1

if Attempts==0:
    print("You lose the game")
    print("Correct number is:",randomNumber)