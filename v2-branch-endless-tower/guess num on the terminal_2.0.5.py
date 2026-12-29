import random

def choose_talent(player):
    print("\n" + "=" * 45)
    print("FLOOR CLEARED! Choose 1 Upgrade:")
    print("=" * 45)
    print("1. [First Aid Kit] - Instantly restore 3 HP.")
    print("2. [Heart Container] - Max HP +3 and heal 3 HP.")
    print("3. [Time Hourglass] - First wrong guess every floor costs 0 HP.")
    print("4. [Parity Radar] - Reveals Odd or Even at floor start.")

    while True:
        pick = input("Select upgrade (1/2/3/4): ").strip()
        if pick == "1":
            player["hp"] = min(player["max_hp"], player["hp"] + 3)
            player["talents"].append("heal")
            print("Acquired: [First Aid Kit]!")
            break
        elif pick == "2":
            player["max_hp"] += 3
            player["hp"] = min(player["max_hp"], player["hp"] + 3)
            player["talents"].append("max_hp")
            print("Acquired: [Heart Container]!")
            break
        elif pick == "3":
            player["talents"].append("shield")
            print("Acquired: [Time Hourglass]!")
            break
        elif pick == "4":
            player["talents"].append("parity")
            print("Acquired: [Parity Radar]!")
            break
        else:
            print("Invalid choice! Please enter 1, 2, 3, or 4.")

def play_floor(floor, player):
    low = 1
    high = 20 + (floor - 1) * 15
    num = random.randint(low, high)
    tries = 0
    shield_used = False

    print("\n" + "-" * 45)
    print(f"FLOOR {floor} | HP: {player['hp']}/{player['max_hp']} | Talents: {len(player['talents'])}")
    if "parity" in player["talents"]:
        parity_str = "EVEN" if num % 2 == 0 else "ODD"
        print(f"[Parity Radar] The secret number is {parity_str}.")
    print("-" * 45)

    while player["hp"] > 0:
        try:
            guess = int(input(f"[HP: {player['hp']}] Guess ({low}-{high}): "))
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
            return True

        if "shield" in player["talents"] and not shield_used:
            shield_used = True
            print("[Time Hourglass] First mistake protected! 0 HP lost.")
        else:
            player["hp"] -= 1
            if player["hp"] <= 0:
                print(f"\nYou ran out of HP! The secret number was {num}.")
                return False

        if guess < num:
            low = guess + 1
        else:
            high = guess - 1

        if low == high:
            print(f"\nOnly 1 number left, the answer must be {num}!")
            print(f"You narrowed it down in {tries} {try_w}!")
            return True

        if diff <= 5:
            hint = "a bit low" if guess < num else "a bit high"
            print(f"So close! Just {hint}, try again ({low}-{high})")
        elif guess < num:
            print(f"Too low! Try again ({low}-{high})")
        else:
            print(f"Too high! Try again ({low}-{high})")

    return False

def main():
    best_floor = 0
    while True:
        print("\n" + "=" * 45)
        print(f"Highest Floor Reached: {best_floor}")
        print("=" * 45)

        player = {
            "hp": 10,
            "max_hp": 10,
            "talents": [],
        }
        floor = 1

        while True:
            survived = play_floor(floor, player)
            if survived:
                if floor > best_floor:
                    best_floor = floor
                choose_talent(player)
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
