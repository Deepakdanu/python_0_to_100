import os
from PIL import Image

path = "photo.png"

if not os.path.exists(path):
    print(f"Error: '{path}' not found")
    exit(1)

img = Image.open(path)
print("Loaded:", path)

while True:
    print("\n1. Show Image")
    print("2. Image info")
    print("3. Crop")
    print("4. Save")
    print("5. Exit")

    choice = input("Enter a number (1-5): ").strip()

    if choice == "1":
        img.show()

    elif choice == "2":
        print("Format:", img.format)
        print("Size:", img.size)
        print("Mode:", img.mode)

    elif choice == "3":
        try:
            left = int(input("Left: "))
            right = int(input("Right: "))
            top = int(input("Top: "))
            bottom = int(input("Bottom: "))
        except ValueError:
            print("Please enter a valid integer.")
            continue

        w, h = img.size
        if not (0 <= left < right <= w and 0 <= top < bottom <= h):
            print(f"Invalid crop box for image size {w}x{h}.")
            continue

        img = img.crop((left, top, right, bottom))
        print("Cropped to:", img.size)

    elif choice == "4":
        save_path = input("Save as (e.g., output.jpg): ").strip()
        save_dir = os.path.dirname(save_path)

        if save_dir and not os.path.exists(save_dir):
            print(f"Directory '{save_dir}' does not exist.")
            continue

        lower_path = save_path.lower()
        is_jpg = lower_path.endswith(".jpg") or lower_path.endswith(".jpeg")
        img_to_save = img

        try:
            if img.mode in ("RGBA", "P") and is_jpg:
                img_to_save = img.convert("RGB")
            img_to_save.save(save_path)
            print("Saved to:", save_path)
        except Exception as e:
            print(f"Failed to save: {e}")

    elif choice == "5":
        print("Exiting...")
        break

    else:
        print("Invalid choice. Please enter 1-5.")
