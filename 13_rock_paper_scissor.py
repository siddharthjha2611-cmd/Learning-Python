def game():
    import random
    choices = ["rock","paper","scissor"]
    computer = random.choice(choices)
    you = input("enter your choice: ").lower()

    if(you not in choices): 
        print("Bro spelling sahi kar!")
    else:
        print(f"You choose {you} \nComputer choose {computer}")
    
    if(computer == you): print("Results - DRAW!")
    else:
        if(computer == "rock" and you == "paper"): print("Results - YOU WIN!")
        elif(computer == "rock" and you == "scissor"): print("Results - YOU LOSE!")
    
        elif(computer == "paper" and you == "scissor"): print("Results - YOU WIN!")
        elif(computer == "paper" and you == "rock"): print("Results - YOU LOSE!")
    
        elif(computer == "scissor" and you == "rock"): print("Results - YOU WIN!")
        elif(computer == "scissor" and you == "paper"): print("Results - YOU LOSE!")

    rematch = input("Press R to PLAY AGAIN or Press Q to QUIT: ").lower()
    if(rematch == "r"):
        game()
    else:
        print("Mat khel ab mujhe kya!")
        return    
################################################################
play = input("Press P to PLAY or Press Q to QUIT: ").lower()
if(play == "p"):
    game()
else: 
    print("Khel chuchap ek baar")
    game()




