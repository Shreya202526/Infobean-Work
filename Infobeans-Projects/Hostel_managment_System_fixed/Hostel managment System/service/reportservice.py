
from dao.reportdao import ReportDao


class ReportService:

    def __init__(self):
        self.dao = ReportDao()

    def display_report(self, title, headers, result):
        print("\n==========", title, "==========")

        if not result:
            print("No Records Found!")
            return

        print(" | ".join(headers))
        print("-" * 100)

        for row in result:
            print(" | ".join(str(value) for value in row))

    # 1
    def display_all_students(self):
        result = self.dao.display_all_students()

        self.display_report(
            "ALL STUDENTS",
            ["ID", "Name", "Age", "Gender", "Phone", "Address"],
            result
        )

    # 2
    def total_students_count(self):
        result = self.dao.total_students_count()
        print("\nTotal Students:", result)

    # 3
    def display_all_rooms(self):
        result = self.dao.display_all_rooms()

        self.display_report(
            "ALL ROOMS",
            ["Room ID", "Room Number", "Room Type",
             "Capacity", "Available Beds"],
            result
        )

    # 4
    def room_occupancy_report(self):
        result = self.dao.room_occupancy_report()

        self.display_report(
            "ROOM OCCUPANCY REPORT",
            ["Room Number", "Capacity", "Available Beds",
             "Occupied Beds"],
            result
        )

    # 5
    def available_rooms(self):
        result = self.dao.available_rooms()

        self.display_report(
            "AVAILABLE ROOMS",
            ["Room ID", "Room Number", "Room Type",
             "Capacity", "Available Beds"],
            result
        )

    # 6
    def all_room_allocations(self):
        result = self.dao.all_room_allocations()

        self.display_report(
            "ALL ROOM ALLOCATIONS",
            ["Allocation ID", "Student ID", "Student Name",
             "Room Number", "Allocation Date",
             "Vacate Date", "Status"],
            result
        )

    # 7
    def total_fee_collection(self):
        result = self.dao.total_fee_collection()
        print("\nTotal Fee Collection: Rs.", result)

    # 8
    def pending_fees_report(self):
        result = self.dao.pending_fees_report()

        self.display_report(
            "PENDING FEES REPORT",
            ["Fee ID", "Student ID", "Student Name",
             "Amount", "Payment Status"],
            result
        )

    # 9
    def all_complaints_report(self):
        result = self.dao.all_complaints_report()

        self.display_report(
            "ALL COMPLAINTS",
            ["Complaint ID", "Student ID", "Student Name",
             "Description", "Date", "Status"],
            result
        )

    # 10
    def pending_complaints(self):
        result = self.dao.pending_complaints()

        self.display_report(
            "PENDING COMPLAINTS",
            ["Complaint ID", "Student Name",
             "Description", "Date", "Status"],
            result
        )

    # 11
    def resolved_complaints(self):
        result = self.dao.resolved_complaints()

        self.display_report(
            "RESOLVED COMPLAINTS",
            ["Complaint ID", "Student Name",
             "Description", "Date", "Status"],
            result
        )

    # 12
    def all_visitors_report(self):
        result = self.dao.all_visitors_report()

        self.display_report(
            "ALL VISITORS",
            ["Visitor ID", "Student Name", "Visitor Name",
             "Visit Date", "Entry Time", "Exit Time"],
            result
        )

    # 13
    def current_visitors(self):
        result = self.dao.current_visitors()

        self.display_report(
            "CURRENT VISITORS",
            ["Visitor ID", "Student Name", "Visitor Name",
             "Visit Date", "Entry Time"],
            result
        )

    # 14
    def visitor_history(self):
        result = self.dao.visitor_history()

        self.display_report(
            "VISITOR HISTORY",
            ["Visitor ID", "Student Name", "Visitor Name",
             "Visit Date", "Entry Time", "Exit Time"],
            result
        )
