import random
chars ="!@#$%^&*abcdefghijklmnovwxyz012345678"

password = " "

for i in range(10):
    password+=random.choice(chars)
print("password is : ", password)