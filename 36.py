from PIL import Image

import os
path = "photo.png"


if not os.path.exists(path):
    print(f"Error :'{path}' not found")
    exit(1)
img = Image.open(path)
print("loaded",path)


while True:
    print("\n1. Show Image")
    print("2. image info")
    print("3. crop")
    print("4. save")
    print("5. exit")

    choice = input("enter a no 1-5: ") .strip()

    if choice == "1":
        img.show()

    elif choice=="2":
        print("formet:" ,img.formet)
        print("size:", img.size)
        print("mode:", img.mode)

    elif choice =="3":
        try:
            left = int(input("Left:"))
            right =int(input("right:"))
            top = int(input("top:"))
            bottom = int(input("bottom:"))
        except ValueError:
            print("plase enter a vaild interger:")
            continue

        w,h = img.size
        if not(0<=left<right<=w and 0<=top<bottom<=h):
            print(f" invaild crop box for iamge size {w}x{h}.")
            continue

        img = img.crop((left,top,right,bottom))
        print("cropped to ", img.size) 

    elif choice =="4":
        save_path = input("save as crop iamge(e.g output.jpg):").strip()
        