from database.connection import Database
from model.Account import Account
class Dao:
    def add_account(self,account):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        query="insert into account (account_no, holder_name, balance, account_type) values(%s,%s,%s,%s)"
        values=(account.account_no, account.holder_name, account.balance, account.account_type)
        cursor.execute(query,values)
        connection.commit()
        cursor.close()
        connection.close()
        print("Data Added Successfully")
    def get_account(self):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        query="select account_no, holder_name, balance, account_type from account"
        cursor.execute(query)
        data=cursor.fetchall()
        accounts=[]
        for row in data:
             account=Account(row[0],row[1],row[2],row[3])
             accounts.append(account)
        cursor.close()
        connection.close()
        return accounts
    def search_by_id(self,id):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        query="select account_no, holder_name, balance, account_type from account where account_no=%s"
        cursor.execute(query,(id,))
        data=cursor.fetchone()
        cursor.close()
        connection.close()
        if data is not None:
          account=Account(data[0],data[1],data[2],data[3])
          return account
        return None 
    def update_account(self,account):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        
        query="update account set holder_name=%s,balance=%s where account_no=%s"
        values=(account.holder_name,account.balance,account.account_no)
        cursor.execute(query,values)
        affectedrows=cursor.rowcount
        cursor.close()
        connection.close()
        return affectedrows
    def delete_account(self,account_no):
        db=Database()
        connection=db.connect()
        cursor=connection.cursor()
        query="delete from account where account_no=%s"
        cursor.execute(query,(account_no,))
        affectedrows=cursor.rowcount
        cursor.close()
        connection.close()
        return affectedrows