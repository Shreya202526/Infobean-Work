

from database.connection import Database


class ReportDao:

    def fetch_all(self, query, values=None):
        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        cursor.execute(query, values or ())
        result = cursor.fetchall()

        cursor.close()
        connection.close()
        return result

    # 1. Display All Students
    def display_all_students(self):
        query = "SELECT * FROM Student"
        return self.fetch_all(query)

    # 2. Total Students Count
    def total_students_count(self):
        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = "SELECT COUNT(*) FROM Student"
        cursor.execute(query)

        result = cursor.fetchone()

        cursor.close()
        connection.close()
        return result[0]

    # 3. Display All Rooms
    def display_all_rooms(self):
        query = "SELECT * FROM room"
        return self.fetch_all(query)

    # 4. Room Occupancy Report
    def room_occupancy_report(self):
        query = """
        SELECT room_number, capacity, available_beds,
               (capacity - available_beds) AS occupied_beds
        FROM room
        """
        return self.fetch_all(query)

    # 5. Available Rooms
    def available_rooms(self):
        query = """
        SELECT room_id, room_number, room_type,
               capacity, available_beds
        FROM room
        WHERE available_beds > 0
        """
        return self.fetch_all(query)

    # 6. All Room Allocations
    def all_room_allocations(self):
        query = """
        SELECT ra.allocation_id, s.student_id, s.name,
               r.room_number, ra.allocation_date,
               ra.vacate_date, ra.allocation_status
        FROM room_allocation ra
        JOIN Student s ON ra.student_id = s.student_id
        JOIN room r ON ra.room_id = r.room_id
        """
        return self.fetch_all(query)

    # 7. Total Fee Collection
    def total_fee_collection(self):
        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = """
        SELECT COALESCE(SUM(amount), 0)
        FROM fee
        WHERE payment_status = 'Paid'
        """

        cursor.execute(query)
        result = cursor.fetchone()

        cursor.close()
        connection.close()
        return result[0]

    # 8. Pending Fees Report
    def pending_fees_report(self):
        query = """
        SELECT f.fee_id, s.student_id, s.name,
               f.amount, f.payment_status
        FROM fee f
        JOIN Student s ON f.student_id = s.student_id
        WHERE f.payment_status = 'Pending'
        """
        return self.fetch_all(query)

    # 9. All Complaints Report
    def all_complaints_report(self):
        query = """
        SELECT c.complaint_id, s.student_id, s.name,
               c.description, c.complaint_date, c.status
        FROM complaint c
        JOIN Student s ON c.student_id = s.student_id
        """
        return self.fetch_all(query)

    # 10. Pending Complaints
    def pending_complaints(self):
        query = """
        SELECT c.complaint_id, s.name,
               c.description, c.complaint_date, c.status
        FROM complaint c
        JOIN Student s ON c.student_id = s.student_id
        WHERE c.status = 'Pending'
        """
        return self.fetch_all(query)

    # 11. Resolved Complaints
    def resolved_complaints(self):
        query = """
        SELECT c.complaint_id, s.name,
               c.description, c.complaint_date, c.status
        FROM complaint c
        JOIN Student s ON c.student_id = s.student_id
        WHERE c.status = 'Resolved'
        """
        return self.fetch_all(query)

    # 12. All Visitors Report
    def all_visitors_report(self):
        query = """
        SELECT v.visitor_id, s.name, v.visitor_name,
               v.visit_date, v.entry_time, v.exit_time
        FROM visitor v
        JOIN Student s ON v.student_id = s.student_id
        """
        return self.fetch_all(query)

    # 13. Current Visitors
    def current_visitors(self):
        query = """
        SELECT v.visitor_id, s.name, v.visitor_name,
               v.visit_date, v.entry_time
        FROM visitor v
        JOIN Student s ON v.student_id = s.student_id
        WHERE v.exit_time IS NULL
        """
        return self.fetch_all(query)

    # 14. Visitor History
    def visitor_history(self):
        query = """
        SELECT v.visitor_id, s.name, v.visitor_name,
               v.visit_date, v.entry_time, v.exit_time
        FROM visitor v
        JOIN Student s ON v.student_id = s.student_id
        ORDER BY v.visit_date DESC
        """
        return self.fetch_all(query)
