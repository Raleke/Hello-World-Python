response = input("Would you like food? (Y/N):")

if response == "Y":
        print("Have some food")
else:
        print("No food for you!")

        age = int(input("How old are you?:"))

        if age >= 100:
            print("Old niggas can't Sign Up!")
        elif age >= 18:
            print("You are now eligible")
        elif age < 0:
            print("You haven't been born yet!")
        else:
            print("You must be 18+ to sign up")


name = input("Enter your name:")
if name == "":
                print("You did not type in your name!")
else:
                print(f"Hello{name}!")


for_sale = False

if for_sale :
    print("This item is for sale ")
else:
    print("Item is not for sale ")



