from service.employeeservice import EmployeeService
from model.Employee import Employee
print("Welcome")
employee=Employee(101,'Shreya',40000)
service=EmployeeService()
service.addemployee(employee)