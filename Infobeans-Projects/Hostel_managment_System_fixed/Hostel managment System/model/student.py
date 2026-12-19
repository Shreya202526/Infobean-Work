class Student:
    def __init__(self,name, age, gender, phone,address,student_id=None):
        self.student_id=student_id
        self.name=name
        self.age=age
        self.gender=gender
        self.phone=phone
        self.address=address