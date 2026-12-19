'''=========================================================
ASSIGNMENT 2: EMPLOYEE MANAGEMENT SYSTEM
=========================================================

--------
A company wants to maintain employee details, departments,
salaries, and cities using Python PDBC.

TABLE STRUCTURE
===============

Table Name: employee_pdbc

Column       Data Type
--------------------------------
eid          INT PRIMARY KEY
ename        VARCHAR(50)
department   VARCHAR(40)
salary       DECIMAL(10,2)
city         VARCHAR(30)


SAMPLE DATA
===========

eid   ename    department    salary      city
----------------------------------------------------
201   Amit     IT            45000.00    Indore
202   Priya    HR            40000.00    Bhopal
203   Rahul    IT            55000.00    Indore
204   Neha     Finance       50000.00    Ujjain
205   Karan    IT            60000.00    Indore


MENU
====

===== EMPLOYEE MANAGEMENT SYSTEM =====
1. Add Employee
2. Display All Employees
3. Search Employee by Name
4. Update Employee Salary
5. Delete Employee
6. Exit

Enter your choice:


TASK 1: ADD EMPLOYEE
====================

INPUT
-----
Enter your choice: 1
Enter Employee ID: 206
Enter Employee Name: Anjali
Enter Department: HR
Enter Salary: 42000
Enter City: Dewas

OUTPUT
------
Employee inserted successfully.


TASK 2: DISPLAY ALL EMPLOYEES
=============================

INPUT
-----
Enter your choice: 2

OUTPUT
------
ID    Name      Department    Salary      City
----------------------------------------------------
201   Amit      IT            45000.00    Indore
202   Priya     HR            40000.00    Bhopal
203   Rahul     IT            55000.00    Indore
204   Neha      Finance       50000.00    Ujjain
205   Karan     IT            60000.00    Indore
206   Anjali    HR            42000.00    Dewas


TASK 3: SEARCH EMPLOYEE BY NAME USING LIKE
==========================================

INPUT
-----
Enter your choice: 3
Enter name to search: ra

OUTPUT
------
Matching employees:

ID    Name      Department    Salary      City
----------------------------------------------------
203   Rahul     IT            55000.00    Indore
205   Karan     IT            60000.00    Indore

NOTE
----
Use:
WHERE ename LIKE %s

Pass:
'%' + search_name + '%'


TASK 4: UPDATE EMPLOYEE SALARY
=============================

INPUT
-----
Enter your choice: 4
Enter Employee ID: 201
Enter New Salary: 48000

OUTPUT
------
Employee salary updated successfully.


TASK 5: DELETE EMPLOYEE
=======================

INPUT
-----
Enter your choice: 5
Enter Employee ID: 202

OUTPUT
------
Employee deleted successfully.


TASK 6: EXIT
============

INPUT
-----
Enter your choice: 6

OUTPUT
------
Thank you for using Employee Management System.
'''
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
         
     print("====EMPLOYEE MANAGEMENT SYSTEM====")
     print("1.Add Employee")
     print("2.Display All Employeess")
     print("3.Search Employee by name")
     print("4.Update  salary")
     print("5.Delete Employee")
     print("6.Exit")
     choice=int(input("Enter your choice: "))
     match choice:
        case 1:
           eid=int(input("Enter the id of employee: "))
           ename=input("Enter the name of employee: ")
           department=input("Enter the Department: ")
           salary=int(input("Enter the salary: "))
           city=input("Enter the city: ")
           query="insert into employee_pdbc(eid,ename,department,salary,city) values(%s,%s,%s,%s,%s)"
           cursor.execute(query,(eid,ename,department,salary,city))
           mydb.commit()
           print("insertion done")
        case 2:
           cursor.execute("select * from employee_pdbc")
           for row in cursor:
              print(row)
           print("Done")
        case 3:
           name =input("Enter Employee name")
           query="select * from employee_pdbc where ename like %s " 
           pattern = "%" + name + "%"
           cursor.execute(query, (pattern,))
           records = cursor.fetchall()
           print(records)
        case 4:
           id=int(input("enter id:"))
           salary=int(input("Enter the updated fees:"))
           query="update employee_pdbc set fees=%s where id=%s"
           cursor.execute(query,salary,id)
           mydb.commit()
           print("Student fees updated Successfully")
           
        case 5:
            eid = int(input("Enter Student ID: "))

            query = """
            DELETE FROM student_pdbc
            WHERE sid = %s
            """

            cursor.execute(query, (eid,))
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






