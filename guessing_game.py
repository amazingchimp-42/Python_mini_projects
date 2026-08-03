import random
def guessing_game():
    num = random.randint(1,1000)
    print ("i'm thinking of a number between 1 and 1000, what is it?")
    while True:
        try:
            guess = int(input("what is your guess?"))
        except ValueError:
            print("please enter a valid integer")
            continue
        if guess < num:
            print("Too low, Try again")
        elif guess > num:
            print("Too high, try again")
        else:
            print(f"spot on! the number was {num}")
            break
guessing_game()
