while True:
    print("\n1. Add a note")
    print("2. Read a note")
    print("3. Quit")
    choice = input("Choose an option from (1/2/3): ")
    if choice == "1":
        note = input("Enter your note: ")
        with open("notes.txt", "a") as f:
            f.write(note + "\n")
    elif choice == "2":
        try:
            with open("notes.txt", "r") as f:
                content = f.read()
                print(content)
        except FileNotFoundError:
            print("No notes found. Crate one by choosing option choice 1")
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please choose 1, 2, or 3.")
