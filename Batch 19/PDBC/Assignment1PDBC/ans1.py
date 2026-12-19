import mysql.connector as db


mydb = db.connect(
     host="localhost",
        user="root",
        password="Shreya@123",
        database="as1pdbc",
        port=3306,
        connection_timeout=10,
        autocommit=True,
        
)


print("Connection Established Successfully!")

if mydb.is_connected():
    print("MySQL Database Connected!")
    cursor=mydb.cursor()
    while True:
         
     print("====STUDENT MANAGEMENT SYSTEM====")
     print("1.Add Student")
     print("2.Display All Students")
     print("3.Search Student by name")
     print("4.Update Student Fees")
     print("5.Delete Student")
     print("6.Exit")
     choice=int(input("Enter your choice: "))
     match choice:
        case 1:
           sid=int(input("Enter the id of students: "))
           sname=input("Enter the name of student: ")
           course=input("Enter the Course: ")
           fees=int(input("Enter the fees: "))
           city=input("Enter the city: ")
           query="insert into student_pdbc(sid,sname,course,fees,city) values(%s,%s,%s,%s,%s)"
           cursor.execute(query,(sid,sname,course,fees,city))
           mydb.commit()
           print("insertion done")
        case 2:
           cursor.execute("select * from student_pdbc")
           for row in cursor:
              print(row)
           print("Done")
        case 3:
           name =input("Enter student name")
           query="select * from student_pdbc where sname like %s " 
           pattern = "%" + name + "%"
           cursor.execute(query, (pattern,))
           records = cursor.fetchall()
           print(records)
        case 4:
           id=int(input("enter id:"))
           student_fees=int(input("Enter the updated fees:"))
           query="update student_pdbc set fees=%s where id=%s"
           cursor.execute(query,(student_fees,id))
           mydb.commit()
           print("Student fees updated Successfully")
           
        case 5:
            sid = int(input("Enter Student ID: "))

            query = """
            DELETE FROM student_pdbc
            WHERE sid = %s
            """

            cursor.execute(query, (sid,))
            mydb.commit()

            if cursor.rowcount > 0:
                print("Student deleted successfully.")
            else:
                print("Student ID not found.")


        case 6:
            print("Thank you for using Student Management System.")
            break

        case _:
            print("Invalid choice! Please enter 1 to 6.")

cursor.close()
mydb.close()

print("Database connection closed.")

