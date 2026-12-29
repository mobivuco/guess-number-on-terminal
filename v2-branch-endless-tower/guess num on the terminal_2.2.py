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
    {"id": "greed", "name": "Greed Pact", "desc": "Next floor's range is DOUBLED, but clearing it heals 5 HP (overflow raises Max HP)!", "stackable": True},
    {"id": "math_wiz", "name": "Mathematician", "desc": "Reveals if the target is divisible by 3 at floor start.", "stackable": False},
]

TALENT_MAP = {t["id"]: t for t in ALL_TALENTS}

BOSSES = [
    {
        "id": "mist",
        "name": "Mist Weaver",
        "desc": "Blocks all 'So close!' proximity hints on this floor.",
    },
    {
        "id": "crusher",
        "name": "Abyssal Crusher",
        "desc": "Every wrong guess deals 2 HP damage instead of 1!",
    },
    {
        "id": "phantom",
        "name": "Phantom Trickster",
        "desc": "Every 2 wrong guesses, the secret number shifts by ±1~3 within range!",
    },
]


def show_active_talents(player):
    print("\n" + "~" * 45)
    print("YOUR ACTIVE TALENTS:")
    if not player["talents"]:
        print("  (None yet - clear a floor to unlock talents!)")
    else:
        seen = []
        for tid in player["talents"]:
            if tid not in seen:
                seen.append(tid)
                count = player["talents"].count(tid)
                t_info = TALENT_MAP[tid]
                stack_str = f" x{count}" if count > 1 else ""
                print(f"  • [{t_info['name']}{stack_str}]: {t_info['desc']}")
    print("~" * 45)


def choose_talent(player):
    available = [
        t for t in ALL_TALENTS
        if t["stackable"] or t["id"] not in player["talents"]
    ]
    if not available:
        print("\n✨ You have unlocked all unique talents! +2 HP bonus instead")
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
        print("Invalid choice! Please enter 1, 2, or 3")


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

    boss = random.choice(BOSSES) if floor % 5 == 0 else None

    greed_active = False
    if player["greed_stacks"] > 0:
        high *= 2
        greed_active = True
        player["greed_stacks"] -= 1

    num = random.randint(low, high)
    tries = 0
    wrong_guesses = 0
    shield_used = False

    print("\n" + ("=" * 45 if boss else "-" * 45))
    if boss:
        print(f"BOSS FLOOR {floor}: [{boss['name'].upper()}]")
        print(f"BOSS CURSE: {boss['desc']}")
    print(f"FLOOR {floor} | HP: {player['hp']}/{player['max_hp']} | Talents: {len(player['talents'])}")

    if greed_active:
        print("[Greed Pact Active] Range doubled! Clear this floor for +5 HP!")

    shrink_count = player["talents"].count("shrink")
    if shrink_count > 0:
        old_low, old_high = low, high
        for _ in range(shrink_count):
            cut = max(1, int((high - low) * 0.1))
            low = min(num, low + cut)
            high = max(num, high - cut)
        print(f"[Precision Blast] Range narrowed from ({old_low}-{old_high}) to ({low}-{high})!")

    if "parity" in player["talents"]:
        parity_str = "EVEN" if num % 2 == 0 else "ODD"
        print(f"[Parity Radar] The secret number is {parity_str}")

    if "math_wiz" in player["talents"]:
        div3_str = "IS" if num % 3 == 0 else "is NOT"
        print(f"[Mathematician] The number {div3_str} divisible by 3")

    print("=" * 45 if boss else "-" * 45)

    while player["hp"] > 0:
        raw_input = input(f"[HP: {player['hp']}] Guess ({low}-{high}) ['t' for talents]: ").strip().lower()

        if raw_input in ("t", "talents"):
            show_active_talents(player)
            continue

        try:
            guess = int(raw_input)
        except ValueError:
            print("Invalid input. Please enter a valid number (or 't' for talents)")
            continue

        if guess < low or guess > high:
            print(f"Out of range! Enter a number between {low} and {high}")
            continue

        tries += 1
        player["total_guesses"] += 1
        try_w = "try" if tries == 1 else "tries"

        if guess == num:
            print(f"\nYes, it is {num}! Cleared Floor {floor} in {tries} {try_w}!")
            handle_floor_win(player, tries, greed_active, boss)
            return True

        wrong_guesses += 1
        dmg = 2 if (boss and boss["id"] == "crusher") else 1

        if "shield" in player["talents"] and not shield_used:
            shield_used = True
            print("[Time Hourglass] First mistake protected! 0 HP lost")
        elif "lucky_coin" in player["talents"] and random.random() < 0.25:
            print("[Lucky Coin] Dodged damage! 0 HP lost.")
        else:
            player["hp"] -= dmg
            if dmg > 1:
                print(f"[Abyssal Crusher] Heavy blow! You lost {dmg} HP!")
            if player["hp"] <= 0:
                print(f"\nYou ran out of HP! The secret number was {num}")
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
            handle_floor_win(player, tries, greed_active, boss)
            return True

        if boss and boss["id"] == "phantom" and wrong_guesses % 2 == 0:
            shift = random.choice([-3, -2, -1, 1, 2, 3])
            new_num = max(low, min(high, num + shift))
            if new_num != num:
                num = new_num
                print("[Phantom Trickster] The boss shifted the secret number slightly within the remaining range!")

        if boss and boss["id"] == "mist":
            print(f"[Mist Weaver] Too {direction}! (Proximity radar jammed) Try again ({low}-{high})")
        else:
            close_threshold = 10 if "sixth_sense" in player["talents"] else 5
            diff = abs(guess - num)
            if diff <= close_threshold:
                print(f"So close! Just a bit {direction}, try again ({low}-{high})")
            else:
                print(f"Too {direction}! Try again ({low}-{high})")

    return False


def handle_floor_win(player, tries, greed_active, boss):
    if "vampire" in player["talents"] and tries <= 3:
        player["hp"] = min(player["max_hp"], player["hp"] + 2)
        print("[Bloodlust] Fast clear (<=3 tries)! +2 HP!")

    if greed_active:
        if player["hp"] + 5 > player["max_hp"]:
            player["max_hp"] += 1
            player["hp"] = player["max_hp"]
            print("[Greed Pact] Contract fulfilled! Full HP +1 Max HP!")
        else:
            player["hp"] += 5
            print("[Greed Pact] Contract fulfilled! +5 HP!")

    if boss:
        player["bosses_slain"] += 1
        if player["hp"] + 3 > player["max_hp"]:
            player["max_hp"] += 1
            player["hp"] = player["max_hp"]
            print(f"[BOSS SLAIN: {boss['name']}] Bounty claimed! Full HP +1 Max HP!")
        else:
            player["hp"] += 3
            print(f"[BOSS SLAIN: {boss['name']}] Bounty claimed! +3 HP!")


def print_run_summary(floor, player):
    print("\n" + "=" * 45)
    print("=" * 45)
    print(f"  • Floor Reached : Floor {floor}")
    print(f"  • Bosses Slain  : {player['bosses_slain']}")
    print(f"  • Total Guesses : {player['total_guesses']}")
    print(f"  • Final Max HP  : {player['max_hp']}")
    print(f"  • Talents Built : {len(player['talents'])}")
    show_active_talents(player)


def main():
    best_floor = 0
    while True:
        print("\n" + "=" * 45)
        print(f"Session Best Floor: {best_floor}")
        print("=" * 45)

        player = {
            "hp": 10,
            "max_hp": 10,
            "talents": [],
            "greed_stacks": 0,
            "total_guesses": 0,
            "bosses_slain": 0,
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
                print_run_summary(floor, player)
                break

        play_again = input("\nWould you like to climb the tower again? (yes/no): ").strip().lower()
        if play_again not in ("yes", "y"):
            print("Thanks for playing! Goodbye!")
            break


if __name__ == "__main__":
    main()