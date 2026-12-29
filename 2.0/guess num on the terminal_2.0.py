import random

ALL_TALENTS = [
    {"id": "heal", "name": "First Aid Kit", "desc": "Instantly restore 3 HP.", "stackable": True},
    {"id": "max_hp", "name": "Heart Container", "desc": "Max HP +3 and heal 3 HP.", "stackable": True},
    {"id": "sixth_sense", "name": "Sixth Sense", "desc": "'So close!' warning triggers within 10 (instead of 5).", "stackable": False},
    {"id": "shield", "name": "Time Hourglass", "desc": "The first wrong guess on every floor costs 0 HP.", "stackable": False},
    {"id": "shrink", "name": "Precision Blast", "desc": "Automatically eliminate 20% of the range at floor start.", "stackable": True},
    {"id": "parity", "name": "Parity Radar", "desc": "Reveals whether the target is Odd or Even at floor start.", "stackable": False},
    {"id": "vampire", "name": "Bloodlust", "desc": "Heal 2 HP if you clear a floor in 3 tries or less.", "stackable": False},
    {"id": "lucky_coin", "name": "Lucky Coin", "desc": "25% chance to dodge HP loss on a wrong guess.", "stackable": False},
    {"id": "greed", "name": "Greed Pact", "desc": "Next floor's range is DOUBLED, but clearing it heals 5 HP!", "stackable": True},
    {"id": "math_wiz", "name": "Mathematician", "desc": "Reveals if the target is divisible by 3 at floor start.", "stackable": False},
]

def choose_talent(player):
    available = [
        t for t in ALL_TALENTS
        if t["stackable"] or t["id"] not in player["talents"]
    ]
    if not available:
        print("\nYou have unlocked all unique talents! +2 HP bonus instead.")
        player["hp"] = min(player["max_hp"], player["hp"] + 2)
        return

    choices = random.sample(available, min(3, len(available)))
    print("\n" + "=" * 45)
    print("FLOOR CLEARED! Choose 1 Roguelike Talent:")
    print("=" * 45)
    for idx, t in enumerate(choices, 1):
        print(f"  {idx}. [{t['name']}] - {t['desc']}")

    while True:
        pick = input("Select talent (1/2/3): ").strip()
        if pick in ("1", "2", "3") and int(pick) <= len(choices):
            chosen = choices[int(pick) - 1]
            apply_talent(player, chosen)
            break
        print("Invalid choice! Please enter 1, 2, or 3.")

def apply_talent(player, talent):
    tid = talent["id"]
    player["talents"].append(tid)
    print(f"Acquired: [{talent['name']}]!")

    if tid == "heal":
        player["hp"] = min(player["max_hp"], player["hp"] + 3)
    elif tid == "max_hp":
        player["max_hp"] += 3
        player["hp"] = min(player["max_hp"], player["hp"] + 3)
    elif tid == "greed":
        player["greed_stacks"] += 1

def play_floor(floor, player):
    low = 1
    high = 20 + (floor - 1) * 15

    greed_active = False
    if player["greed_stacks"] > 0:
        high *= 2
        greed_active = True
        player["greed_stacks"] -= 1

    num = random.randint(low, high)
    tries = 0
    shield_used = False

    print("\n" + "-" * 45)
    print(f"FLOOR {floor} | HP: {player['hp']}/{player['max_hp']} | Talents: {len(player['talents'])}")
    if greed_active:
        print("[Greed Pact Active] Range doubled! Clear this floor for +5 HP!")

    shrink_count = player["talents"].count("shrink")
    for _ in range(shrink_count):
        cut = max(1, int((high - low) * 0.1))
        if num - low > cut:
            low += cut
        if high - num > cut:
            high -= cut
    if shrink_count > 0:
        print(f"[Precision Blast] Range narrowed to ({low}-{high})!")

    if "parity" in player["talents"]:
        parity_str = "EVEN" if num % 2 == 0 else "ODD"
        print(f"[Parity Radar] The secret number is {parity_str}.")

    if "math_wiz" in player["talents"]:
        div3_str = "IS" if num % 3 == 0 else "is NOT"
        print(f"[Mathematician] The number {div3_str} divisible by 3.")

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
        try_w = "try" if tries == 1 else "tries"

        if guess == num:
            print(f"\n🎉 Yes, it is {num}! Cleared Floor {floor} in {tries} {try_w}!")
            handle_floor_win(player, tries, greed_active)
            return True

        if "shield" in player["talents"] and not shield_used:
            shield_used = True
            print("[Time Hourglass] First mistake protected! 0 HP lost.")
        elif "lucky_coin" in player["talents"] and random.random() < 0.25:
            print("[Lucky Coin] Dodged damage! 0 HP lost.")
        else:
            player["hp"] -= 1
            if player["hp"] <= 0:
                print(f"\nYou ran out of HP! The secret number was {num}.")
                return False

        if guess < num:
            low = guess + 1
            direction = "low"
        else:
            high = guess - 1
            direction = "high"

        if low == high:
            print(f"\nOnly 1 number left, the answer must be {num}!")
            print(f"You narrowed it down in {tries} {try_w}!")
            handle_floor_win(player, tries, greed_active)
            return True

        close_threshold = 10 if "sixth_sense" in player["talents"] else 5
        diff = abs(guess - num)
        if diff <= close_threshold:
            print(f"So close! Just a bit {direction}, try again ({low}-{high})")
        else:
            print(f"Too {direction}! Try again ({low}-{high})")

    return False


def handle_floor_win(player, tries, greed_active):
    if "vampire" in player["talents"] and tries <= 3:
        player["hp"] = min(player["max_hp"], player["hp"] + 2)
        print("[Bloodlust] Fast clear (<=3 tries)! +2 HP!")
    if greed_active:
        player["hp"] = min(player["max_hp"], player["hp"] + 5)
        print("[Greed Pact] Contract fulfilled! +5 HP!")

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
            "greed_stacks": 0,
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