import random

low = 1
high = 100
option = ("rock", "paper", "scissor")
cards = ["2", "3", "4", "5", "6", "7", "8", "9","J", "Q", "K", "A"]


#number = random.randint(low,high)
#number= random.random()
option =random.choice(option)
random.shuffle(cards)
print(cards)
print(option)