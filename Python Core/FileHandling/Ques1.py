'''2. Employee Salary Report

A company stores employee salary information in employees.txt.

Each record contains:

EmployeeID,EmployeeName,Department,Salary
Task

Write a Python program to:

Accept employee details.
Store them in the file.
Read the file.
Display employees whose salary is greater than ₹50,000.
Calculate the average salary.
Sample Input
Enter number of employees: 4

101,Ajay,IT,65000
102,Ravi,HR,45000
103,Priya,IT,72000
104,Amit,Sales,48000
Expected Output
Employees with Salary > 50000
--------------------------------
101  Ajay   IT       65000
103  Priya  IT       72000

Average Salary: 57500.00
'''



n=int(input("Enter the number of Student:"))
for i in range(n):
    rollno=int(input("Enter The Roll no:"))
    StudentName=input("Enter Student Name: ")
    Status=input("Enter Status: ")
    with open("attendence.txt","a") as f:
        f.write(f"{rollno},{StudentName},{Status}\n")

with open("attendence.txt","r") as f:
    total=0
    present=0
    for line in f:
        total+=1
        parts=line.strip().split(",")
        if parts[2]=="present":
            present+=1
    print("Total Students:",total)
    print("Present student:",present)
    print("Absent student ",total-present)
    print("Attendence percentage:",(present/total)*100,"%")
