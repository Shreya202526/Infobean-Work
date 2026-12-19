import mysql.connector as db

class Product_Inventory:
   def __init__(self):   
     self.mydb = db.connect(
     host="localhost",
        user="root",
        password="Shreya@123",
        database="as1pdbc",
        port=3306,
        connection_timeout=10,
        autocommit=True,
     )
     self.cursor = self.mydb.cursor()
     print("Database Connected Successfully!")



   def add_product(self):
          pid=int(input("Enter Product ID: "))
          pname=input("Enter Product Name: ")
          category=input("Enter category: ")
          price=int(input("Enter Price: "))
          quantity=int(input("Enter Quantity: "))
          query="insert into product_pdbc(pid,pname,category,price,quantity) values(%s,%s,%s,%s,%s)"
          self.cursor.execute(query,(pid,pname,category,price,quantity))
          self.mydb.commit()
          print("insertion done") 

   def display_product(self):
     self.cursor.execute("select * from product_pdbc")
     for row in self.cursor:
         print(row)
     print("Done")


   def search_product(self):

        name = input("Enter Product Name: ")
        query = "SELECT * FROM product_pdbc WHERE sname LIKE %s"
        pattern = "%" + name + "%"
        self.cursor.execute(query, (pattern,))
        records = self.cursor.fetchall()
        for row in records:
            print(row)

   def update_price(self):
        pid = int(input("Enter Product ID: "))
        price = int(input("Enter Updated Price: "))
        query = "UPDATE product_pdbc SET fees=%s WHERE sid=%s"
        self.cursor.execute(query, (price,pid))
        self.mydb.commit()
        if self.cursor.rowcount > 0:
            print("Fees Updated Successfully!")
        else:
            print("Student Not Found!")

   def delete_product(self):
        pid = int(input("Enter Student ID: "))
        query = "DELETE FROM product_pdbc WHERE sid=%s"
        self.cursor.execute(query, (pid,))
        self.mydb.commit()
        if self.cursor.rowcount > 0:
            print("Student Deleted Successfully!")
        else:
            print("Student Not Found!")

   def menu(self):

        while True:

            print("\n===== PRODUCT INVENTORY SYSTEM =====")
            print("1. Add product")
            print("2. Display All products")
            print("3. Search Product")
            print("4. Update Product price")
            print("5. Delete Product")
            print("6. Exit")

            choice = int(input("Enter your choice: "))

            match choice:

                case 1:
                    self.add_product()

                case 2:
                    self.display_product()

                case 3:
                    self.search_product()

                case 4:
                    self.update_price()

                case 5:
                    self.delete_product()

                case 6:
                    print("Thank You!")
                    break

                case _:
                    print("Invalid Choice!")


    # 8. Close Connection
   def close_connection(self):

        self.cursor.close()
        self.mydb.close()

        print("Database Connection Closed!")


# Main Program

obj = Product_Inventory()

try:
    obj.menu()
finally:
    obj.close_connection()

     