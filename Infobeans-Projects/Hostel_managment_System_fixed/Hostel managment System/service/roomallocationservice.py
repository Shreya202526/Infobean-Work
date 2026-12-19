
from dao.roomallocationdao import AllocationDao


class AllocationService:

    def __init__(self):
        self.dao = AllocationDao()

    def add_allocation(self, roomallocation):

        if roomallocation.student_id <= 0:
            print("Invalid Student ID!")
            return

        if roomallocation.room_id <= 0:
            print("Invalid Room ID!")
            return

        result = self.dao.add_allocation(roomallocation)

        if result == "success":
            print("Room Allocated Successfully!")
        elif result == "student_not_found":
            print("Student not found!")
        elif result == "room_not_found":
            print("Room not found!")
        elif result == "room_full":
            print("Room has no available beds!")
        elif result == "already_allocated":
            print("Student already has an active room allocation!")

    def display_room_allocation(self):

        result = self.dao.display_room_allocation()

        if not result:
            print("No Room Allocation Found!")
            return

        print("\n========== ROOM ALLOCATION DETAILS ==========")

        for allocation in result:
            print("-----------------------------------")
            print("Allocation ID :", allocation[0])
            print("Student ID    :", allocation[1])
            print("Student Name  :", allocation[2])
            print("Room ID       :", allocation[3])
            print("Room Number   :", allocation[4])
            print("Room Type     :", allocation[5])
            print("Allocation Date:", allocation[6])
            print("Vacate Date   :", allocation[7])
            print("Status        :", allocation[8])
    def search_by_id(self,allocation_id):

        if allocation_id <= 0:
            print("Invalid Allocation ID!")
            return

        result = self.dao.search_by_id(allocation_id)

        if not result:
            print("No Room Allocation Found!")
            return

        print("\n========== ROOM ALLOCATION DETAILS ==========")
        print("-----------------------------------")
        print("Allocation ID :", result[0])
        print("Student ID    :", result[1])
        print("Student Name  :", result[2])
        print("Room ID       :", result[3])
        print("Room Number   :", result[4])
        print("Room Type     :", result[5])
        print("Allocation Date:", result[6])
        print("Vacate Date   :", result[7])
        print("Status        :", result[8])

    def search_by_student_id(self, student_id):
        if student_id <= 0:
            print("Invalid Student ID!")
            return

        result = self.dao.search_by_student_id(student_id)
        if not result:
            print("No Room Allocation Found!")
            return

        print("\n========== STUDENT ROOM DETAILS ==========")
        allocation = result
        print("-----------------------------------")
        print("Allocation ID :", allocation[0])
        print("Student ID    :", allocation[1])
        print("Student Name  :", allocation[2])
        print("Room ID       :", allocation[3])
        print("Room Number   :", allocation[4])
        print("Room Type     :", allocation[5])
        print("Allocation Date:", allocation[6])
        print("Vacate Date   :", allocation[7])
        print("Status        :", allocation[8])

    def vacate_room(self, student_id, vacate_date):
        if student_id <= 0:
            print("Invalid Student ID!")
            return

        result = self.dao.vacate_room(student_id, vacate_date)
        if result == "success":
            print("Room Vacated Successfully!")
        elif result == "not_allocated":
            print("No active room allocation found for this student!")

    def display_available_rooms(self):
        result = self.dao.available_rooms()
        if not result:
            print("No available rooms found!")
            return

        print("\n========== AVAILABLE ROOMS ==========")
        for room in result:
            print("Room ID:", room[0])
            print("Room Number:", room[1])
            print("Room Type:", room[2])
            print("Capacity:", room[3])
            print("Available Beds:", room[4])
            print("--------------------------------")