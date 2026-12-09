import os

folder = "notes"

if not os.path.exists(folder):
    os.mkdir(folder)

while True:
    print("\n1. New  2. View  3. Add  4. List  5. Delete  6. Exit")
    choice = input("Choose a number (1-6): ")

    if choice == "1":
        name = input("Note name: ")
        print("Type note (type 'save' on a new line to finish):")

        lines = []  # Renamed to 'lines' so it doesn't clash with 'line'
        while True:
            line = input()
            if line == "save":
                break
            lines.append(line)

        path = os.path.join(folder, name + ".txt")
        with open(path, "w") as file:
            file.write("\n".join(lines) + "\n")
        print("Note saved!")

    elif choice == "2":
        name = input("Note name: ")
        path = os.path.join(folder, name + ".txt")

        if os.path.exists(path):
            with open(path, "r") as file:
                print("\n--- " + name + " ---")
                print(file.read())
        else:
            print("Note not found.")

    elif choice == "3":
        name = input("Note name: ")
        path = os.path.join(folder, name + ".txt")

        if os.path.exists(path):
            text = input("Input text to add: ")
            with open(path, "a") as file:
                file.write(text + "\n")
            print("Text added!")
        else:
            print("Note not found.")

    elif choice == "4":
        files = os.listdir(folder)
        if len(files) == 0:
            print("No notes yet.")
        else:  # Unindented out of the 'if' block
            for i in range(len(files)):
                print(i + 1, files[i].replace(".txt", ""))  # Fixed spelling

    elif choice == "5":
        name = input("Note name: ")
        path = os.path.join(folder, name + ".txt")

        if os.path.exists(path):
            os.remove(path)
            print("Note deleted!")
        else:
            print("Note not found.")

    elif choice == "6":
        print("Exiting...")
        break

    else:
        print("Invalid choice.")
