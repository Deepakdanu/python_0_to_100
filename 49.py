num = int(input("ente a no."))

flag = False

if num == 1:
    print(f"{num} ,is not prime")

elif num > 1:
    for i in range(2, num):
        if (num % i )== 0 :
            flag = True

            break
if flag:
    print(f"{num}, is not prime ")

else:
    print(f"{num}, is prime")