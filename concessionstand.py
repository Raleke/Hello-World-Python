menu = {"Pizza": 3.00,
        "nachos":1.69,
         "popcorn":2.44,
         "fries":3.29,
        "Chips":4.09,
        "Pretzel":5.40,
        "Soda":6.25,
        "Lemonade": 3.85
        }

cart =[]
total = 0
print("-----------MENU----------")
for key,value in menu.items() :
    print(f"{key:10}: ${value:.2f}")
print("-----------MENU RESULTS----------")

while True :
    food =input("Select an item (q to quit): ").lower()
    if food == "q":
        break
    elif menu.get(food)is not None:
        cart.append(food)
print("---------------YOUR ORDER------------")
for food in cart:
    total = total +menu.get(food)
    print(food, end=" ")
print()

print(f"Total is ${total:.2f}")