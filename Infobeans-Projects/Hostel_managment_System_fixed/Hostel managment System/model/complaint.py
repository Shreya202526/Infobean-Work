
class Complaint:
    def __init__(self, student_id, description,
                 complaint_date=None, status="Pending",
                 complaint_id=None):

        self.complaint_id = complaint_id
        self.student_id = student_id
        self.description = description
        self.complaint_date = complaint_date
        self.status = status
