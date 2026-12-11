import math

while True:
    print("--- Calulater---")

    print("1. squre root: ")
    print("2. Power ")
    print("3.Round down:")
    print("4. Round up: ")
    print("5. Circel area:")

    print("6.exit:")

    choice = input("choose:")

    if choice =="1":
        num = int(input("enter a num"))
        if num<= 0:
            print("no squre root of this no .")

        else:
            print("Ans:",math.sqrt(num))

    elif choice == "2":
        base = int(input("enter number"))
        power = int(input("enter number"))
        ans = math.pow(base,power)

        print("ans",ans)

    elif choice == "3":
        num = float(input("enter a num"))
        print("ans", math.floor(num))


    elif choice == "4":
        num = float(input("enter a num:"))
        print("ans", math.ceil(num))


    elif choice == "5":
        radius = float(input("Enter radius: "))
        if radius < 0:
                print("Radius cannot be negative.")
        else:
                area = math.pi * (radius ** 2)
                print(f"Ans: {area:.2f}")

    elif choice == "6":
         print("bye")
         break
    else:
         print("wrong choice")


