import time 

second = int(input("enter seconds!! :"))

while second>=0:
    min ,secs = divmod(second,60)
    print(f"\r{min:02d}:{secs:02d}",end="")
    time.sleep(1)
    second-=1

print("\n time done")