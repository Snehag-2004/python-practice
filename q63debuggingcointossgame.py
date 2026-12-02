
import random

guess = input("Predict heads or tails: ").lower()

toss = random.choice(["heads", "tails"])

breakpoint()

if guess == toss:
    result = "You Win!"
else:
    result = "You Lose!"

print("Your Guess:", guess)
print("Coin Toss:", toss)
print("Result:", result)
