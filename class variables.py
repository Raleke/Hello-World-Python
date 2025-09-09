class Student:

    class_year = 2025 #class variable
    num_students = 0


    def __init__(self, name,age,gender):
         self.name = name
         self.age = age
         self.gender = gender
         Student.num_students += 1

student1 = Student("John",25,"Male")
student2 = Student("Amaka",44,"Female")
student3 = Student("James",22,"Male")
student4 = Student("Cindy",56,"Female")

print(student1.age)
print(student1.gender)
print(student2.age)
print(student2.gender)
print(student2.class_year)
print(student1.name)


print(Student.num_students)

print(f"My graduating class of {Student.class_year} has {Student.num_students} students")
print(student1.name)
print(student2.name)
print(student3.name)
print(student4.name)

#CLASS VARIABLES : OUTSIDE THE CONSTRUCTOR


