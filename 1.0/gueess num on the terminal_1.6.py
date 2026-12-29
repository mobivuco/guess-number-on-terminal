import random

best_tries = {"1": None, "2": None, "3": None}
diff_names = {"1": "Easy", "2": "Normal", "3": "Hard"}

while True:
    print("Choose difficulty:")
    print(f"1. Easy (1-50)   | Best: {best_tries['1'] or '-'}")
    print(f"2. Normal (1-100)| Best: {best_tries['2'] or '-'}")
    print(f"3. Hard (1-500)  | Best: {best_tries['3'] or '-'}")

    while True:
        choice = input("Enter choice (1/2/3): ").strip()
        if choice == "1":
            high = 50
            break
        elif choice == "2":
            high = 100
            break
        elif choice == "3":
            high = 500
            break
        else:
            print("Invalid choice! Please enter 1, 2, or 3")

    print("-" * 30)
    low = 1
    num = random.randint(low, high)
    tries = 0

    while True:
        try:
            guess = int(input(f"Guess a number ({low}-{high}): "))
        except ValueError:
            print("Invalid input. Please enter a valid number")
            continue

        if guess < low or guess > high:
            print(f"Out of range! Please enter a number between {low} and {high}")
            continue
            
        tries += 1
        diff = abs(guess - num)
        try_w = "try" if tries == 1 else "tries"

        if guess == num:
            print(f"Yes, it is {num}!")
            print(f"You guessed it in {tries} {try_w}!")
            if best_tries[choice] is None or tries < best_tries[choice]:
                best_tries[choice] = tries
                print(f"🎉 New Record for {diff_names[choice]} mode!")
            break
        else:
            if guess < num:
                low = guess + 1
            else:
                high = guess - 1

            if low == high:
                print(f"Only 1 number left, the answer must be {num}!")
                print(f"You narrowed it down in {tries} {try_w}!")
                if best_tries[choice] is None or tries < best_tries[choice]:
                    best_tries[choice] = tries
                    print(f"New Record for {diff_names[choice]} mode!")
                break

            if diff <= 5:
                hint = "a bit low" if guess < num else "a bit high"
                print(f"So close! Just {hint}, try again ({low}-{high})")
            elif guess < num:
                print(f"Too low! Try again ({low}-{high})")
            else:
                print(f"Too high! Try again ({low}-{high})")

    play_again = input("\nWould you like to play again? (yes/no): ").strip().lower()
    if play_again not in ("yes", "y"):
        print("Thanks for playing! Goodbye!")
        break
        
    print("-" * 30)
