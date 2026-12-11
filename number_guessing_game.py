
import random


# Difficulty settings: (Name, Maximum Number, Maximum Attempts)
DIFFICULTY_LEVELS = {
    "1": ("Easy", 10, 4),
    "2": ("Medium", 20, 5),
    "3": ("Hard", 50, 6)
}


def choose_difficulty():
    """Allow the player to select a difficulty level."""

    print("\nChoose Difficulty Level:")
    print("1. Easy   (1 - 10)")
    print("2. Medium (1 - 20)")
    print("3. Hard   (1 - 50)")

    while True:
        choice = input("\nEnter your choice (1/2/3): ").strip()

        if choice in DIFFICULTY_LEVELS:
            return DIFFICULTY_LEVELS[choice]

        print("Invalid choice! Please select 1, 2, or 3.")


def get_valid_guess(max_number, attempt, max_attempts):
    """Get and validate the player's guess."""

    while True:
        user_input = input(
            f"\nAttempt {attempt}/{max_attempts} - Enter your guess: "
        ).strip()

        try:
            guess = int(user_input)

        except ValueError:
            print("Invalid input! Please enter a whole number.")
            continue

        if guess < 1 or guess > max_number:
            print(f"Please enter a number between 1 and {max_number}.")
            continue

        return guess


def play_game(round_number):
    """Run one round of the number guessing game."""

    print("\n" + "=" * 50)
    print(f"🎯 NUMBER GUESSING GAME - ROUND {round_number}")
    print("=" * 50)

    difficulty, max_number, max_attempts = choose_difficulty()

    secret_number = random.randint(1, max_number)

    print("\n" + "-" * 50)
    print(f"Difficulty Level : {difficulty}")
    print(f"Number Range     : 1 - {max_number}")
    print(f"Maximum Attempts : {max_attempts}")
    print("-" * 50)

    print("\nI have selected a secret number.")
    print("Can you guess it correctly?")

    for attempt in range(1, max_attempts + 1):

        guess = get_valid_guess(max_number, attempt, max_attempts)

        if guess == secret_number:

            points_earned = (max_attempts - attempt + 1) * 10

            print("\n🎉 CONGRATULATIONS! YOU WON!")
            print(f"Correct Number     : {secret_number}")
            print(f"Attempts Used      : {attempt}")
            print(f"Points Earned      : {points_earned}")

            return points_earned

        elif guess < secret_number:
            print("📉 Too Low! Try a higher number.")

        else:
            print("📈 Too High! Try a lower number.")

        remaining_attempts = max_attempts - attempt

        if remaining_attempts > 0:
            print(f"Remaining Attempts : {remaining_attempts}")

    print("\n😢 GAME OVER!")
    print(f"The correct number was: {secret_number}")
    print("Points Earned: 0")

    return 0


def play_again():
    """Ask whether the player wants another round."""

    while True:
        choice = input("\nWould you like to play again? (y/n): ")
        choice = choice.strip().lower()

        if choice in ("y", "yes"):
            return True

        elif choice in ("n", "no"):
            return False

        else:
            print("Invalid choice! Please enter y or n.")


def main():
    """Main function with cumulative scoring."""

    total_score = 0
    rounds_played = 0

    print("\n" + "*" * 50)
    print("🏆 WELCOME TO THE NUMBER GUESSING CHALLENGE!")
    print("*" * 50)

    while True:

        rounds_played += 1

        round_score = play_game(rounds_played)

        # Add the current round's points to the total score
        total_score += round_score

        print("\n" + "-" * 50)
        print(f"Round Score       : {round_score}")
        print(f"Total Score       : {total_score}")
        print(f"Rounds Played     : {rounds_played}")
        print("-" * 50)

        if not play_again():
            break

    print("\n" + "=" * 50)
    print("🏆 FINAL GAME SUMMARY")
    print("=" * 50)
    print(f"Total Rounds Played : {rounds_played}")
    print(f"Final Total Score   : {total_score}")
    print("=" * 50)

    print("\nThank you for playing! See you again! 👋")


if __name__ == "__main__":
    main()
