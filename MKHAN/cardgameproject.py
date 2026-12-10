import random

# Pick the first card
card = random.randint(1, 13)
streak = 0

print("Welcome to Higher or Lower!")

while True: 
 
    # Show the current card 
    if card == 1: 
        print("Your card is Ace") 
    elif card == 11: 
        print("Your card is Jack") 
    elif card == 12: 
        print("Your card is Queen") 
    elif card == 13: 
        print("Your card is King") 
    else: 
        print("Your card is", card)