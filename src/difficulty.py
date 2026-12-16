def choose_difficulty():
    print("\n1. Easy")
    print("2. Medium")
    print("3. Hard")

    choice = input("Choose difficulty: ")

    if choice == "1":
        return 50, 10, "Easy", 1
    if choice == "2":
        return 100, 7, "Medium", 2
    if choice == "3":
        return 200, 5, "Hard", 3

    print("Invalid choice!")
    return None