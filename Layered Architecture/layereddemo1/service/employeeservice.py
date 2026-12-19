from dao.employeedao import Employeedao
class Employeeservice:
    def getemployee(self):
        print("Service:processing employee request")
        dao=Employeedao()
        dao.get_employee()