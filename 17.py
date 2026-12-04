import random
username =input("enter a name:")
vibes =["its", "yours", "why_not"]


for i in range(3):
    print(username+random.choice(vibes)+str(random.randint(3,13)))