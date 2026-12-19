from database.connection import Database
from model.student import Student
class Dao:
    def Add_Student(self,student):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        query="insert into student_pdbc(roll_no,name,age,marks)values(%s,%s,%s,%s)"
        values=(student.rollno,student.name,student.age,student.marks)
        cursor.execute(query,values)
        connection.commit()
        cursor.close()
        connection.close()

    def display_all_student(self):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        query="Select roll_no,name,age,marks from student_pdbc"
        cursor.execute(query)
        records=cursor.fetchall()
        students=[]
        for row in records:
            students.append(row)
            cursor.close()
            connection.close()
        return students
    def search_by_name(self,name):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        query="select roll_no,name,age,marks from student_pdbc where name=%s"
        cursor.execute(query,(name,))
        row=cursor.fetchone()
        cursor.close()
        connection.close()
        if row is not None:
            student=Student(row[0],row[1],row[2],row[3])
            return student
        return None
        
    