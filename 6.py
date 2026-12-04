a = int(input("enter a no1:"))
b = int(input("enter a no2:"))
c = int(input("enter a no3:"))
d = int(input("enter a no4:"))

if(a>b and a>c and a>d):
    print("Greatest number is a:",a)
elif(b>a and b>c and b>d):
    print("Greatest number is b:",b)
elif(c>b and c>a and c>d):
    print("Greatest number is c:",c)
elif(d>b and d>c and d>a):
    print("Greatest number is d:",d)
