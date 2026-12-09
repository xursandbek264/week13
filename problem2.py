import random
players = ["Thanos", "John Wick", "Gandalf", "Pikachu"]
random.shuffle(players)
print(f"Order: {", ".join(players)}")
first=players[0]
dice1=random.randint(1,6)
dice2=random.randint(1,6)
print(f"{first} rolls {dice1} and {dice2}")
print(f"Total:{dice1+dice2}")
if dice1==dice2:
    print("Double! Roll again.")


    