from database.connection import Database

class RoomDao:
    def add_room(self,room):
        db = Database()
        connection = db.connect()
        cursor = connection.cursor()
        query = """
        insert into room 
        (room_number,room_type,capacity,available_beds)
        values
        (%s,%s,%s,%s)"""

        values = (room.room_number, room.room_type, room.capacity, room.available_beds)


        cursor.execute(query,values)
        connection.commit()
        cursor.close()
        connection.close()

    def check_room(self, room_number):
        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = "SELECT room_id FROM room WHERE room_number = %s"
        cursor.execute(query, (room_number,))
        result = cursor.fetchone()

        cursor.close()
        connection.close()
        return result

    def display_all_rooms(self):

        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = "SELECT * FROM room"

        cursor.execute(query)

        result = cursor.fetchall()

        for row in result:
            print(row)

        cursor.close()
        connection.close()

        return result


    # Select Room By ID
    def select_room_by_id(self, room_id):

        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = "SELECT * FROM room WHERE room_id = %s"

        cursor.execute(query, (room_id,))

        result = cursor.fetchone()

        cursor.close()
        connection.close()

        return result


    # Update Room
    def update_room(self, room):

        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = """
        UPDATE room
        SET room_number = %s,
            room_type = %s,
            capacity = %s,
            available_beds = %s
        WHERE room_id = %s
        """

        values = (
            room.room_number,
            room.room_type,
            room.capacity,
            room.available_beds,
            room.room_id
        )

        cursor.execute(query, values)
        connection.commit()

        affected_rows = cursor.rowcount

        cursor.close()
        connection.close()

        return affected_rows


    # Delete Room
    def delete_room(self, room_id):

        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = "DELETE FROM room WHERE room_id = %s"

        cursor.execute(query, (room_id,))
        connection.commit()

        affected_rows = cursor.rowcount

        cursor.close()
        connection.close()

        return affected_rows

    
