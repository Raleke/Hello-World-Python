name = input("Enter your name: ")
while name =="":
    print("name is empty")
name = input("Enter your name:")
print(f"Hello{name}")


age = int(input("Enter your age:"))

while age <0:
    print("Age cannot be negative")
age = int(input("Enter your age:"))
print(f"Your age is {age}")


food = input("Enter a food you like (Q to quit):")

while not food == "q":
    print(f"You like{food}")
    food = input("Enter a food you like (Q to quit):")
print("Auf wiedersehen")


number = int(input("enter a number from 1 to 10"))


while number <1 or number >10:
    print(f"{number} is not a valid number")
    number = int(input("enter a number from 1 to 10"))
print(f"Your number is {number}")