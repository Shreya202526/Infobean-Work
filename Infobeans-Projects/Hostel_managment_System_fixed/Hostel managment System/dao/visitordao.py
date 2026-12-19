

from database.connection import Database


class VisitorDao:

    def add_visitor(self, visitor):
        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = """
        INSERT INTO visitor
        (visitor_id, student_id, visitor_name, visit_date, entry_time, exit_time)
        VALUES (%s, %s, %s, CURDATE(), CURTIME(), NULL)
        """

        values = (
            visitor.visitor_id,
            visitor.student_id,
            visitor.visitor_name
        )

        cursor.execute(query, values)
        connection.commit()

        cursor.close()
        connection.close()
        return True

    def display_all_visitors(self):
        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = """
        SELECT v.visitor_id, v.student_id, s.name,
               v.visitor_name, v.visit_date,
               v.entry_time, v.exit_time
        FROM visitor v
        JOIN Student s ON v.student_id = s.student_id
        """

        cursor.execute(query)
        result = cursor.fetchall()

        cursor.close()
        connection.close()
        return result

    def search_visitor_by_id(self, visitor_id):
        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = """
        SELECT v.visitor_id, v.student_id, s.name,
               v.visitor_name, v.visit_date,
               v.entry_time, v.exit_time
        FROM visitor v
        JOIN Student s ON v.student_id = s.student_id
        WHERE v.visitor_id = %s
        """

        cursor.execute(query, (visitor_id,))
        result = cursor.fetchone()

        cursor.close()
        connection.close()
        return result

    def update_visitor(self, visitor):
        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = """
        UPDATE visitor
        SET visitor_name = %s
        WHERE visitor_id = %s
        """

        values = (visitor.visitor_name, visitor.visitor_id)

        cursor.execute(query, values)
        connection.commit()

        updated = cursor.rowcount
        cursor.close()
        connection.close()
        return updated > 0

    def visitor_check_out(self, visitor_id):
        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = """
        UPDATE visitor
        SET exit_time = CURTIME()
        WHERE visitor_id = %s AND exit_time IS NULL
        """

        cursor.execute(query, (visitor_id,))
        connection.commit()

        updated = cursor.rowcount
        cursor.close()
        connection.close()
        return updated > 0

    def delete_visitor(self, visitor_id):
        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = "DELETE FROM visitor WHERE visitor_id = %s"

        cursor.execute(query, (visitor_id,))
        connection.commit()

        deleted = cursor.rowcount
        cursor.close()
        connection.close()
        return deleted > 0

    def display_current_visitors(self):
        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = """
        SELECT v.visitor_id, v.student_id, s.name,
               v.visitor_name, v.visit_date,
               v.entry_time, v.exit_time
        FROM visitor v
        JOIN Student s ON v.student_id = s.student_id
        WHERE v.exit_time IS NULL
        """

        cursor.execute(query)
        result = cursor.fetchall()

        cursor.close()
        connection.close()
        return result

    def display_visitor_history(self):
        return self.display_all_visitors()
