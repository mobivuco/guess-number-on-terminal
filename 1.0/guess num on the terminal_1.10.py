import random

def play_floor(floor, hp, max_hp):
    low = 1
    high = 20 + (floor - 1) * 15
    num = random.randint(low, high)
    tries = 0

    print("\n" + "-" * 40)
    print(f"FLOOR {floor} | HP: {hp}/{max_hp}")
    print("-" * 40)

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
            print(f"\n🎉 Yes, it is {num}! Cleared Floor {floor} in {tries} {try_w}!")
            if tries <= 3:
                hp = min(max_hp, hp + 2)
                print(f"[Fast Clear Bonus] <= 3 tries! Restored 2 HP ({hp}/{max_hp}).")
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
            if tries <= 3:
                hp = min(max_hp, hp + 2)
                print(f"[Fast Clear Bonus] <= 3 tries! Restored 2 HP ({hp}/{max_hp}).")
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
        print("\n" + "=" * 40)
        print(f"Highest Floor Reached: {best_floor}")
        print("=" * 40)

        hp = 10
        max_hp = 10
        floor = 1

        while True:
            hp = play_floor(floor, hp, max_hp)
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