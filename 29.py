import time

print("TYPING TEST!!")
sentence = "asdfghjkl"
print("\nType this Exactly...")
print(sentence)

input("\nPress enter to start...")
start = time.time()
typed = input("\nStart typing !!\n")
end = time.time()

time_taken = round(end - start, 2)
speed = round(len(sentence) / time_taken, 2)

print("Time taken:", time_taken, "seconds")
print("Typing speed:", speed, "letters/sec")
