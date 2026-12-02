import random
jackpot = random.randint(1, 10)
counter = 0
while True:
    guess = int(input("Enter your guess: "))
    counter += 1
    if guess < jackpot:
        print("Too low!")
    elif guess > jackpot:
        print("Too high!")
    else:
        print("Congratulations! You guessed the number!")
        break
print("You guessed the number in", counter, "tries!")