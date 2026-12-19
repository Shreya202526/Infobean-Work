from dao.accountdao import Dao
from model.Account import Account
class AccountService:
    def add_account(self,account):
        if account.account_no<=0:
            print("Account must be positive")
            return
        if account.holder_name.strip()=="":
            print("Employee name cannot be empty")
            return
        dao=Dao()
        dao.add_account(account)


    def get_account(self):
        dao=Dao()
        accounts=dao.get_account()
        if len(accounts)==0:
            print("No data found")
            return
        for account in accounts:
            print(account.account_no)
            print(account.holder_name)
            print(account.balance)
            print(account.account_type)


    def search_by_id(self,id):
        dao=Dao()
        account=dao.search_by_id(id)
        if account is None:
            print("Employee Not found")
        else:
            print(account.account_no)
            print(account.holder_name)
            print(account.balance)
            print(account.account_type)

    def update_account(self,account):
        dao=Dao()
        if account.holder_name.strip()=="":
          print("holder name can  not empty")
          return  
        affectedrow=dao.update_account(account)
        if affectedrow>0:
            print("employee updated successfully")
        else:
            print("employee not found")
    def delete_account(self,account_no):
        dao=Dao()
        affectedrow=dao.delete_account(account_no)
        if affectedrow>0:
            print("employee deleted successfully")
        else:
            print("employee not found")
            
            
        