# LCM

def compute_Lcm(x,y):
    if x > y :
        greater = x
    else:
        greater = y

    while True:
        if ((greater % x == 0 ) and (greater % y == 0 )):
            Lcm = greater
            break
        greater+= 1
    return Lcm

num1 = int(input("enter no 1: "))
num2 = int(input("enter no 2: "))

print("Lcm is :",compute_Lcm(num1, num2))

