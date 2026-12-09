import random

# TODO 1: Import the random module at the top of your file.

# TODO 2: Generate a random integer between 1 and 50 (inclusive) and store it as the secret number.

# TODO 3: Create a variable to track remaining attempts (start at 5).

# TODO 4: Write a while-loop that keeps running as long as remaining attempts are greater than 0.

# TODO 5: Inside the loop, ask the player for their guess (convert to int) and decrease remaining attempts by 1.

# TODO 6: Inside the loop, check the guess against the secret number:
#         - If the guess equals the secret number, print a win message and exit the loop immediately.
#         - If the guess is higher than the secret number, print a "too high" message (and show attempts left).
#         - Otherwise, print a "too low" message (and show attempts left).

# TODO 7: After the loop finishes, handle the loss condition: if the player ran out of attempts without guessing right, reveal the secret number.

secret_number = random.randint(1, 50)

remaining_attempts = 5 

while remaining_attempts > 0:
    player_guess = int(input("guess a number between 1 and 50\n"))
    remaining_attempts -= 1
    if player_guess == secret_number:
        print("You got it!")
        break
    elif player_guess > secret_number:
        print(f"too high!, you have {remaining_attempts} attempts left")
    else:
        print(f"too low! you have {remaining_attempts} attempts left")

if player_guess != secret_number and remaining_attempts == 0:
    print(f"{remaining_attempts} attempts left! You lose. The number was {secret_number}")