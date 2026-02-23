import random
w = ["Universe","Galaxy","Solar System","Multiverse","Parallel","Alien"]

w = random.choice(w)
letters = list(w)
random.shuffle(letters)
scrambled = "".join(letters)

print("Guess the word:", scrambled)
guess = input("Your answer: ")

if guess == w:
    print("Correct")
else:
    print("Wrong")
    print("Right word is:", w)    