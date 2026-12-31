# Outer while loop: keeps the game running as long as the player wants to play
play_again = "yes"

while play_again.lower() == "yes":
    secret_number = 7
    attempts = 0
    max_attempts = 3
    
    print("\n--- New Game! Guess the number between 1 and 10 ---")
    
    # Inner while loop (nested loop): runs for each guess in the current round
    while attempts < max_attempts:
        guess = int(input("Enter your guess: "))
        attempts += 1
        
        # if/elif/else statement to check the guess
        if guess == secret_number:
            print(f"You won in {attempts} tries!")
            break # Stops the inner loop early
        elif guess < secret_number:
            print("Too low!")
        else:
            print("Too high!")
            
    # Another if statement to check if they ran out of attempts
    if guess != secret_number:
        print(f"Out of tries! The number was {secret_number}.")
        
    # Ask if they want to repeat the outer while loop
    play_again = input("Play again? (yes/no): ")

print("Thanks for playing!")