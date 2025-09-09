questions = ("How many elements are in the periodic table?:",
             "Which animal lays the Largest eggs?:",
             "What is the Most abundant gas in Earth's Atmosphere?",
             "How many bones are in the human body?:",
             "Which planet in the solar system is the hottest?:")
options = (("A. 118", "B. 120", "C. 200", "D. 300"),
           ("A.Whale", "B. Crocodile", "C. Elephant", "D. Ostrich"),
           ("A.Hydrogen", "B. Oxygen", "C. Nitrogen", "D.Carbon Dioxide"),
           ("A. 206", "B. 207", "C.208", "D.209"),
           ("A. Mercury", "B. Venus", "C. Earth", "D. Mars") )

answers = ("A","D","C","A","B")
guesses = []
score = 0
question_num = 0


for question in questions:
    print("----------------------")
    print(question)
    for option in options[question_num] :
        print(option)
    guess = input("Enter (A,B,C,D):").upper()
    guesses.append(guess)
    if guess == answers[question_num]:
        score = score +1
        print("Correct!")
    else:
        print("Incorrect!")
        print(f"{answers[question_num]} is the correct answer")
    question_num = question_num +1


print("----------------------")
print("   Results   ")
print("----------------------")

print("answers:", end="")
for answer in answers :
    print(answer, end=" ")
print()

print("guesses:", end="")
for guess in guesses :
    print(guess, end=" ")
print()

score = int(score/len(questions)*100)
print(f"Your score is {score}%")