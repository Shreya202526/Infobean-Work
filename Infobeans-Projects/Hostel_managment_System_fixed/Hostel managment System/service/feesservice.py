
from dao.feesdao import FeeDao


class FeeService:

    def __init__(self):
        self.dao = FeeDao()

    # 1. Add Fee
    def add_fee(self, fee):

        if fee.student_id <= 0:
            print("Invalid Student ID!")
            return

        if fee.amount <= 0:
            print("Fee Amount must be greater than zero!")
            return

        result = self.dao.add_fee(fee)

        if result:
            print("Fee Added Successfully!")

    # 2. Display All Fees
    def display_all_fees(self):

        result = self.dao.display_fees()

        if not result:
            print("No Fee Records Found!")
            return

        for fee in result:
            print("--------------------------------")
            print("Fee ID       :", fee[0])
            print("Student ID   :", fee[1])
            print("Amount       :", fee[2])
            print("Payment Date :", fee[3])
            print("Status       :", fee[4])

    # 3. Search Fee By ID
    def search_fee_by_id(self, fee_id):

        result = self.dao.search_fee_by_id(fee_id)

        if not result:
            print("Fee Record Not Found!")
            return

        print("\n========== FEE DETAILS ==========")
        print("Fee ID       :", result[0])
        print("Student ID   :", result[1])
        print("Amount       :", result[2])
        print("Payment Date :", result[3])
        print("Status       :", result[4])

    # 4. Update Fee
    def update_fee(self, fee):

        if fee.amount <= 0:
            print("Invalid Fee Amount!")
            return

        result = self.dao.update_fee(fee)

        if result:
            print("Fee Updated Successfully!")
        else:
            print("Fee ID Not Found!")

    # 5. Delete Fee
    def delete_fee(self, fee_id):

        result = self.dao.delete_fee(fee_id)

        if result:
            print("Fee Deleted Successfully!")
        else:
            print("Fee ID Not Found!")

    # 6. Pay Fee
    def pay_fee(self, fee_id):

        result = self.dao.pay_fee(fee_id)

        if result:
            print("Fee Paid Successfully!")
        else:
            print("Fee Not Found or Already Paid!")

    # 7. View Student Fee Details
    def student_fee_details(self, student_id):

        result = self.dao.student_fee_details(student_id)

        if not result:
            print("No Fee Details Found!")
            return

        print("\n========== STUDENT FEE DETAILS ==========")

        for fee in result:
            print("--------------------------------")
            print("Fee ID       :", fee[0])
            print("Student ID   :", fee[1])
            print("Student Name :", fee[2])
            print("Amount       :", fee[3])
            print("Payment Date :", fee[4])
            print("Status       :", fee[5])

    # 8. View Pending Fees
    def display_pending_fees(self):

        result = self.dao.display_pending_fees()

        if not result:
            print("No Pending Fees Found!")
            return

        total_pending = 0

        print("\n========== PENDING FEES ==========")

        for fee in result:
            print("--------------------------------")
            print("Fee ID       :", fee[0])
            print("Student ID   :", fee[1])
            print("Student Name :", fee[2])
            print("Amount       :", fee[3])
            print("Payment Date :", fee[4])
            print("Status       :", fee[5])

            total_pending += fee[3]

        print("--------------------------------")
        print("Total Pending Amount:", total_pending)
