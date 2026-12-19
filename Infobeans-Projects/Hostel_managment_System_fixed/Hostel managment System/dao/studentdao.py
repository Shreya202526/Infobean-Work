
from database.connection import Database


class StudentDAO:

    # Add Student
    def add_student(self, student):

        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = """
        INSERT INTO Student
        (name, age, gender, phone, address)
        VALUES (%s, %s, %s, %s, %s)
        """

        values = (
            student.name,
            student.age,
            student.gender,
            student.phone,
            student.address
        )

        cursor.execute(query, values)
        connection.commit()

        cursor.close()
        connection.close()

        print("Student added successfully!")


    # Display All Students
    def display_all_students(self):

        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = "SELECT * FROM Student"

        cursor.execute(query)

        result = cursor.fetchall()

        cursor.close()
        connection.close()

        return result


    # Select Student By ID
    def select_student_by_id(self, student_id):

        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = "SELECT * FROM Student WHERE student_id = %s"

        cursor.execute(query, (student_id,))

        result = cursor.fetchone()

        cursor.close()
        connection.close()

        return result


    # Update Student
    def update_student(self, student):

        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = """
        UPDATE Student
        SET name = %s,
            age = %s,
            gender = %s,
            phone = %s,
            address = %s
        WHERE student_id = %s
        """

        values = (
            student.name,
            student.age,
            student.gender,
            student.phone,
            student.address,
            student.student_id
        )

        cursor.execute(query, values)
        connection.commit()

        result = cursor.rowcount

        cursor.close()
        connection.close()

        return result


    # Delete Student
    def delete_student(self, student_id):

        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        cursor.execute("DELETE FROM visitor WHERE student_id = %s", (student_id,))
        cursor.execute("DELETE FROM complaint WHERE student_id = %s", (student_id,))
        cursor.execute("DELETE FROM fee WHERE student_id = %s", (student_id,))
        cursor.execute("DELETE FROM room_allocation WHERE student_id = %s", (student_id,))

        query = "DELETE FROM Student WHERE student_id = %s"

        cursor.execute(query, (student_id,))
        connection.commit()

        result = cursor.rowcount

        cursor.close()
        connection.close()

        return result
