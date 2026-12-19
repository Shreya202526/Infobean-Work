
from dao.roomdao import RoomDao


class RoomService:

    def __init__(self):
        self.roomdao = RoomDao()
    def add_room(self, room):

        if not room.room_number:
            print("Room number is required!")
            return

        if room.capacity <= 0:
            print("Capacity must be greater than 0!")
            return

        if room.available_beds < 0 or room.available_beds > room.capacity:
            print("Invalid available beds!")
            return

        # Check duplicate room number
        if self.roomdao.check_room(room.room_number):
            print("Room number already exists!")
            return

        self.roomdao.add_room(room)
        print("Room added successfully!")


    # Display All Rooms
    def display_all_rooms(self):

        rooms = self.roomdao.display_all_rooms()

        if not rooms:
            print("No rooms found!")
            return

        print("\n========== ROOM DETAILS ==========")

        for room in rooms:
            print("Room ID:", room[0])
            print("Room Number:", room[1])
            print("Room Type:", room[2])
            print("Capacity:", room[3])
            print("Available Beds:", room[4])
            print("--------------------------------")


    # Select Room By ID
    def select_room_by_id(self, room_id):

        if room_id <= 0:
            print("Invalid Room ID!")
            return

        room = self.roomdao.select_room_by_id(room_id)

        if room is None:
            print("Room not found!")
        else:
            print("\n========== ROOM DETAILS ==========")
            print("Room ID:", room[0])
            print("Room Number:", room[1])
            print("Room Type:", room[2])
            print("Capacity:", room[3])
            print("Available Beds:", room[4])


    # Update Room
    def update_room(self, room):

        if room.room_id <= 0:
            print("Invalid Room ID!")
            return

        if not room.room_number:
            print("Room number is required!")
            return

        if room.capacity <= 0:
            print("Capacity must be greater than 0!")
            return

        if room.available_beds < 0 or room.available_beds > room.capacity:
            print("Invalid available beds!")
            return

        existing_room = self.roomdao.select_room_by_id(room.room_id)

        if existing_room is None:
            print("Room not found!")
            return

        # Check duplicate room number belonging to another room
        duplicate = self.roomdao.check_room(room.room_number)

        if duplicate and duplicate[0] != room.room_id:
            print("Room number already exists!")
            return

        result = self.roomdao.update_room(room)

        if result > 0:
            print("Room updated successfully!")
        else:
            print("No changes made!")


    # Delete Room
    def delete_room(self, room_id):

        if room_id <= 0:
            print("Invalid Room ID!")
            return

        room = self.roomdao.select_room_by_id(room_id)

        if room is None:
            print("Room not found!")
            return

        result = self.roomdao.delete_room(room_id)

        if result > 0:
            print("Room deleted successfully!")
        else:
            print("Room could not be deleted!")
