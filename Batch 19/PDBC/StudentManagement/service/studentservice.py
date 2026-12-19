from dao.studentdao import Dao
class Studentservice:
    def addestudent(self,student):
            if student.rollno<=0:
                print("Employee id must be positive")
                return 
            if student.name.strip()=="":
                print("Employee name cannot be empty")
                return
            dao=Dao()
            dao.Add_Student(student)
    def displayallstudent(self):
         
            dao=Dao()
            students=dao.display_all_student()
            if len(students)==0:
                print("No employee found")
                return 
            for student in students:
                print("Roll no:",student[0])
                print("Name",student[1])
                print("Age:",student[2])
                print("Marks:",student[3])

    def getbyname(self,student):
         dao=Dao()
         student=dao.search_by_name(student)
         if student is None:
            print("Employee Not found")
         else:
            print("Roll no:",student.name)
            print("Name",student.rollno)
            print("Age:",student.age)
            print("Marks:",student.marks)