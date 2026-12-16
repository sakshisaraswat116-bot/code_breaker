import random

def leaderboard():
    print("\n----- LEADERBOARD -----")
    try:
        with open("scores.txt", "r") as file:
            scores = file.readlines()

        scores.sort(key=lambda x: int(x.split(",")[2]), reverse=True)

        for i, entry in enumerate(scores[:10], 1):
            name, level, score = entry.strip().split(",")
            print(f"{i}. {name} | {level} | Score: {score}")

    except FileNotFoundError:
        print("No high scores yet!")


def play_game():
    name = input("Enter your name: ")

    print("\n1. Easy")
    print("2. Medium")
    print("3. Hard")

    choice = input("Choose difficulty: ")

    if choice == "1":
        limit = 50
        attempts = 10
        level = "Easy"
        multiplier = 1

    elif choice == "2":
        limit = 100
        attempts = 7
        level = "Medium"
        multiplier = 2

    elif choice == "3":
        limit = 200
        attempts = 5
        level = "Hard"
        multiplier = 3

    else:
        print("Invalid choice!")
        return

    number = random.randint(1, limit)

    print(f"\nGuess a number between 1 and {limit}")
    print(f"You have {attempts} attempts!")

    for i in range(1, attempts + 1):

        while True:
            try:
                guess = int(input(f"\nAttempt {i}: "))

                if 1 <= guess <= limit:
                    break

                print("Number is out of range!")

            except ValueError:
                print("Enter a valid integer!")

        if guess == number:
            score = (attempts - i + 1) * 10 * multiplier

            print("Congratulations! You cracked the code!")
            print("Your score:", score)

            with open("scores.txt", "a") as file:
                file.write(f"{name},{level},{score}\n")

            return

        elif guess > number:
            print("Too High!")

        else:
            print("Too Low!")

        print("Remaining attempts:", attempts - i)

    print("\nGame Over!")
    print("The correct number was:", number)


while True:
    print("\n===== CODEBREAKER =====")
    print("1. Play Game")
    print("2. View Leaderboard")
    print("3. Exit")

    option = input("Enter your choice: ")

    if option == "1":
        play_game()

    elif option == "2":
        leaderboard()

    elif option == "3":
        print("Thanks for playing!")
        break

    else:
        print("Invalid choice!")