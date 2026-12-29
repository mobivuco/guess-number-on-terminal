import random

def play_floor(floor, hp):
    low = 1
    high = 20 + (floor - 1) * 15
    num = random.randint(low, high)
    tries = 0

    print("\n" + "-" * 35)
    print(f"FLOOR {floor} | HP: {hp}")
    print("-" * 35)

    while hp > 0:
        try:
            guess = int(input(f"[HP: {hp}] Guess ({low}-{high}): "))
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            continue

        if guess < low or guess > high:
            print(f"Out of range! Enter a number between {low} and {high}.")
            continue

        tries += 1
        diff = abs(guess - num)
        try_w = "try" if tries == 1 else "tries"

        if guess == num:
            print(f"\nYes, it is {num}! Cleared Floor {floor} in {tries} {try_w}!")
            return hp

        hp -= 1
        if hp <= 0:
            print(f"\nYou ran out of HP! The secret number was {num}.")
            return 0

        if guess < num:
            low = guess + 1
        else:
            high = guess - 1

        if low == high:
            print(f"\nOnly 1 number left, the answer must be {num}!")
            print(f"You narrowed it down in {tries} {try_w}!")
            return hp

        if diff <= 5:
            hint = "a bit low" if guess < num else "a bit high"
            print(f"So close! Just {hint}, try again ({low}-{high})")
        elif guess < num:
            print(f"Too low! Try again ({low}-{high})")
        else:
            print(f"Too high! Try again ({low}-{high})")

    return 0

def main():
    best_floor = 0
    while True:
        print("\n" + "=" * 35)
        print(f"Highest Floor Reached: {best_floor}")
        print("=" * 35)

        hp = 10
        floor = 1

        while True:
            hp = play_floor(floor, hp)
            if hp > 0:
                if floor > best_floor:
                    best_floor = floor
                floor += 1
            else:
                print(f"\nGAME OVER! You reached Floor {floor}.")
                break

        play_again = input("\nWould you like to climb the tower again? (yes/no): ").strip().lower()
        if play_again not in ("yes", "y"):
            print("Thanks for playing! Goodbye!")
            break

if __name__ == "__main__":
    main()
