

class Visitor:
    def __init__(self, student_id, visitor_name, visit_date=None,
                 entry_time=None, exit_time=None, visitor_id=None):

        self.visitor_id = visitor_id
        self.student_id = student_id
        self.visitor_name = visitor_name
        self.visit_date = visit_date
        self.entry_time = entry_time
        self.exit_time = exit_time
