from service.employeeservice import Employeeservice
from model.Employee import Employee

service=Employeeservice()
while True:
    print("========== EMPLOYEE PAYROLL MANAGEMENT SYSTEM ==========")

    print("1. Add Employee")  
    print("2. Update Employee")
    print("3. Display All Employees")
    print("4. Department-wise Employee Report")
    print("5. Salary Increment")
    print("6. Display Highest Paid Employee")
    print("7. Display Employees Above Average Salary")
    print("8. Exit")
    choice=int(input("Enter your choice"))
    match choice:
        case 1:
           emp_id=int(input("Enter Employee ID:"))
           emp_name=input("Enter Employee name:")
           department=input("Enter Department name:")
           salary=float(input("Enter salary"))
           experience=int(input("Enter Experinec:"))
           employee=Employee(emp_id,emp_id,department,salary,experience)
           service.add_employee(employee)
        case 2:
           emp_id=int(input("Enter Employee ID:"))
           emp_name=input("Enter Employee name:")
           department=input("Enter Department name:")
           salary=float(input("Enter salary"))
           experience=int(input("Enter Experinec:"))
           employee=Employee(emp_id,emp_id,department,salary,experience)
           service.update_employee(employee)
        case 3:
            service.get_employee_simple()
        case 4:
            service.get_employee()
        case 6:
            service.get_highest_employee()
        case 7:
           service.get_average_employee() 
        case 8:
            print("Exit")