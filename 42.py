import qrcode
 
while True:
    print("---qr makaer---")

    print("\n1. link the text:")
    print("2. contect card:  ")
    print("3. wifi :")
    print("4.exit:")
    choice = input("choose: ")

    if choice == "1":
        text = input("enter your text: file : ")
        file = input("file name:")
        img = qrcode.make(text)
        img.save(file + ".png")

        print("savee:", file + "png")

    elif choice == "2":
        first = input("enter a first name:")
        last =  input("ente a last name: ")
        phone = input("enter a phone no.:")
        email = input("enter a mail address:")

        full = first + " " + last
        card = ["Begin:Vcard", "version:3.0"]
        card.append("N:"+ last + ";"+ first)
        card.append("FN"+ full)
        card.append("te"+phone)
        card.append("email"+ email)
        card.append("End:VCard")
        vcard = "\n".join(card)


        img = qrcode.make(vcard)
        img.save("contect card_qr.png")
        print("saved: contact_qr.png")

    elif choice == 3:
        ssid = input("wifi name:")
        pas = input("enter your pssowrd:")


        wifi = "WIFI:T:WPA;S"+ ssid
        wifi =  wifi + ";P:"+ pas +";"


        img = qrcode.make(wifi)
        img.save("wifi_qr.png")
        print("seved:")


    elif choice == "4":
        print( "exit ")
        break

    else:
        print("invaild choice")