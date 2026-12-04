print("\n=== MINI SHOPING CART")

products = ["rice", "bread", "milk", "wheat"]
price = [25,28,30,40]

cart=[]
total= 0

while True:
    print("\nAvailable product:")
    for i in range(len(products)):
        print(i+1,"-",products[i],"-Rs",price[i])

    print("5.Exit")

    choice =int(input("ENTER PROUCT NO:"))

    if choice >=1 and choice<=4:
        cart.append(products[choice - 1])
        total = total+price[choice-1]
        print(products[choice-1],"add to cart")

    elif choice ==5:
        break
    else:
        print("INVALID CHOICE")

print("==your cart")

if len(cart)==0:
    print("cart is empty")

else:
    for item in cart:
        print("_",item)
    print("Total amount = RS", total)

print("thnak youu")
