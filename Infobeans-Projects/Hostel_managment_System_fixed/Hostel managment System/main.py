from model.admin import Admin
from model.room import Room
from model.student import Student
from model.roomallocation import RoomAllocation
from model.fees import Fees
from model.complaint import Complaint
from model.visitor import Visitor
from dao.reportdao import ReportDao

from service.admin import AdminService
from service.roomservice import RoomService
from service.studentservice import StudentService
from service.roomallocationservice import AllocationService
from datetime import datetime
from service.feesservice import FeeService
from service.complaintservice import ComplaintService
from service.visitorservice import VisitorService
from service.reportservice import ReportService


def reports_menu():
    service = ReportService()

    while True:
        print("\n========== REPORTS MENU ==========")
        print("1. Display All Students")
        print("2. Total Students Count")
        print("3. Display All Rooms")
        print("4. Room Occupancy Report")
        print("5. Available Rooms")
        print("6. All Room Allocations")
        print("7. Total Fee Collection")
        print("8. Pending Fees Report")
        print("9. All Complaints Report")
        print("10. Pending Complaints")
        print("11. Resolved Complaints")
        print("12. All Visitors Report")
        print("13. Current Visitors")
        print("14. Visitor History")
        print("15. Back to Admin Dashboard")

        choice = input("Enter Your Choice: ")

        if choice == "1":
            service.display_all_students()
        elif choice == "2":
            service.total_students_count()
        elif choice == "3":
            service.display_all_rooms()
        elif choice == "4":
            service.room_occupancy_report()
        elif choice == "5":
            service.available_rooms()
        elif choice == "6":
            service.all_room_allocations()
        elif choice == "7":
            service.total_fee_collection()
        elif choice == "8":
            service.pending_fees_report()
        elif choice == "9":
            service.all_complaints_report()
        elif choice == "10":
            service.pending_complaints()
        elif choice == "11":
            service.resolved_complaints()
        elif choice == "12":
            service.all_visitors_report()
        elif choice == "13":
            service.current_visitors()
        elif choice == "14":
            service.visitor_history()
        elif choice == "15":
            break
        else:
            print("Invalid Choice!")

def visitor_menu():
    service = VisitorService()

    while True:
        print("\n========== VISITOR MANAGEMENT ==========")
        print("1. Add Visitor")
        print("2. Display All Visitors")
        print("3. Search Visitor By ID")
        print("4. Update Visitor Details")
        print("5. Visitor Check-Out")
        print("6. Delete Visitor")
        print("7. View Current Visitors")
        print("8. View Visitor History")
        print("9. Back to Admin Dashboard")

        choice = input("Enter Your Choice: ")

        if choice == "1":
            visitor_id = int(input("Enter Visitor ID: "))
            student_id = int(input("Enter Student ID: "))
            visitor_name = input("Enter Visitor Name: ")

            visitor = Visitor(
                student_id, visitor_name, visitor_id=visitor_id
            )
            service.add_visitor(visitor)

        elif choice == "2":
            service.display_all_visitors()

        elif choice == "3":
            visitor_id = int(input("Enter Visitor ID: "))
            service.search_visitor_by_id(visitor_id)

        elif choice == "4":
            visitor_id = int(input("Enter Visitor ID: "))
            visitor_name = input("Enter New Visitor Name: ")

            visitor = Visitor(
                student_id=0,
                visitor_name=visitor_name,
                visitor_id=visitor_id
            )
            service.update_visitor(visitor)

        elif choice == "5":
            visitor_id = int(input("Enter Visitor ID: "))
            service.visitor_check_out(visitor_id)

        elif choice == "6":
            visitor_id = int(input("Enter Visitor ID: "))
            service.delete_visitor(visitor_id)

        elif choice == "7":
            service.display_current_visitors()

        elif choice == "8":
            service.display_visitor_history()

        elif choice == "9":
            break

        else:
            print("Invalid Choice!")


def complaint_menu():
    service = ComplaintService()

    while True:
        print("\n========== COMPLAINT MANAGEMENT ==========")
        print("1. Add Complaint")
        print("2. Display All Complaints")
        print("3. Search Complaint By ID")
        print("4. Update Complaint")
        print("5. Update Complaint Status")
        print("6. Delete Complaint")
        print("7. View Pending Complaints")
        print("8. View Resolved Complaints")
        print("9. Back to Admin Dashboard")

        choice = input("Enter Your Choice: ")

        if choice == "1":
            student_id = int(input("Enter Student ID: "))
            description = input("Enter Complaint Description: ")

            complaint = Complaint(student_id, description)
            service.add_complaint(complaint)

        elif choice == "2":
            service.display_all_complaints()

        elif choice == "3":
            complaint_id = int(input("Enter Complaint ID: "))
            service.search_complaint_by_id(complaint_id)

        elif choice == "4":
            complaint_id = int(input("Enter Complaint ID: "))
            description = input("Enter New Description: ")

            complaint = Complaint(
                student_id=0,
                description=description,
                complaint_id=complaint_id
            )
            service.update_complaint(complaint)

        elif choice == "5":
            complaint_id = int(input("Enter Complaint ID: "))
            status = input("Enter Status (Pending/Resolved): ").capitalize()
            service.update_complaint_status(complaint_id, status)

        elif choice == "6":
            complaint_id = int(input("Enter Complaint ID: "))
            service.delete_complaint(complaint_id)

        elif choice == "7":
            service.display_complaints_by_status("Pending")

        elif choice == "8":
            service.display_complaints_by_status("Resolved")

        elif choice == "9":
            break

        else:
            print("Invalid Choice!")

def fee_menu():

    service = FeeService()

    while True:

        print("\n========== FEE MANAGEMENT ==========")
        print("1. Add Fee")
        print("2. Display All Fees")
        print("3. Search Fee By ID")
        print("4. Update Fee")
        print("5. Delete Fee")
        print("6. Pay Fee")
        print("7. View Student Fee Details")
        print("8. View Pending Fees")
        print("9. Back to Admin Dashboard")

        choice = int(input("Enter Your Choice: "))

        if choice == 1:
            student_id = int(input("Enter Student ID: "))
            amount = float(input("Enter Fee Amount: "))
            payment_date = input("Enter payment date (YYYY-MM-DD): ")

            payment_date = datetime.strptime(payment_date, "%Y-%m-%d").date()
            fee = Fees(student_id, amount, payment_date)
            service.add_fee(fee)

        elif choice == 2:
            service.display_all_fees()

        elif choice == 3:
            fee_id = int(input("Enter Fee ID: "))
            service.search_fee_by_id(fee_id)

        elif choice == 4:
            fee_id = int(input("Enter Fee ID: "))
            student_id = int(input("Enter Student ID: "))
            amount = float(input("Enter New Fee Amount: "))

            fee = Fees(student_id, amount, fee_id=fee_id)
            service.update_fee(fee)

        elif choice == 5:
            fee_id = int(input("Enter Fee ID: "))
            service.delete_fee(fee_id)

        elif choice == 6:
            fee_id = int(input("Enter Fee ID: "))
            service.pay_fee(fee_id)

        elif choice == 7:
            student_id = int(input("Enter Student ID: "))
            service.student_fee_details(student_id)

        elif choice == 8:
            service.display_pending_fees()

        elif choice == 9:
            break

        else:
            print("Invalid Choice! Please try again.")

def allocation_menu():
    while True:
     print("\n========== ROOM ALLOCATION MENU ==========")
     print("1. Allocate Room to Student")
     print("2. Display All Room Allocations")
     print("3. Search Allocation By ID")
     print("4. Search Student Room Details")
     print("5. Vacate Room")
     print("6. View Available Rooms")
     print("7. Back to Admin Dashboard")

     choice = input("Enter Your Choice: ")
     service=AllocationService()
     if choice == "1":
       allocation_id=int(input("Enter ID:"))
       student_id=int(input("Enter Student ID:"))
       room_id=int(input("Enter Room ID:"))
       date = input("Enter Date (YYYY-MM-DD): ")
       allocation_date = datetime.strptime(date, "%Y-%m-%d").date()
       date = input("Enter Date (YYYY-MM-DD): ")
       vacate_date = datetime.strptime(date, "%Y-%m-%d").date()
       allocation_status=input("Enter Status:")   
       roomallocation = RoomAllocation(
            student_id,
            room_id,
            allocation_date,
            vacate_date,
            allocation_status,
            allocation_id
       )
        
       service.add_allocation(roomallocation)

     elif choice == "2":    
         service.display_room_allocation()    
     elif choice == "3":
         
         search_id=int(input("Enter ID:"))
         service.search_by_id(search_id)
 
     elif choice == "4":
           student_id=int(input("Enter the Student ID :"))
           service.search_by_student_id(student_id)
 
     elif choice == "5":
            student_id=int(input("Enter the Student ID :"))
            date = input("Enter Vacate Date (YYYY-MM-DD): ")
            vacate_date = datetime.strptime(date, "%Y-%m-%d").date()
            service.vacate_room(student_id, vacate_date)
     elif choice == "6":
             service.display_available_rooms()
     elif choice == "7":
             break
     else:
      print("Invalid Choice!")
    
    
    
def student_menu():

    service = StudentService()

    while True:

        print("\n========== STUDENT MANAGEMENT ==========")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Students")
        print("4. Delete Student")
        print("5. Search Student")
        print("6. Back")

        choice = input("Enter your choice: ")

        if choice == "1":

            student_id = int(input("Enter Student ID :"))
            name=input("Enter Student Name :")
            age=int(input("Enter Age:"))
            gender=input("Enter Gender:")
            phone=input("Enter Phone :")
            address=input("Enter Address")

            student = Student(
                name,
                age,
                gender,
                phone,
                address
            )

            service.add_student(student)

        elif choice == "2":

            service.display_all_students()

        elif choice == "3":
           
            student_id = int(input("Enter Student ID :"))
            name=input("Enter Student Name :")
            age=int(input("Enter Age:"))
            gender=input("Enter Gender:")
            phone=input("Enter Phone :")
            address=input("Enter Address")

            student = Student(
                name,
                age,
                gender,
                phone,
                address,
                student_id=student_id
            )


            service.update_student(student)

        elif choice == "4":
          student_id=int(input("Enter the Student ID :"))
          service.delete_student(student_id)

        elif choice == "5":
           student_id=int(input("Enter the Student ID :"))
           service.select_student_by_id(student_id)
        elif choice == "6":
            break
        else:
            print("Invalid Choice!")
def room_menu():

    service = RoomService()

    while True:

        print("\n========== ROOM MANAGEMENT ==========")
        print("1. Add Room")
        print("2. View Rooms")
        print("3. Update Room")
        print("4. Delete Room")
        print("5. Search Room")
        print("6. Back")

        choice = input("Enter your choice: ")

        if choice == "1":

            room_number = input("Enter Room Number: ")
            room_type = input("Enter Room Type: ")
            capacity = int(input("Enter Capacity: "))
            available_beds = int(input("Enter Available Beds: "))

            room = Room(
                room_number,
                room_type,
                capacity,
                available_beds
            )

            service.add_room(room)

        elif choice == "2":

            service.display_all_rooms()

        elif choice == "3":
            room_id = int(input("Enter Room ID: "))
            room_number = input("Enter Room Number: ")
            room_type = input("Enter Room Type: ")
            capacity = int(input("Enter Capacity: "))
            available_beds = int(input("Enter Available Beds: "))
            
            room = Room(
                room_number,
                room_type,
                capacity,
                available_beds,
                room_id=room_id
            )

            service.update_room(room)

        elif choice == "4":
          room_id=int(input("Enter the Room ID :"))
          service.delete_room(room_id)

        elif choice == "5":
           room_id=int(input("Enter the Room ID :"))
           service.select_room_by_id(room_id)
        elif choice == "6":
            break
        else:
            print("Invalid Choice!")
def admin_dashboard():

    while True:

        print("\n========== HOSTEL MANAGEMENT SYSTEM ==========")
        print("1. Admin Login")
        print("2. Student Management")
        print("3. Room Management")
        print("4. Room Allocation")
        print("5. Fee Management")
        print("6. Complaint Management")
        print("7. Visitor Management")
        print("8. Reports")
        print("9. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("Admin Login")

        elif choice == "2":
           student_menu()

        elif choice == "3":
            room_menu()

        elif choice == "4":
            allocation_menu()

        elif choice == "5":
           fee_menu()

        elif choice == "6":
          complaint_menu()

        elif choice == "7":
            visitor_menu()

        elif choice == "8":
            reports_menu()

        elif choice == "9":
            print("Thank you for using Hostel Management System!")
            break

        else:
            print("Invalid Choice!")






def main_menu():

    admin_service = AdminService()

    while True:

        print("\n========== HOSTEL MANAGEMENT SYSTEM ==========")
        print("1. Admin Registration")
        print("2. Admin Login")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":

            admin_name = input("Enter Admin Name: ")
            username = input("Enter Username: ")
            password = input("Enter Password: ")

            admin = Admin(admin_name, username, password)

            admin_service.add_admin(admin)

        elif choice == "2":

            username = input("Enter Username: ")
            password = input("Enter Password: ")

            result = admin_service.admin_login(username, password)

            if result:
                print("\nLogin Successful!")
                admin_dashboard()

            else:
                print("\nInvalid Username or Password!")

        elif choice == "3":

            print("Thank you for using Hostel Management System!")
            break

        else:
            print("Invalid Choice!")


if __name__ == "__main__":
    main_menu()

