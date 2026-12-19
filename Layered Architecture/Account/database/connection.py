import mysql.connector as db
class Database:
    def connect(self):
        connection=db.connect(
            host="localhost",
            user="root",
            password="Shreya@123",
            database="pdbcpractise")
        return connection 