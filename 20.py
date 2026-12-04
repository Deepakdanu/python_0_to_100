import qrcode

data = input("enter Text or link:")

img = qrcode.make(data)

img.save("img.png")

img.show()

print("Qrcode")