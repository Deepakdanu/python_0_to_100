#HCF

def comput_hcf(x,y):
    if x>y:
        smaller = y
    else:
        smaller = x 

    for i in range (1, smaller+1):
        if ((x % i == 0 ) and (y % i == 0)):
            hcf = i
        return hcf

num1 = int(input("enter a no1:"))
num2 = int(input("enter a no2:5"))

print("The hcf is :" , comput_hcf(num1,num2))