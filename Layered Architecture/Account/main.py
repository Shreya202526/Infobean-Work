from model.Account import Account
from service.accountservice import AccountService


service=AccountService()
while True:
    print("1.Add Account")
    print("2.Display Accounts ")
    print("3.Search Account by ID")
    print("4.update Account")
    print("5.delete Account")
    print("6 Exit")
    choice=int(input("Enter your choice: "))
    match choice:
        case 1:
            account_no=int(input("Enter ID: "))
            holder_name=input("Enter Name: ")
            balance=float(input("Enter Salary: "))
            account_type=input("Enter Account Type: ")
            account=Account(account_no, holder_name, balance, account_type)
            service.add_account(account)
        case 2:
            service.get_account()
        case 3:
            id=int(input("enter id:"))
            service.search_by_id(id)
        case 4:
            account_no=int(input("Enter ID: "))
            holder_name=input("Enter Name: ")
            balance=float(input("Enter Salary: "))
            account=Account(account_no, holder_name, balance)
            service.update_account(account)
        case 5:
            account_no=int(input("enter id:"))
            service.delete_account(account_no)