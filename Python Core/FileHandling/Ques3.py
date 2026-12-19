'''3. Online Shopping Order History

An e-commerce company maintains order information in orders.txt.

Each order contains:

OrderID,CustomerName,Product,Quantity,Price
Task

Write a program to:

Accept order details.
Store them in the file.
Read the file.
Calculate total amount for each order.
Display the order having the highest total amount.

Formula:

Total Amount = Quantity × Price
Sample Input
Enter number of orders: 3

O101,Rahul,Laptop,1,55000
O102,Priya,Mouse,3,800
O103,Amit,Keyboard,2,1500
Expected Output
Order Details
--------------------------------
O101 Rahul Laptop   Quantity: 1 Total: 55000
O102 Priya Mouse    Quantity: 3 Total: 2400
O103 Amit Keyboard  Quantity: 2 Total: 3000

Highest Order:
Order ID: O101
Customer: Rahul
Total Amount: 55000
================
'''


n=int(input("Enter the number of order: "))
for i in range(n):
    order_id=int(input("Enter the Order ID: "))
    CustomerName=input("Enter the Customer Name: ")
    product=int(input("Enter the number of Product: "))
    quantity=int(input("Enter the number of Quantity: "))
    price=int(input("Enter the number of Price: "))
    with open("orders.txt","a") as f:
        f.write(f"{order_id},{CustomerName},{product},{quantity},{price}")
with open("orders.txt","r") as f:
    highest_order=None
    highest_total=0
    for line in f:
        data=line.strip().split(",")
        order_id = data[0]
        customer_name = data[1]
        product = data[2]
        quantity = int(data[3])
        price = float(data[4])

        total = quantity * price

        print(
            f"{order_id} {customer_name} {product} "
            f"Quantity: {quantity} Total: {total:g}"
        )

        # Step 3: Find the highest order
        if highest_order is None or total > highest_total:
            highest_total = total
            highest_order = (order_id, customer_name, total)

if highest_order is not None:
    print("\nHighest Order:")
    print(f"Order ID: {highest_order[0]}")
    print(f"Customer: {highest_order[1]}")
    print(f"Total Amount: {highest_order[2]:g}")


