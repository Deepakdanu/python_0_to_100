import pandas as pd
import os

file = "expense.csv"
cols = ["Item", "Category", "Amount"]

if os.path.exists(file):
    df = pd.read_csv(file)
else:
    df = pd.DataFrame(columns= cols)

while True:
    print("\n---Expense tracker--")

    print("1. add expense")
    print("2. show all")
    print("3.total spent ")
    print("4. By category ")
    print("5.delete list")
    print("6.exit:")

    choice = input("enter a choice:")

    if choice == "1":
        item = input("item:")
        cat = input("catgory:")
        amount = input("amount:")
        df.loc[len(df)] = [item,cat,amount]
        df. to_csv(file, index=False)
        print("added")


    elif choice == "2":
        if df.empty:
            print("no expense added yet:")
        else:
            print(df)

    elif choice == "3":
        total = df["Amount"].sum()
        print("Total amount: Rs",total)

    elif choice == "4":
        by = df.groupby("category")["Amount"]
        print(by.sum().to_frame)

    elif choice == "5":
        if df.empty:
            print("nothing to delete yet")
        else:
            df = df.drop(len(df)-1)
            df.to_csv(file,index=False)
            print("delete the last one :")

    elif choice == 6:
        print("exit:")
        break

    else:
        print("not in the choice:")
    