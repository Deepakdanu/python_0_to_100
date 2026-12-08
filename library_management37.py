books = []

while True:
    print("\n1. Add  2. View  3. Issue  4. Return  5. Exit")
    choice = input("Choose: ").strip()

    if choice == "1":
        title = input("Book name: ").strip()
        author = input("Name of author: ").strip()
        books.append([title, author, True])
        print("Book added!")

    elif choice == "2":
        if len(books) == 0:
            print("No books added.")
        else:
            for i, book in enumerate(books, start=1):
                status = "Available" if book[2] else "Issued"
                print(f"{i}. {book[0]} by {book[1]} - {status}")

    elif choice == "3" or choice == "4":
        title = input("Title: ").strip()
        found = False

        for book in books:
            if book[0].lower() == title.lower():
                found = True
                if choice == "3":
                    if book[2]:
                        book[2] = False
                        print("Book issued!")
                    else:
                        print("Book is already issued.")
                elif choice == "4":
                    if not book[2]:
                        book[2] = True
                        print("Book returned!")
                    else:
                        print("Book is already available.")
                break

        if not found:
            print("Book not found.")

    elif choice == "5":
        print("Bye!")
        break

    else:
        print("Invalid choice.")
