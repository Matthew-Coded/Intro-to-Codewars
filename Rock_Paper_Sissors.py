# https://www.codewars.com/kata/5672a98bdbdd995fad00000f

def rps(p1, p2):
    #your code here
    if p1.lower() == p2.lower():
        return "Draw!"
    
    if p1.lower() == "rock":
        if p2.lower() == "paper":
            return "Player 2 won!"
        else:
            return "Player 1 won!"
        
    if p1.lower() == "rock":
        if p2.lower() == "sissors":
            return "Player 1 won!"
        else:
            return "Player 2 won!"
        
    if p1.lower() == "paper":
        if p2.lower() == "rock":
            return "Player 1 won!"
        else:
            return "Player 2 won!"
        
    if p1.lower() == "paper":
        if p2.lower() == "sissors":
            return "Player 2 won!"
        else:
            return "Player 1 won!"
        
    if p1.lower() == "sissors":
        if p2.lower() == "rock":
            return "Player 2 won!"
        else:
            return "Player 1 won!"        
        
    if p1.lower() == "sissors":
        if p2.lower() == "paper":
            return "Player 1 won!"
        else:
            return "Player 2 won!"
        
# Player 2
    if p2.lower() == "rock":
        if p1.lower() == "paper":
            return "Player 1 won!"
        else:
            return "Player 2 won!"
        
    if p2.lower() == "rock":
        if p1.lower() == "sissors":
            return "Player 2 won!"
        else:
            return "Player 1 won!"
        
    if p2.lower() == "paper":
        if p1.lower() == "rock":
            return "Player 2 won!"
        else:
            return "Player 1 won!"
        
    if p2.lower() == "paper":
        if p1.lower() == "sissors":
            return "Player 1 won!"
        else:
            return "Player 2 won!"
        
    if p2.lower() == "sissors":
        if p1.lower() == "rock":
            return "Player 1 won!"
        else:
            return "Player 2 won!"        
        
    if p2.lower() == "sissors":
        if p1.lower() == "paper":
            return "Player 2 won!"
        else:
            return "Player 1 won!"