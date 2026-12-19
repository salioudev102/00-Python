import math
import random


def play_math_guessing_game(low: int = 1, high: int = 100) -> None:
    secret = random.randint(low, high)
    # Binary search needs at most ceil(log2(range_size)) guesses
    max_attempts = math.ceil(math.log2(high - low + 1))
    attempts = 0

    print(f"Guess the number between {low} and {high}.")
    print(f"Math target: {max_attempts} attempts (binary search ceiling).")

    while attempts < max_attempts:
        raw = input(f"Attempt {attempts + 1}/{max_attempts}: ").strip()
        try:
            guess = int(raw)
        except ValueError:
            print("Enter a valid integer (doesn't count as an attempt).")
            continue

        if not (low <= guess <= high):
            print(f"Stay between {low} and {high} (doesn't count).")
            continue

        attempts += 1
        if guess == secret:
            print(f"Spot on! You got it in {attempts} attempt(s).")
            return

        hint = "Too low" if guess < secret else "Too high"
        distance = abs(secret - guess)
        print(f"{hint} (off by {distance}).")

    print(f"Out of attempts. The number was {secret}.")


if __name__ == "__main__":
    play_math_guessing_game()
