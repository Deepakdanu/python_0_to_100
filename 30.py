contacts = []

while True:
    print("1. add contacts")
    print("2. view contacts")
    print("3. search contacts")
    print("4. delete contacts")
    print("5. exit")

    choice = int(input("enter your choice: "))

    if choice == 1:
        name = input("your name: ")
        number = int(input("your no.: "))
        contact = {"name": name, "number": number}
        contacts.append(contact)
        print("contacts saved!!")

    elif choice == 2:
        if len(contacts) == 0:
            print("no contacts yet")
        else:
            for i in range(len(contacts)):
                print(i + 1, contacts[i]["name"], contacts[i]["number"])

    elif choice == 3:
        search_name = input("enter name to search: ")
        found = False
        for c in contacts:
            if c["name"].lower() == search_name.lower():
                print(c["name"], "-", c["number"])
                found = True
        if not found:
            print("contact not found!!")

    elif choice == 4:
        num = int(input("enter no.(position) to delete!! "))
        if 0 < num <= len(contacts):
            removed = contacts.pop(num - 1)
            print("deleted", removed["name"])
        else:
            print("invalid selection!!")

    elif choice == 5:
        print("goodbye")
        break

    else:
        print("Invalid choice, try again!!")
