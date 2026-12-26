nterm = int(input("how many terms: "))

n1 , n2 = 0, 1 
count = 0 


if nterm <= 0 :
    print("pls enter a positive integers ")

elif nterm == 1:
    print("fibbonacci sequence upto ", nterm,":")
    print(n1)

else:
    print("fibbonacci sequence:")
    while count < nterm:
        print(n1)
        nth = n1 + n2 
        n1 = n2
        n2 = nth
        count += 1
