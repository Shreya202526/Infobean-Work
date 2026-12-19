from database.connection import Database

class Dao:
    def add_employee(self,employee):
        dao=Database()
        connection=dao.connect()
        cursor=connection.cursor()
        query="insert into employee(emp_id,emp_name,department,salary,experience)values(%s,%s,%s,%s,%s)"
        values=(employee.emp_id,employee.emp_name,employee.department,employee.salary,employee.experience)
        cursor.execute(query,values)
        connection.commit()
        cursor.close()
        connection.close()
        print("Data Added Successfully")

    def update_employee(self,employee):
            dao=Database()
            connection=dao.connect()
            cursor=connection.cursor()
            query="update employee emp_name=%s,salary=%s where id=%s"
            values=(employee.emp_name,employee.salary,employee.emp_id)
            cursor.execute(query,values)
            affectedrows=cursor.rowcount()
            connection.commit()
            cursor.close()
            connection.close()
            return affectedrows

    def get_employees(self):
         dao=Database()
         connection=dao.connect()
         cursor=connection.cursor()
         query="select emp_id,emp_name,department,salary,experience from employee order by salary asc"
         cursor.execute(query)
         data=cursor.fetchall()
         employees=[]
         for i in data:
              employee=(i[0],i[1],i[2],i[3],i[4])
              employees.append(employee)
         cursor.close()
         connection.close()
         return employees
    def get_highest_employees(self):
         dao=Database()
         connection=dao.connect()
         cursor=connection.cursor()
         query="select emp_id,emp_name,department,salary,experience from employee where salary=(select max(salary) from employee)"
         cursor.execute(query)
         data=cursor.fetchall()
         employees=[]
         for i in data:
              employee=(i[0],i[1],i[2],i[3],i[4])
              employees.append(employee)
         cursor.close()
         connection.close()
         return employees  
    def get_average_employees(self):
         dao=Database()
         connection=dao.connect()
         cursor=connection.cursor()
         query="select emp_id,emp_name,department,salary,experience from employee where salary>(select avg(salary) from employee)"
         cursor.execute(query)
         data=cursor.fetchall()
         employees=[]
         for i in data:
              employee=(i[0],i[1],i[2],i[3],i[4])
              employees.append(employee)
         cursor.close()
         connection.close()
         return employees  
    def get_employees_simple(self):
         dao=Database()
         connection=dao.connect()
         cursor=connection.cursor()
         query="select emp_id,emp_name,department,salary,experience from employee6"
         cursor.execute(query)
         data=cursor.fetchall()
         employees=[]
         for i in data:
              employee=(i[0],i[1],i[2],i[3],i[4])
              employees.append(employee)
         cursor.close()
         connection.close()
         return employees