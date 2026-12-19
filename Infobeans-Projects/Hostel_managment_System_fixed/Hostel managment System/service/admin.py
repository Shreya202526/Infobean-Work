from dao.admindao import AdminDAO


class AdminService:

    def __init__(self):
        self.admindao = AdminDAO()


    # Admin Registration
    def add_admin(self, admin):

        if not admin.admin_name:
            print("Admin name is required!")
            return

        if not admin.username:
            print("Username is required!")
            return

        if not admin.password:
            print("Password is required!")
            return

        self.admindao.add_admin(admin)


    # Admin Login
    def admin_login(self, username, password):

        if not username or not password:
            print("Username and password are required!")
            return False

        admin = self.admindao.admin_login(username, password)

        if admin:
            print("Admin Login Successfully!")
            return True

        else:
            print("Invalid Username or Password!")
            return False