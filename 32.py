tasks = []

while True:
    print("\nTO DO List")
    print("1. Add task")
    print("2. View tasks")
    print("3. Remove task")
    print("4. Exit")

    choice = input("choose the no!!: ")

    if choice == "1":
        new_task = input("enter a task: ")
        tasks.append(new_task)
        print("!!task add!!")

    elif choice == "2":
        print("\n Your task")
        for i , task in enumerate(tasks, start=1):
            print(f"{i}. {task}")

    elif choice == "3":
        task_remove = input("enter task to remove:")
        if task_remove in tasks:
            tasks.remove(task_remove)
            print("it removed")
        else:
            print("task is not found:")

    elif choice == "4":
        print("ho gya ab ")
        break 
    else:
        print("worng choice")