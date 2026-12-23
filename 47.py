import json
import os 
from datetime import date , timedelta

FILE = "habits.json"

habits = {}

if os.path.exists(FILE):
    try:
        with open(FILE, "r") as f:
            habits = json.load(f)
        print(f"Loaded {len(habits), habits()}")
    except(json.JSONDecodeError, OSError):
        print("bad save file. staring fresh ")

def save():
    try:
        with open(FILE , "w") as f:
            json.dump(habits, f , indent = 4 )
    except OSError as e:
        print(f"faild to save: {e}")


def ask(text):
    return input(text).strip().title()


def get_streak(dates):
    done = set(dates)
    day = date.today()

    if day.isoformat() not in done:
       day -= timedelta(days=1)

    streak = 0 

    while day .isoformat() in done:
        streak += 1
        day -= timedelta(day = 1 )

    return streak


def show_habit(name):
    today = date.today().isoformat
    dates = habits[name]
    status = "pending"
    if today in dates:
        status = "Done"

    streak = get_streak(dates)
    total = len(dates)
    print(f"{name:<15} {status:<8}" , end =" ")
    print(f"streak: {streak:<3} Total : {total}")


while True:
    print("\n 1.Add habit ")
    print("2. mark done today ")
    print("3. view habits  ")
    print("4. delete habit ")
    print("5. delete ")

    choice = input("enter a choice ").strip()
    today = date.today().isoformat()


    if choice == "1":
        name = ask("enter you habit:")

        if name == "":
            print("name cannot be empty:")
        elif name in habits:
            print("habit alreday exits:")
        else:
            habits[name] = []
            save()
            print(f"Habit '{name}'  added ")

    elif choice == "2":
        name = ask("habit name:")
        if name not in habits:
            print("habbit not found")

        elif today in habits[name]:
            print("alredy marked:")
        else:
            habits[name].append(today)
            save()
            streak = get_streak(habits[name])
            print("great job")
            print(f"Streak: {streak} day(s)")

    elif choice == "3":
        if len(habits)==0:
            print("no habits yet!")

        else:
            print(f"\n today :{ today }")
            print("-"* 40 )
            for name in habits:
                show_habit(name)

    elif choice == "4":
        name = ask("delete habit")

        if name in habits:
            q = f"Delete '{name}' (y/n):"
            sure = input(q). strip().lower()
            if sure == "y":
                del habits[name]
                save()
                print("deleted")

            else:
                print("Cancelled.")
        else:
            print("habits not found")
    elif choice == "5":
        print("keep going")
        break
    else:
        print("invalid choice")



    



    


