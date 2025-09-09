class Student:
    count = 0
    total_cgpa = 0


    def __init__(self, name, cgpa):
        self.name = name
        self.cgpa = cgpa
        Student.count +=1
        Student.total_cgpa += cgpa

 #instance method
    def get_info(self):
        return f"{self.name} = {self.cgpa}"


    @classmethod
    def get_count(cls):
        return f"Total no of students: {cls.count}"

    @classmethod
    def get_total_cgpa(cls):
        if cls.count == 0:
            return 0
        else:
            return f"Average Cgpa:{cls.total_cgpa/cls.count: .2f}"

student1 = Student("Israel", 4.56)
student2 = Student("Lege", 3.37)
student3 = Student("Toby", 3.86)

print(Student.get_count())
print(Student.get_total_cgpa())