from service.studentservice import Studentservice
from model.student import Student
service=Studentservice()


print("Welcome to Student management")
while True:
    print("1.Add Student")
    print("2.Get All Student")
    print("3.Get Student By Name")
    print("4.get Delete By name")
    print("5.delete student")
    print("6.Exit")
    choice=int(input("Enter Your choice: "))
    match choice:
        case 1:
            rollno=int(input("Enter rollno "))
            name=input("Enter Name: ")
            age=int(input("Enter Age: "))
            marks=int(input("Enter Marks: "))
            student=Student(rollno,name,age,marks)
            service.addestudent(student)

            print("Data Added Successfully")
        case 2:
            service.displayallstudent()
        case 3:
            name=input("Enter name for Search: ")
            service.getbyname(name)
        case 4:
            pass
        case 5:
            pass
        case 6:
            print("thankyou for visiting")
        case __:
            print("Invalid Choice")