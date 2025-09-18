# import modules

import random
import time


# end of code block; define picks

picks = ("rock", "paper", "scissors")
comp_pick = random.choice(picks)


# end of code block; player name

player_name = input("please enter your name ")

excluded_names = ("jim", "broughton", "jim broughton", "jim_broughton")

if player_name.lower() in excluded_names:
    print ("****************************************************")
    time.sleep(.5)
    print("Game Over")
    time.sleep(.5)
    print("you old codger")

else:
    player_pick = input("please pick rock, paper, or scissors ")
    
    #end of code block; player input
    
    if player_pick not in picks:
        while player_pick not in picks:
            player_pick = input("I'm sorry, I didn't understand that. Please pick rock, paper, or scissors")
        print ("well done")
    
    
    #code block ends; game reveal countdown
    
    time.sleep(.5)
    print ("****************************************************")
    time.sleep(.5)
    
    RPS = ("✊ROCK", "✋PAPER", "✌SCISSORS", "!!!!!!!!!!!!!!")
    
    for x in range(3,0,-1):
        print(x, end="... \n")
        time.sleep(.5)
    
    for x in RPS:
        print (x, end=" ")
        time.sleep(.5)
    
    
    print (" ")
    print ("****************************************************")
    time.sleep(.5)
    
    # code block ends; reveal choices
    
    print("you picked: ", end ="")
    time.sleep(.5)
    
    if player_pick == "rock":
        print("rock 🪨")
    elif player_pick == "paper":
        print("paper 📜")
    else:
        print("scissors ✂")
    time.sleep(1)
    
    print ("computer picked: ", end="") 
    time.sleep(1.5)
    
    if comp_pick == "rock":
        print("rock 🪨")
    elif comp_pick == "paper":
        print("paper 📜")
    else:
        print("scissors ✂")
    time.sleep(1)
    
    #code block ends; define ending scenarios 
    
    def rock_rock():
        print("rock stares at rock...")
        time.sleep(1.5)
        
    def rock_paper():
        print("paper covers rock")
        time.sleep(.5)
        
    def rock_scissors():
        print("rock blunts scissors")
        time.sleep(.5)
    
    def paper_paper():
        print("paper covers paper...")
        time.sleep(1.5)
        
    def paper_scissors():
        print("scissors cut paper")
        time.sleep(.5)
    
    def scissors_scissors():
        print("scissors scissor scissors")
        time.sleep(1.5)
    
    #code block ends; define ending outputs
    
    def draw():
        time.sleep(1)
        print("DRAW")
        time.sleep(1)
    
    def win():
        time.sleep(1)
        print("YOU WIN")
        time.sleep(1)
    
    def lose():
        time.sleep(1)
        print("YOU LOSE")
        time.sleep(1)
    
    #code block ends; game logic
    
    if player_pick == "rock":
        if comp_pick == "rock":
            rock_rock()
            draw()
        elif comp_pick == "paper":
            rock_paper()
            lose()
        else:
            rock_scissors()
            win()
    
    elif player_pick == "paper":
        if comp_pick == "rock":
            rock_paper()
            win()
        elif comp_pick == "paper":
            paper_paper()
            draw()
        else:
            paper_scissors()
            lose()
    
    elif player_pick == "scissors":
        if comp_pick == "rock":
            rock_scissors()
            lose()
        elif comp_pick == "paper":
            paper_scissors()
            win()
        else:
            scissors_scissors()
            draw()
    
    # code block ends; witty quote
    
    quotes = ("Better luck next time", 
    "Good game champ.", 
    "Way to go, sport.", 
    "something something monty python",
    "Wow, what a contest!",
    "Game Over")
    
    quote_pick = random.choice(quotes)
    print(quote_pick)
    time.sleep(5)
