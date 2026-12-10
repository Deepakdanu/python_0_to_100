import random
import string

while True:
    print("\n1. Generate 2. check 3. exit ")
    choice = input("choose 1-3 : ")

    if choice == "1":
        size = int(input("lenght"))


        char = string.ascii_letters
        char = char + string.digits
        chat = char + string.punctuation

        password ="" 

        for i in range(size):
            letter = random.choice(char)

            password = password + letter

        print("password",password)

    elif choice == "2":
        password = input("enter a password:")

        score = 0 

        if len(password)>=8:
            score = score+1
            break
        for ch in password:
            if ch in string.digits:
                score = score+1
                break
        for ch in password:
            if ch in string.ascii_uppercase:
                score = score+1
                break

        for ch in password:
            if ch in string.punctuation:
                score = score+1
                break

            print("score",score,"/4")

            if score == 4:
                print("strong")

            elif score == 3 :
                print("weak")

            else:
                score == 2
                print("week")


    elif choice == "3":
        print("ok its done")
        break
    else:
        print("invild choice ")

