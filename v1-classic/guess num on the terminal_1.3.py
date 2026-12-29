import random

while True:
    num = random.randint(1, 100)
    tries = 0
    low = 1
    high = 100

    while True:
        try:
            guess = int(input(f"Guess {low}~{high} number: "))
        except ValueError:
            print("Please enter a valid number")
            continue

        if guess < low or guess > high:
            print(f"Please enter a number between {low} and {high}")
            continue
            
        tries += 1
        diff = abs(guess - num)

        if guess == num:
            print(f"Yes, it is {num}!")
            print(f"You guessed it in {tries} tries!")
            break
        else:
            if guess < num:
                low = guess + 1
            else:
                high = guess - 1

            if diff <= 5:
                hint = "a bit low" if guess < num else "a bit high"
                print(f"So close! Just {hint}, guess {low}~{high} again")
            elif guess < num:
                print(f"This number is too low, guess {low}~{high} again")
            else:
                print(f"This number is too high, guess {low}~{high} again")

    play_again = input("\nPlay again? enter (yes/no): ").strip().lower()
    if play_again not in ("yes", "y"):
        print("Thanks for playing")
        break
    print("-" * 30)
