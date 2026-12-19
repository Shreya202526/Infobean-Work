
from dao.complaintdao import ComplaintDao


class ComplaintService:

    def __init__(self):
        self.dao = ComplaintDao()

    def add_complaint(self, complaint):
        if complaint.student_id <= 0:
            print("Invalid Student ID!")
            return

        if not complaint.description.strip():
            print("Description cannot be empty!")
            return

        if self.dao.add_complaint(complaint):
            print("Complaint Added Successfully!")

    def display_all_complaints(self):
        result = self.dao.display_all_complaints()

        if not result:
            print("No Complaints Found!")
            return

        for c in result:
            print("\nComplaint ID:", c[0])
            print("Student ID:", c[1])
            print("Student Name:", c[2])
            print("Description:", c[3])
            print("Date:", c[4])
            print("Status:", c[5])

    def search_complaint_by_id(self, complaint_id):
        c = self.dao.search_complaint_by_id(complaint_id)

        if not c:
            print("Complaint Not Found!")
            return

        print("\nComplaint ID:", c[0])
        print("Student ID:", c[1])
        print("Student Name:", c[2])
        print("Description:", c[3])
        print("Date:", c[4])
        print("Status:", c[5])

    def update_complaint(self, complaint):
        if not complaint.description.strip():
            print("Description cannot be empty!")
            return

        if self.dao.update_complaint(complaint):
            print("Complaint Updated Successfully!")
        else:
            print("Complaint Not Found!")

    def update_complaint_status(self, complaint_id, status):
        if status not in ("Pending", "Resolved"):
            print("Invalid Status!")
            return

        if self.dao.update_complaint_status(complaint_id, status):
            print("Complaint Status Updated!")
        else:
            print("Complaint Not Found!")

    def delete_complaint(self, complaint_id):
        if self.dao.delete_complaint(complaint_id):
            print("Complaint Deleted Successfully!")
        else:
            print("Complaint Not Found!")

    def display_complaints_by_status(self, status):
        result = self.dao.display_complaints_by_status(status)

        if not result:
            print("No Complaints Found!")
            return

        for c in result:
            print(c)
