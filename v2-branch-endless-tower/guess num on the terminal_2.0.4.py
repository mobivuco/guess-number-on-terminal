import random

def choose_upgrade(hp, max_hp, has_shield):
    print("\n" + "=" * 40)
    print("FLOOR CLEARED! Choose 1 Upgrade:")
    print("=" * 40)
    print("1. [First Aid Kit] - Instantly restore 3 HP.")
    print("2. [Heart Container] - Max HP +3 and heal 3 HP.")
    print("3. [Time Hourglass] - First wrong guess every floor costs 0 HP.")

    while True:
        pick = input("Select upgrade (1/2/3): ").strip()
        if pick == "1":
            hp = min(max_hp, hp + 3)
            print("Acquired: [First Aid Kit]!")
            break
        elif pick == "2":
            max_hp += 3
            hp = min(max_hp, hp + 3)
            print("Acquired: [Heart Container]!")
            break
        elif pick == "3":
            has_shield = True
            print("Acquired: [Time Hourglass]!")
            break
        else:
            print("Invalid choice! Please enter 1, 2, or 3.")

    return hp, max_hp, has_shield

def play_floor(floor, hp, max_hp, has_shield):
    low = 1
    high = 20 + (floor - 1) * 15
    num = random.randint(low, high)
    tries = 0
    shield_used = False

    print("\n" + "-" * 40)
    print(f"FLOOR {floor} | HP: {hp}/{max_hp} | Shield: {'Yes' if has_shield else 'No'}")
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
            print(f"\nYes, it is {num}! Cleared Floor {floor} in {tries} {try_w}!")
            return hp

        if has_shield and not shield_used:
            shield_used = True
            print("[Time Hourglass] First mistake protected! 0 HP lost.")
        else:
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
        print("\n" + "=" * 40)
        print(f"Highest Floor Reached: {best_floor}")
        print("=" * 40)

        hp = 10
        max_hp = 10
        has_shield = False
        floor = 1

        while True:
            hp = play_floor(floor, hp, max_hp, has_shield)
            if hp > 0:
                if floor > best_floor:
                    best_floor = floor
                hp, max_hp, has_shield = choose_upgrade(hp, max_hp, has_shield)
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
