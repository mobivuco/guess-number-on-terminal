import random

while True:
    print("Choose difficulty:")
    print("1. Easy (1-50, 6 HP)")
    print("2. Normal (1-100, 8 HP)")
    print("3. Hard (1-500, 10 HP)")

    while True:
        choice = input("Enter choice (1/2/3): ").strip()
        if choice == "1":
            high = 50
            hp = 6
            break
        elif choice == "2":
            high = 100
            hp = 8
            break
        elif choice == "3":
            high = 500
            hp = 10
            break
        else:
            print("Invalid choice! Please enter 1, 2, or 3")

    print("-" * 30)
    low = 1
    num = random.randint(low, high)
    tries = 0

    while hp > 0:
        try:
            guess = int(input(f"[HP: {hp}] Guess a number ({low}-{high}): "))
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
            print(f"You guessed it in {tries} {try_w} with {hp} HP left!")
            break
        else:
            hp -= 1
            if hp <= 0:
                print(f"\nYou ran out of HP! Game Over! The secret number was {num}.")
                break

            if guess < num:
                low = guess + 1
            else:
                high = guess - 1

            if low == high:
                print(f"Only 1 number left, the answer must be {num}!")
                print(f"You narrowed it down in {tries} {try_w}!")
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
