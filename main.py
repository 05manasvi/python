from student import Student, MeritStudent, Department
import threading
import time


# Q10: Thread function for report generation
def generate_report(student):
    print("\nGenerating report for", student.name)

    time.sleep(2)

    print("Report generated successfully for", student.name)
    print("Roll Number:", student.roll_no)
    print("Grade:", student.calculate_grade())


# Main program
def main():

    # Q1 and Q2: Create objects and display details
    s1 = Student(101, "Rahul", 85)
    s2 = Student(102, "Priya", 92)

    s1.display_details()
    s2.display_details()

    # Q3: Use getter and setter
    print("\nCurrent marks:", s1.get_marks())

    s1.set_marks(88)
    print("Updated marks:", s1.get_marks())

    # Q4: Calculate grade
    print("Grade of Rahul:", s1.calculate_grade())

    # Q5: Create Department container
    dept = Department("Computer Science")

    dept.add_student(s1)
    dept.add_student(s2)

    dept.display_students()

    # Q6: Exception handling
    try:
        s1.set_marks(150)

    except (ValueError, TypeError) as e:
        print("\nError:", e)

    # Q7: Display admission date
    print("\nAdmission Date:", s1.admission_date)

    # Q8: Import grade.py and use its function
    from grade import calculate_grade

    print("Grade using grade.py:", calculate_grade(95))

    # Q9: Inheritance and method overriding
    merit_student = MeritStudent(103, "Amit", 88)

    print("\nMerit Student Grade:",
          merit_student.calculate_grade())

    # Q10: Multithreading using sleep() and join()
    t1 = threading.Thread(
        target=generate_report,
        args=(s1,)
    )

    t2 = threading.Thread(
        target=generate_report,
        args=(s2,)
    )

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    print("\nAll reports generated successfully.")


if __name__ == "__main__":
    main()
