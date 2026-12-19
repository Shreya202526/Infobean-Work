from dao.employeedao import Dao
from model.Employee import Employee
class Employeeservice:
    def add_employee(self,employee):
        if employee.emp_id<0:
            print("Id cannot be negative")
            return
        dao=Dao()
        dao.add_employee(employee)
    def update_employee(self,employee):
        emp=Dao()
        affectedrow=emp.update_employee(employee)
        if affectedrow>0:
            print("Updated data successfully")

    def get_employee(self):
        emp=Dao()
        employees=emp.get_employees()
        if employees is not None:
            for employee in employees:
                print(employee[0] ,employee[1],employee[2] ,employee[3],employee[4])

    def get_highest_employee(self):
        emp=Dao()
        employees=emp.get_highest_employees()
        if employees is not None:
            for employee in employees:
                print("Employee ID:",employee[0])
                print("Employee Name:",employee[1])
                print("Employee Department:",employee[2])
                print("Employee salary:",employee[3])
                print("Employee Experience: ",employee[4])
                

    def get_average_employee(self):
        emp=Dao()
        employees=emp.get_average_employees()
        if employees is not None:
            for employee in employees:
                print("Employee ID:",employee[0])
                print("Employee Name:",employee[1])
                print("Employee Department:",employee[2])
                print("Employee salary:",employee[3])
                print("Employee Experience: ",employee[4])
    def get_employee_simple(self):
            emp=Dao()
            employees=emp.get_employees()
            if employees is not None:
                for employee in employees:
                    print(employee[0] ,employee[1],employee[2] ,employee[3],employee[4])
    