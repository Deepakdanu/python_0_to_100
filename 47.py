import json
import os
from datetime import date, timedelta

FILE = "habits.json"
habits = {}

if os.path.exists(FILE):
    try:
        with open(FILE, "r") as f:
            habits = json.load(f)
            print(f"Loaded {len(habits)} habit(s).")
    except (json.JSONDecodeError, OSError):
        print("Bad save file. Starting fresh.")


def save():
    try:
        with open(FILE, "w") as f:
            json.dump(habits, f, indent=4)
    except OSError as e:
        print(f"Failed to save: {e}")


def ask(text):
    return input(text).strip().title()


def get_streak(dates):
    done = set(dates)
    day = date.today()
    if day.isoformat() not in done:
        day -= timedelta(days=1)

    streak = 0
    while day.isoformat() in done:
        streak += 1
        day -= timedelta(days=1)
    return streak


def show_habit(name):
    today = date.today().isoformat()
    dates = habits[name]
    status = "Done" if today in dates else "Pending"
    streak = get_streak(dates)
    total = len(dates)
    print(f"{name:<15} {status:<8} Streak: {streak:<3} Total: {total}")


while True:
    print("\n1. Add habit")
    print("2. Mark done today")
    print("3. View habits")
    print("4. Delete habit")
    print("5. Exit")

    choice = input("Enter a choice: ").strip()
    today = date.today().isoformat()

    if choice == "1":
        name = ask("Enter your habit: ")
        if name == "":
            print("Name cannot be empty.")
        elif name in habits:
            print("Habit already exists.")
        else:
            habits[name] = []
            save()
            print(f"Habit '{name}' added.")

    elif choice == "2":
        name = ask("Habit name: ")
        if name not in habits:
            print("Habit not found.")
        elif today in habits[name]:
            print("Already marked.")
        else:
            habits[name].append(today)
            save()
            streak = get_streak(habits[name])
            print("Great job!")
            print(f"Streak: {streak} day(s)")

    elif choice == "3":
        if len(habits) == 0:
            print("No habits yet!")
        else:
            print(f"\nToday: {today}")
            print("-" * 40)
            for name in habits:
                show_habit(name)

    elif choice == "4":
        name = ask("Delete habit: ")
        if name in habits:
            sure = input(f"Delete '{name}' (y/n): ").strip().lower()
            if sure == "y":
                del habits[name]
                save()
                print("Deleted.")
            else:
                print("Cancelled.")
        else:
            print("Habit not found.")

    elif choice == "5":
        print("Keep going!")
        break

    else:
        print("Invalid choice.")
