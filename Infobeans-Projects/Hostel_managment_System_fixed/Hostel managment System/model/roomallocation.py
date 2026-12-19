
class Allocation:

    def __init__(self, student_id, room_id,
                 allocation_date=None, vacate_date=None,
                 allocation_status="Active", allocation_id=None):

        self.allocation_id = allocation_id
        self.student_id = student_id
        self.room_id = room_id
        self.allocation_date = allocation_date
        self.vacate_date = vacate_date
        self.allocation_status = allocation_status


RoomAllocation = Allocation
