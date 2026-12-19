
from dao.studentdao import StudentDAO


class StudentService:

    def __init__(self):
        self.studentdao = StudentDAO()


    # Add Student
    def add_student(self, student):

        if not student.name:
            print("Student name is required!")
            return

        if student.age <= 0:
            print("Invalid age!")
            return

        if not student.phone or len(student.phone) != 10 or not student.phone.isdigit():
            print("Enter a valid 10 digit phone number!")
            return

        self.studentdao.add_student(student)


    # Display All Students
    def display_all_students(self):

        students = self.studentdao.display_all_students()

        if not students:
            print("No students found!")
            return

        print("\n========== STUDENT DETAILS ==========")

        for student in students:

            print("Student ID:", student[0])
            print("Name:", student[1])
            print("Age:", student[2])
            print("Gender:", student[3])
            print("Phone:", student[4])
            print("Address:", student[5])
            print("---------------------------------")


    # Select Student By ID
    def select_student_by_id(self, student_id):

        if student_id <= 0:
            print("Invalid Student ID!")
            return

        student = self.studentdao.select_student_by_id(student_id)

        if student is None:
            print("Student not found!")
        else:
            print("\n========== STUDENT DETAILS ==========")
            print("Student ID:", student[0])
            print("Name:", student[1])
            print("Age:", student[2])
            print("Gender:", student[3])
            print("Phone:", student[4])
            print("Address:", student[5])


    # Update Student
    def update_student(self, student):

        if student.student_id <= 0:
            print("Invalid Student ID!")
            return

        if not student.name:
            print("Student name is required!")
            return

        if student.age <= 0:
            print("Invalid age!")
            return

        if not student.phone or len(student.phone) != 10 or not student.phone.isdigit():
            print("Enter a valid 10 digit phone number!")
            return

        existing_student = self.studentdao.select_student_by_id(student.student_id)

        if existing_student is None:
            print("Student not found!")
            return

        result = self.studentdao.update_student(student)

        if result > 0:
            print("Student updated successfully!")
        else:
            print("No changes made!")


    # Delete Student
    def delete_student(self, student_id):

        if student_id <= 0:
            print("Invalid Student ID!")
            return

        student = self.studentdao.select_student_by_id(student_id)

        if student is None:
            print("Student not found!")
            return

        result = self.studentdao.delete_student(student_id)

        if result > 0:
            print("Student deleted successfully!")
        else:
            print("Student could not be deleted!")
