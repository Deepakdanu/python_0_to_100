import random

lower = "abcdefghijklmnopqrstuvwxyz"
upper ="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
number ="1234567890"
symbol= "{}[].,/_-=+*%$#@!"

all = lower+upper+number+symbol

lenght = 16

password = "".join(random.sample(all,lenght))

print(password)