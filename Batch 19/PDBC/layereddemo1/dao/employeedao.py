from database.connection import Database

class Employeedao:
    def get_employee(self):
        print("DAO:getting employee data")
        db=Database()
        db.connect()
