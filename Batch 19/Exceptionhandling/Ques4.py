'''Q4. BANK ACCOUNT MANAGEMENT SYSTEM

Scenario:
A bank wants to develop a simple Python-based application to manage customer
bank accounts.

The application must handle invalid transactions using custom exceptions.

Create a class named BankAccount with the following attributes:

1. account_number
2. account_holder
3. balance

Create the following custom exceptions:

1. InsufficientBalanceException
2. NegativeDepositException
3. InvalidWithdrawalException
4. InvalidAmountException

## Requirements:

Create the following methods:

1. deposit(amount)
2. withdraw(amount)
3. check_balance()
4. display_account_details()

## deposit(amount):

1. If the deposit amount is negative, raise:

   NegativeDepositException: Deposit amount cannot be negative

2. If the deposit amount is zero, raise:

   InvalidAmountException: Deposit amount must be greater than zero

3. Otherwise, add the amount to the account balance.

4. Display the updated balance.

## withdraw(amount):

1. If the withdrawal amount is negative, raise:

   InvalidWithdrawalException: Withdrawal amount cannot be negative

2. If the withdrawal amount is zero, raise:

   InvalidAmountException: Withdrawal amount must be greater than zero

3. If the withdrawal amount is greater than the available balance, raise:

   InsufficientBalanceException: Insufficient balance

4. Otherwise, deduct the amount from the balance.

5. Display the updated balance.

## MENU:

The program should be menu-driven.

Display the following menu repeatedly:

================================
BANK ACCOUNT SYSTEM
===================

1. Deposit
2. Withdraw
3. Check Balance
4. Display Account Details
5. Exit

Enter your choice:

## Functional Requirements:

Option 1:
Ask the user for the deposit amount and perform the deposit operation.

Option 2:
Ask the user for the withdrawal amount and perform the withdrawal operation.

Option 3:
Display the current account balance.

Option 4:
Display:

Account Number:
Account Holder:
Available Balance:

Option 5:
Display:

Thank you for using Bank Account System

For invalid menu choices, display:

Invalid choice

## Exception Handling:

Every transaction must be handled using try-except.

The program should NOT terminate when an exception occurs.

After displaying the exception message, the menu should be displayed again.

## Sample Execution:

Enter Account Number:
ACC101

Enter Account Holder:
Rahul

Enter Initial Balance:
10000

================================
BANK ACCOUNT SYSTEM
===================

1. Deposit
2. Withdraw
3. Check Balance
4. Display Account Details
5. Exit

Enter your choice:
1

Enter deposit amount:
5000

Deposit successful.
Available Balance: 15000

Enter your choice:
2

Enter withdrawal amount:
3000

Withdrawal successful.
Available Balance: 12000

Enter your choice:
2

Enter withdrawal amount:
20000

InsufficientBalanceException: Insufficient balance

Enter your choice:
1

Enter deposit amount:
-500

NegativeDepositException: Deposit amount cannot be negative

Enter your choice:
3

Available Balance: 12000

Enter your choice:
4

Account Number: ACC101
Account Holder: Rahul
Available Balance: 12000

Enter your choice:
5

Thank you for using Bank Account System'''

class InsufficientBalanceException(Exception):
    pass
class NegativeDepositException(Exception):
    pass
class InvalidWithdrawalException(Exception):
    pass
class InvalidAmountException(Exception):
    pass
class BankAccount:
    def __init__(self,account_number,account_holder,balance):
        self.account_number=account_number
        self.account_holder=account_holder
        self.balance=balance
    def withdraw(self,amount):
        if amount<0:
            raise InvalidWithdrawalException("Withdrawal amount cannot be negative")
        elif amount==0:
            raise  InvalidAmountException("Withdrawal amount must be greater than zero")
        elif amount>self.balance:
            raise InsufficientBalanceException("Insufficient balance")
        else:
            self.balance=self.balance-amount

    def deposit(self,amount):
        if amount<0:
            raise NegativeDepositException("Deposit amount cannot be negative")
        elif amount==0:
            raise  InvalidAmountException("Deposit amount must be greater than zero")
        else:
            self.balance=self.balance+amount
            

    def check_balance(self):
        print("Available Balance:",self.balance)
    def display_account_details(self):
        print("Account Number:",self.account_number)
        print("Account Holder:",self.account_holder)
        print("Available Balance:",self.balance)
account_number=input("Enter Account Number:")
account_holder=input("Enter Account Holder:")
balance=int(input("Enter Initial Balance:"))
acc1=BankAccount(account_number,account_holder,balance)


while True:
    print("================================")
    print("BANK ACCOUNT SYSTEM")
    print("===================")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Display Account Details")
    print("5. Exit")
    choice=int(input("Enter your choice:"))
    match choice:
        case 1:
            amount=int(input("Enter deposit amount:"))
            try:
                acc1.deposit(amount)
                print("Deposit successful.")
                acc1.check_balance()
            except (NegativeDepositException, InvalidAmountException) as e:
                print(f"{type(e).__name__}: {e}")
        case 2:
            amount=int(input("Enter withdrawal amount:"))
            try:
                acc1.withdraw(amount)
                print("Withdrawal successful.")
                acc1.check_balance()
            except (InvalidWithdrawalException, InvalidAmountException,
                    InsufficientBalanceException) as e:
                print(f"{type(e).__name__}: {e}")
        case 3:
            acc1.check_balance()
        case 4:
            acc1.display_account_details()
        case 5:
            print("Thank you for using Bank Account System")
            break
        case _:
            print("Invalid choice")
