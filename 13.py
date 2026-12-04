import random
items = [ "rock" , "paper" , "scissor"  ]

computer = random.choice(items)
user = input ("rock parper and scissor")
print("compurter choose",computer)

if user== computer:
    print("tie")
elif user=="rock" and computer== "scissor":
    print("user win ")
elif user=="paper" and computer== "scissor":
    print("computer win ")
elif user=="scissor" and computer== "paper":
    print("user win ")
else:
    print("computer wins")



