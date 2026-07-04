# a. Create a class named Student. Attributes:-	Name, Matric Number, Department, Level, CGPA 
# Methods:-	display_information(), calculate_class()
 
class Student:
    def __init__(self, name, matric_no, department, level, cgpa):
        self.name = name
        self.matric_no = matric_no
        self.department = department
        self.level = level
        self.cgpa = cgpa

    def calculate_class(self):
        if 4.50 <= self.cgpa <= 5.00:
            return "First Class"
        elif 3.50 <= self.cgpa <= 4.49:
            return "Second Class Upper"
        elif 2.40 <= self.cgpa <= 3.49:
            return "Second Class Lower"
        elif 1.50 <= self.cgpa <= 2.39:
            return "Third Class"
        else:
            return "Pass"
    
    def display_information(self):
        print(f"Name: {self.name}")
        print(f"Matric Number: {self.matric_no}")
        print(f"Department: {self.department}")
        print(f"Level: {self.level}")
        print(f"CGPA: {self.cgpa}")
        print(f"Class Degree: {self.calculate_class()}")

students = [
    Student("Senghor Juliette", "DSA/2024/1128", "Data Science", 200, 4.76),
    Student("Scott Jonathan", "DSA/2024/1167", "Data Science", 200, 4.39),
    Student("Olajide David", "STA/2024/1108", "Statistics", 100, 3.50),
    Student("Faithful Mike", "GLY/2024/1035", "Geology", 400, 4.01),
    Student("Olaoluwa Olamide", "CYB/2024/1035", "Cyber Security", 400, 2.98)
]

for Student in students:
    Student.display_information()