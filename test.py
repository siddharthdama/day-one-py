print("==============welcome to number guesser")
print ("==============the rules are simple==========")
print ("==============you have to guess the number between 1 and 50==========")
print ("==========right guesses and you win==========")

secret_no = 29
max_attempts = 5
attempts = 0
won = False
attempts_left = max_attempts - attempts

while attempts < max_attempts and not won:
    guess = int(input("Enter your guess: "))
    attempts += 1

    if guess == secret_no:
        won = True
        print("Congratulations! You've guessed the correct number.")
    elif guess <= 10:
        print("hot!!!!!!")
    elif guess <= 20:
        print("boiling!!!!!!")
    elif guess <= 30:
        print("close !!!!!!")
    elif guess <= 40:
        print("cold!!!!!!")
    elif guess <= 50:
        print("frozen!!!!!!")
    else:
        print("Please guess a number between 1 and 50.")

    attempts_left = max_attempts - attempts 
    if not won and attempts_left > 0:
        print(f"You have {attempts_left} attempts left.")