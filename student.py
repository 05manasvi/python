from datetime import datetime
from grade import calculate_grade


# Q1: Student class with constructor
class Student:
    def __init__(self, roll_no, name, marks):
        self.roll_no = roll_no
        self.name = name
        self.set_marks(marks)

        # Q7: Store admission date

        
        self.admission_date = datetime.now()

    # Q3: Getter for marks
    def get_marks(self):
        return self.__marks

    # Q3 and Q6: Setter with exception handling
    def set_marks(self, marks):
        if not isinstance(marks, (int, float)):
            raise TypeError("Marks must be a number")

        if marks < 0 or marks > 100:
            raise ValueError("Marks must be between 0 and 100")

        self.__marks = marks

    # Q4: Calculate grade using a method
    def calculate_grade(self):
        return calculate_grade(self.get_marks())

    # Q2: Display student details
    def display_details(self):
        print("\nStudent Details")
        print("----------------")
        print("Roll Number:", self.roll_no)
        print("Name:", self.name)
        print("Marks:", self.get_marks())
        print("Grade:", self.calculate_grade())
        print("Admission Date:",
              self.admission_date.strftime("%d-%m-%Y %H:%M:%S"))


# Q5: Department container class
class Department:
    def __init__(self, department_name):
        self.department_name = department_name
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display_students(self):
        print("\nDepartment:", self.department_name)
        print("------------------------------")

        for student in self.students:
            student.display_details()


# Q9: Inheritance and method overriding
class MeritStudent(Student):
    def calculate_grade(self):
        marks = self.get_marks()

        if marks >= 85:
            return "A+"
        else:
            return super().calculate_grade()