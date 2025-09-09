username= input("Enter a username:")

if len(username) >12:
    print("Your username is too long")
elif not username.find(" ")== -1:
    print("Username cannot contain spaces")
elif not username.isalpha():
    print("Username cannot contain numbers")
else:
    print(f"Welcome {username}")

