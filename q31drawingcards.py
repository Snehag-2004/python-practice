
from collections import Counter

cards = ["AH", "10D", "KC", "QS", "2H", "JD", "7C", "KH"]

total = len(cards)

ace = 0
face = 0
red = 0
black = 0

for card in cards:
    rank = card[:-1]
    suit = card[-1]

    if rank == "A":
        ace += 1

    if rank in ["J", "Q", "K"]:
        face += 1

    if suit in ["H", "D"]:
        red += 1
    else:
        black += 1

print("P(Ace) =", ace / total)
print("P(Face) =", face / total)
print("P(Red) =", red / total)

categories = {
    "Ace": ace,
    "Face": face,
    "Red": red
}

most_frequent = max(categories, key=categories.get)

print("Most Frequent Category:", most_frequent)
print("P(Black) =", black / total)
