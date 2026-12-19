
from dao.visitordao import VisitorDao


class VisitorService:

    def __init__(self):
        self.dao = VisitorDao()

    def add_visitor(self, visitor):
        if visitor.student_id <= 0:
            print("Invalid Student ID!")
            return

        if not visitor.visitor_name.strip():
            print("Visitor Name Cannot Be Empty!")
            return

        if self.dao.add_visitor(visitor):
            print("Visitor Added Successfully!")

    def display_all_visitors(self):
        result = self.dao.display_all_visitors()

        if not result:
            print("No Visitor Records Found!")
            return

        for v in result:
            print("\nVisitor ID:", v[0])
            print("Student ID:", v[1])
            print("Student Name:", v[2])
            print("Visitor Name:", v[3])
            print("Visit Date:", v[4])
            print("Entry Time:", v[5])
            print("Exit Time:", v[6])

    def search_visitor_by_id(self, visitor_id):
        v = self.dao.search_visitor_by_id(visitor_id)

        if not v:
            print("Visitor Not Found!")
            return

        print("\nVisitor ID:", v[0])
        print("Student ID:", v[1])
        print("Student Name:", v[2])
        print("Visitor Name:", v[3])
        print("Visit Date:", v[4])
        print("Entry Time:", v[5])
        print("Exit Time:", v[6])

    def update_visitor(self, visitor):
        if not visitor.visitor_name.strip():
            print("Visitor Name Cannot Be Empty!")
            return

        if self.dao.update_visitor(visitor):
            print("Visitor Details Updated!")
        else:
            print("Visitor Not Found!")

    def visitor_check_out(self, visitor_id):
        if self.dao.visitor_check_out(visitor_id):
            print("Visitor Checked Out Successfully!")
        else:
            print("Visitor Not Found Or Already Checked Out!")

    def delete_visitor(self, visitor_id):
        if self.dao.delete_visitor(visitor_id):
            print("Visitor Deleted Successfully!")
        else:
            print("Visitor Not Found!")

    def display_current_visitors(self):
        result = self.dao.display_current_visitors()

        if not result:
            print("No Current Visitors!")
            return

        for v in result:
            print(v)

    def display_visitor_history(self):
        result = self.dao.display_visitor_history()

        if not result:
            print("No Visitor History Found!")
            return

        for v in result:
            print(v)
