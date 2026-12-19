from database.connection import Database

class FeeDao:
    def add_fee(self,fee):
            db = Database()
            connection = db.connect()
            cursor = connection.cursor()
            query = """
            insert into fee
            (student_id,amount,payment_date,payment_status)
            values
            (%s,%s,%s,%s)"""
    
            values = (fee.student_id,fee.amount,fee.payment_date,fee.payment_status)
    
    
            cursor.execute(query,values)
            connection.commit()
            cursor.close()
            connection.close()
            return True
    def display_fees(self):
            db = Database()
            connection = db.connect()
            cursor = connection.cursor()
            query = """
            select * from fee"""
            cursor.execute(query)
            result=cursor.fetchall()
            connection.commit()
            cursor.close()
            connection.close()
            
            return result
    def search_fee_by_id(self, fee_id):

        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = """
        SELECT * FROM fee
        WHERE fee_id = %s
        """

        cursor.execute(query, (fee_id,))
        result = cursor.fetchone()

        cursor.close()
        connection.close()

        return result

    def update_fee(self, fee):

        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = """
        UPDATE fee
        SET amount = %s
        WHERE fee_id = %s
        """

        values = (
            fee.amount,
            fee.fee_id
        )

        cursor.execute(query, values)
        connection.commit()

        result = cursor.rowcount

        cursor.close()
        connection.close()

        return result

    # 5. Delete Fee
    def delete_fee(self, fee_id):

        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = """
        DELETE FROM fee
        WHERE fee_id = %s
        """

        cursor.execute(query, (fee_id,))
        connection.commit()

        result = cursor.rowcount

        cursor.close()
        connection.close()

        return result

    def pay_fee(self, fee_id):

        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = """
        UPDATE fee
        SET payment_status = 'Paid',
            payment_date = CURDATE()
        WHERE fee_id = %s
        AND payment_status = 'Pending'
        """

        cursor.execute(query, (fee_id,))
        connection.commit()

        result = cursor.rowcount

        cursor.close()
        connection.close()

        return result

    
    def student_fee_details(self, student_id):

        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = """
        SELECT
            f.fee_id,
            s.student_id,
            s.name,
            f.amount,
            f.payment_date,
            f.payment_status
        FROM fee f
        INNER JOIN Student s
        ON f.student_id = s.student_id
        WHERE f.student_id = %s
        """

        cursor.execute(query, (student_id,))
        result = cursor.fetchall()

        cursor.close()
        connection.close()

        return result


    def display_pending_fees(self):

        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = """
        SELECT
            f.fee_id,
            s.student_id,
            s.name,
            f.amount,
            f.payment_date,
            f.payment_status
        FROM fee f
        INNER JOIN Student s
        ON f.student_id = s.student_id
        WHERE f.payment_status = 'Pending'
        """

        cursor.execute(query)
        result = cursor.fetchall()

        cursor.close()
        connection.close()

        return result