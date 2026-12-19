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

Average Salary: 57500.00'''



n=int(input("Enter the number of Employee:"))
for i in range(n):
    EmployeeID=int(input("Enter The Roll no:"))
    EmployeeName=input("Enter Employee Name: ")
    Department=input("Enter Department: ")
    Salary=int(input("Enter Salary:"))
    with open("employee.txt","a") as f:
        f.write(f"{EmployeeID},{EmployeeName},{Department},{Salary}\n")

with open("employee.txt","r") as f:
    total=0
    t_salary=0
    print("------------------------------")
    for line in f:
        total+=1
        parts=line.strip().split(",")
        t_salary+=int(parts[3])
        if int(parts[3])>50000:
          print(f"{parts[0]}  {parts[1]}  {parts[2]}  {parts[3]}")
    avg=t_salary/total
    print(avg)