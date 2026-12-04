import pyjokes

joke = pyjokes.get_joke()
print("Joke of the moment:")
print(joke)

print("\nHere are a few more:")
count = 1
while count <= 5:
    print(str(count) + ". " + pyjokes.get_joke())
    count = count + 1

print()
print("Bonus chuck joke:")
print(pyjokes.get_joke(category="chuck"))
