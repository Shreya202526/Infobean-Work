from database.connection import Database


class ComplaintDao:

    def add_complaint(self, complaint):
        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = """
        INSERT INTO complaint
        (student_id, description, complaint_date, status)
        VALUES (%s, %s, CURDATE(), 'Pending')
        """

        values = (complaint.student_id, complaint.description)

        cursor.execute(query, values)
        connection.commit()

        cursor.close()
        connection.close()
        return True

    def display_all_complaints(self):
        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = """
        SELECT c.complaint_id, c.student_id, s.name,
               c.description, c.complaint_date, c.status
        FROM complaint c
        JOIN Student s ON c.student_id = s.student_id
        """

        cursor.execute(query)
        result = cursor.fetchall()

        cursor.close()
        connection.close()
        return result

    def search_complaint_by_id(self, complaint_id):
        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = """
        SELECT c.complaint_id, c.student_id, s.name,
               c.description, c.complaint_date, c.status
        FROM complaint c
        JOIN Student s ON c.student_id = s.student_id
        WHERE c.complaint_id = %s
        """

        cursor.execute(query, (complaint_id,))
        result = cursor.fetchone()

        cursor.close()
        connection.close()
        return result

    def update_complaint(self, complaint):
        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = """
        UPDATE complaint
        SET description = %s
        WHERE complaint_id = %s
        """

        values = (complaint.description, complaint.complaint_id)

        cursor.execute(query, values)
        connection.commit()

        updated = cursor.rowcount
        cursor.close()
        connection.close()
        return updated > 0

    def update_complaint_status(self, complaint_id, status):
        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = """
        UPDATE complaint
        SET status = %s
        WHERE complaint_id = %s
        """

        cursor.execute(query, (status, complaint_id))
        connection.commit()

        updated = cursor.rowcount
        cursor.close()
        connection.close()
        return updated > 0

    def delete_complaint(self, complaint_id):
        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = "DELETE FROM complaint WHERE complaint_id = %s"

        cursor.execute(query, (complaint_id,))
        connection.commit()

        deleted = cursor.rowcount
        cursor.close()
        connection.close()
        return deleted > 0

    def display_complaints_by_status(self, status):
        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = """
        SELECT c.complaint_id, c.student_id, s.name,
               c.description, c.complaint_date, c.status
        FROM complaint c
        JOIN Student s ON c.student_id = s.student_id
        WHERE c.status = %s
        """

        cursor.execute(query, (status,))
        result = cursor.fetchall()

        cursor.close()
        connection.close()
        return result
