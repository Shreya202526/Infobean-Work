from dao.employeedao import EmployeeDao
class EmployeeService:
    def addemployee(self,employee):
        print("Service:processing employee")
        service=EmployeeDao()
        service.saveemployee(employee)