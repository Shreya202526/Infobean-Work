
from database.connection import Database


class AllocationDao:

    # 1. Add Room Allocation
    def add_allocation(self, roomallocation):
        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        try:
            # Check student
            cursor.execute(
                "SELECT * FROM Student WHERE student_id=%s",
                (roomallocation.student_id,)
            )
            if cursor.fetchone() is None:
                return "student_not_found"

            # Check room
            cursor.execute(
                "SELECT available_beds FROM room WHERE room_id=%s",
                (roomallocation.room_id,)
            )
            room = cursor.fetchone()

            if room is None:
                return "room_not_found"

            if room[0] <= 0:
                return "room_full"

            # Check existing allocation
            cursor.execute(
                """SELECT * FROM room_allocation
                WHERE student_id=%s AND allocation_status='Active'""",
                (roomallocation.student_id,)
            )

            if cursor.fetchone():
                return "already_allocated"

            # Insert allocation
            query = """
                INSERT INTO room_allocation
                (student_id, room_id, allocation_date,
                 vacate_date, allocation_status)
                VALUES (%s, %s, %s, %s, %s)
            """

            values = (
                roomallocation.student_id,
                roomallocation.room_id,
                roomallocation.allocation_date,
                roomallocation.vacate_date,
                roomallocation.allocation_status
            )

            cursor.execute(query, values)

            # Decrease available beds
            cursor.execute(
                """UPDATE room
                SET available_beds = available_beds - 1
                WHERE room_id=%s""",
                (roomallocation.room_id,)
            )

            connection.commit()
            return "success"

        except Exception:
            connection.rollback()
            raise

        finally:
            cursor.close()
            connection.close()

    # 2. Display All Allocations
    def display_room_allocation(self):
        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = """
            SELECT ra.allocation_id, s.student_id, s.name,
                   r.room_id, r.room_number, r.room_type,
                   ra.allocation_date, ra.vacate_date,
                   ra.allocation_status
            FROM room_allocation ra
            INNER JOIN Student s ON ra.student_id=s.student_id
            INNER JOIN room r ON ra.room_id=r.room_id
        """

        cursor.execute(query)
        result = cursor.fetchall()

        cursor.close()
        connection.close()
        return result

    # 3. Search Allocation By ID
    def search_by_id(self, allocation_id):
        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = """
            SELECT ra.allocation_id, s.student_id, s.name,
                   r.room_id, r.room_number, r.room_type,
                   ra.allocation_date, ra.vacate_date,
                   ra.allocation_status
            FROM room_allocation ra
            INNER JOIN Student s ON ra.student_id=s.student_id
            INNER JOIN room r ON ra.room_id=r.room_id
            WHERE ra.allocation_id=%s
        """

        cursor.execute(query, (allocation_id,))
        result = cursor.fetchone()

        cursor.close()
        connection.close()
        return result

    # 4. Search Student Room Details
    def search_by_student_id(self, student_id):
        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = """
            SELECT ra.allocation_id, s.student_id, s.name,
                   r.room_id, r.room_number, r.room_type,
                   ra.allocation_date, ra.vacate_date,
                   ra.allocation_status
            FROM room_allocation ra
            INNER JOIN Student s ON ra.student_id=s.student_id
            INNER JOIN room r ON ra.room_id=r.room_id
            WHERE ra.student_id=%s
            AND ra.allocation_status='Active'
        """

        cursor.execute(query, (student_id,))
        result = cursor.fetchone()

        cursor.close()
        connection.close()
        return result

    # 5. Vacate Room
    def vacate_room(self, student_id, vacate_date):
        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        try:
            cursor.execute(
                """SELECT room_id FROM room_allocation
                WHERE student_id=%s AND allocation_status='Active'""",
                (student_id,)
            )

            allocation = cursor.fetchone()

            if allocation is None:
                return "not_allocated"

            room_id = allocation[0]

            cursor.execute(
                """UPDATE room_allocation
                SET vacate_date=%s, allocation_status='Vacated'
                WHERE student_id=%s AND allocation_status='Active'""",
                (vacate_date, student_id)
            )

            cursor.execute(
                """UPDATE room
                SET available_beds=available_beds+1
                WHERE room_id=%s""",
                (room_id,)
            )

            connection.commit()
            return "success"

        except Exception:
            connection.rollback()
            raise

        finally:
            cursor.close()
            connection.close()

    # 6. Display Available Rooms
    def available_rooms(self):
        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = """
            SELECT room_id, room_number, room_type,
                   capacity, available_beds
            FROM room
            WHERE available_beds > 0
        """

        cursor.execute(query)
        result = cursor.fetchall()

        cursor.close()
        connection.close()
        return result
