from database.connection import Database


class AdminDAO:

    # Admin Registration
    def add_admin(self, admin):

        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = """
        INSERT INTO admin
        (admin_name, username, password)
        VALUES (%s, %s, %s)
        """

        values = (
            admin.admin_name,
            admin.username,
            admin.password
        )

        cursor.execute(query, values)
        connection.commit()

        cursor.close()
        connection.close()

        print("Admin registered successfully!")


    # Admin Login
    def admin_login(self, username, password):

        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = """
        SELECT * FROM admin
        WHERE username = %s AND password = %s
        """

        cursor.execute(query, (username, password))

        result = cursor.fetchone()

        cursor.close()
        connection.close()

        return result