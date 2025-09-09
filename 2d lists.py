fruits =     ["apple", "banana", "cherry", "coconut"]
vegetables = ["celery", "Carrots", "Potatoes"]
meats =      ["Chicken", "Hotdog", "fish", "Turkey"]


groceries = [fruits, vegetables, meats]

for collection in groceries:
    for food in collection:
        print(food, end="")
    print()

print(groceries[2][2])



num_pad = ((1,2,3),
           (4,5,6),
           (7,8,9),
           ("*", 0, "#")
           )

for row in num_pad:
    for num in row:
        print(num, end = " ")
    print()