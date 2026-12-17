from PIL import Image , ImageFilter

name = input("IMAGE Name (eg. photo.jgp):")

img = Image.openn(name)

while True:
    print("\n--PhotoEditior--")
    print("1.  Black and white :")
    print("2. Blur: ")
    print("3. Rotate")
    print("4. small size:" )
    print("5 . sketch")
    print("6. exit ")

    choice = input("enter a choose: ")

    if choice == "1":
        new = img.convert("L")

    elif choice == "2":
        blur = ImageFilter.GaussianBlur(5)
        new = img.filter(blur)

    elif choice == "3":
        new = img.rotate(90, expand = True)

    elif choice == "4":
        w,h = img.size
        new = img.resize(w//2,h//2)

    elif choice == "5":
        new = img.filter(ImageFilter.CONTOUR)

    elif choice == "6":
        print("exit:")
    else:
        print("invaild choice:")

    continue
