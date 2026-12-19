from database.connection import Database
class EmployeeDao:
    def saveemployee(self,employee):
        print("DAO:saving employee")
        print("ID:",employee.id)
        print("Name:",employee.name)
        print("Salary:",employee.salary)
        db=Database()
        db.connect()