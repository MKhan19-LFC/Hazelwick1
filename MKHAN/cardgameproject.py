import random

# Pick the first card
card = random.randint(1, 13)
next_card=random.randint(1, 13)
streak = 0
points=0

print("Welcome to Higher or Lower!")

while True: 
    if card == 1: 
        print("Your card is Ace") 
        break
    elif card == 11: 
        print("Your card is Jack") 
        break
    elif card == 12: 
        print("Your card is Queen") 
        break
    elif card == 13: 
        print("Your card is King") 
        break
    else: 
        print("Your card is", card)
        break

while True:
    guess =input("Will the next card be higher or lower?")

    # Pick the next card
    next_card = random.randint(1, 13)

    print("The next card is:", next_card)

    # Check if the guess is correct
    if guess == "higher" and next_card > card:
        print("Correct!")
        streak = streak + 1
        points = points + 10

    elif guess == "lower" and next_card < card:
        print("Correct!")
        streak = streak + 1
        points = points + 10

    else:
        print("Wrong!")
        print("Your final streak was:", streak)
        print("Your final points were:", points)
        break

    # Show the score
    print("Your streak is:", streak)
    print("Your points are:", points)

    # Make the next card the current card
    card = next_card