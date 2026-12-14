import random 
items = ["rock","paper","scissors"]
while True:
    computer = random.choice(items)
    user = input("rock paper scissors").lower()
    if user == "exit":
            print("Game Over!")
            break
    
    if user not in items:
            print("Invalid choice! Try again.")
            continue
    
    print("computer choose",computer)

    if user==computer:
        print("Match draw")

    elif user=="rock" and computer=="scissors":
        print("user win!!")

    elif user=="paper" and computer=="rock":
        print("computer win!!")

    elif user=="scissors" and computer=="paper":
        print("user win!!")

    else:
        print("copmuter win!!") 

