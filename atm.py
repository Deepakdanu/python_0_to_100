account = {
    "name": "Deepak",
    "balance": 60000,  
    "pin": "07072004",
    "type": "personal"
}

print("=== MY ATM ===")
pin = input("Enter your PIN: ")

if pin == account["pin"]:
    while True:
        print("\n*** ATM MENU ***")
        print("1. Check balance")
        print("2. Deposit money")
        print("3. Withdraw money")
        print("4. Account details")
        print("5. Exit")
        
        choice = input("Enter your choice: ")
        
        if choice == "1":
            print("Your balance is:", account["balance"])
            
        elif choice == "2":
            amount = int(input("Enter your amount: ")) 
            if amount > 0:
                account["balance"] = account["balance"] + amount
                print("Amount deposited successfully.")
                print("New balance:", account["balance"])
            else:
                print("Invalid amount.")
                
        elif choice == "3":
            amount = int(input("Enter your amount: "))  
            if amount <= 0:
                print("Invalid amount.")
            elif amount > account["balance"]:
                print("Insufficient balance.")
            else:
                account["balance"] = account["balance"] - amount
                print("Collect your cash.")
                print("New balance:", account["balance"])
                
        elif choice == "4":
            print("\nAccount Name:", account["name"])
            print("Account Balance:", account["balance"])
            print("Account Type:", account["type"])
            
        elif choice == "5":
            print("Thank you!")
            break
            
        else:
            print("Invalid choice.")
else:
    print("Wrong PIN.")
    print("Access denied.")
