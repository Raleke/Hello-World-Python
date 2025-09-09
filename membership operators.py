word = "APPLE"


letter = input("Guess a letter in the secret word:")

if letter not in word:
    print(f"{letter} is not in the word")
else:
    print(f"{letter} is in the word")



students = {"sponge", "bob", "patrick"}

student = input("Enter the student's name :")

if student in students:
    print(f"{student} name is found in the dictionary")
else:
    print(f"{student} is not in the dictionary")



grades = {
    "sandy": "A+",
    "osinachi": "A-",
    "pato": "B+",
    "Beto": "C"
}

student = input("Enter the student's name :")

if student in grades:
    print(f"{student} grade is {grades[student]}")
else:
    print(f"{student} was not found in the dictionary")



email = "nnajioformiracle247@gmail.com"

if "@" in email and "." in email:
    print("valid email")
else:
    print("invalid email")