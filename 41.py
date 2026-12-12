import pandas as pd
data = {
    "Name" :["deepak", "chirag" , "gyan", "vivek"],
    "Age" : [21, 22, 23, 24],
    "salary": [ 100000, 20503, 256130, 221520],
    "city" :["delhi","bageshwar", "nanital", "indore"]

}

df = pd.DataFrame(data)


while True:
    print("\n ---EMPLOYEE  MANEGER---")
    print("1. show all: ") 
    print("2.search by city: ") 
    print("3. sort by salary: ") 
    print("4. add employee:") 
    print("5.Exit.") 

    choice = input("choose no 1-5:")

    if choice == "1":
        print(df)

    elif choice == "2":
        place = input("enter a city:")
        result = df[df["city"]== place]
        if result.empty:
            print("there is no city found:")
        else:
            print("ths city is ", result)

    elif choice == "3":
        new = df.sort_values("salary")
        print(new [::-1])

    elif choice == "4":
        n = input("Name : ")
        a = input("Age:")
        c = input("city:")
        s = input("salry:")
        df.loc[len(df)] = [n ,a ,c, s ]
        print("emplyoee add ! ")

    elif choice == "5":
        print("bye!: ")

    else:
        print("no. not found ")