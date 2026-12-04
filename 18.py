balnace = 50000
amount = int(input("enter a amount: "))
if balnace >= amount:
    balnace -= amount
    print("withdarw done")


    print("the amount is: ",balnace)
else:
    print("not done")