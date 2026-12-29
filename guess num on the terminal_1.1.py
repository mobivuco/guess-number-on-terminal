import random

num = random.randint(1, 100)
tries = 0

while True:
    guess = int(input("guess 1~100 number: "))
    tries += 1
    diff = abs(guess - num)

    if guess == num:
        print(f"Yes, it is {num}!")
        print(f"You guessed it in {tries} tries!")
        break
    elif diff <= 5:
        hint = "a bit low" if guess < num else "a bit high"
        print(f"So close! Just {hint}, guess again")
    elif guess < num:
        print("This number is too low, guess again")
    else:
        print("This number is too high, guess again")
