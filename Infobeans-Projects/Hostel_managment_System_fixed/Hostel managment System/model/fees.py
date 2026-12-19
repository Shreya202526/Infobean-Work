class Fees:
    def __init__(self,student_id,amount,payment_date=None,payment_status="pending",fee_id=None):
        self.fee_id=fee_id
        self.student_id=student_id
        self.amount=amount
        self.payment_date=payment_date
        self.payment_status=payment_status