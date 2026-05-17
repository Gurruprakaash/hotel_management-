import mysql.connector
from datetime import date

# Connect to DB
def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="hotel_db"
    )

# ------------------ Customer Management ------------------ #
def add_customer():
    db = connect_db()
    cursor = db.cursor()
    print("\n--- Add New Customer ---")
    name = input("Enter customer name: ")
    phone = input("Phone: ")
    email = input("Email: ")
    address = input("Address: ")
    aadhar_no = input("Aadhar No (12 digits): ")
    sql = "INSERT INTO Customer (name, phone, email, address, aadhar_no) VALUES (%s,%s,%s,%s,%s)"
    try:
        cursor.execute(sql, (name, phone, email, address, aadhar_no))
        db.commit()
        print("Customer added successfully!")
    except mysql.connector.Error as err:
        print("Error:", err)
    finally:
        cursor.close()
        db.close()

def view_customers():
    db = connect_db()
    cursor = db.cursor()
    cursor.execute("SELECT cust_id, name, phone, email, aadhar_no FROM Customer")
    print("\n--- Customer List ---")
    for row in cursor.fetchall():
        print(row)
    cursor.close()
    db.close()

# ------------------ Room Management ------------------ #
def view_available_rooms():
    db = connect_db()
    cursor = db.cursor()
    hotel_id = int(input("Enter Hotel ID: "))
    sql = "SELECT room_id, room_type, price FROM Room WHERE hotel_id=%s AND status='Available'"
    cursor.execute(sql, (hotel_id,))
    print("\n--- Available Rooms ---")
    for row in cursor.fetchall():
        print(row)
    cursor.close()
    db.close()

# ------------------ Booking Management ------------------ #
def add_booking():
    db = connect_db()
    cursor = db.cursor()
    print("\n--- Add Booking ---")
    cust_id = int(input("Customer ID: "))
    hotel_id = int(input("Hotel ID: "))
    room_id = int(input("Room ID: "))
    check_in = input("Check-in date (YYYY-MM-DD): ")
    check_out = input("Check-out date (YYYY-MM-DD): ")
    total_amount = float(input("Total Amount: "))
    
    sql = "INSERT INTO Booking (cust_id, hotel_id, room_id, check_in, check_out, total_amount) VALUES (%s,%s,%s,%s,%s,%s)"
    try:
        cursor.execute(sql, (cust_id, hotel_id, room_id, check_in, check_out, total_amount))
        # Update room status to Booked
        cursor.execute("UPDATE Room SET status='Booked' WHERE room_id=%s", (room_id,))
        db.commit()
        print("Booking added successfully!")
    except mysql.connector.Error as err:
        print("Error:", err)
    finally:
        cursor.close()
        db.close()

def view_bookings():
    db = connect_db()
    cursor = db.cursor()
    sql = """SELECT B.booking_id, C.name, H.name, R.room_type, B.check_in, B.check_out, B.total_amount
             FROM Booking B
             JOIN Customer C ON B.cust_id = C.cust_id
             JOIN Hotel H ON B.hotel_id = H.hotel_id
             JOIN Room R ON B.room_id = R.room_id"""
    cursor.execute(sql)
    print("\n--- Booking List ---")
    for row in cursor.fetchall():
        print(row)
    cursor.close()
    db.close()

# ------------------ Payment Management ------------------ #
def add_payment():
    db = connect_db()
    cursor = db.cursor()
    print("\n--- Add Payment ---")
    booking_id = int(input("Booking ID: "))
    amount = float(input("Amount: "))
    method = input("Payment Method (Cash/Card/Online): ")
    payment_date = date.today()
    sql = "INSERT INTO Payment (booking_id, amount, payment_date, method) VALUES (%s,%s,%s,%s)"
    try:
        cursor.execute(sql, (booking_id, amount, payment_date, method))
        db.commit()
        print("Payment recorded successfully!")
    except mysql.connector.Error as err:
        print("Error:", err)
    finally:
        cursor.close()
        db.close()

def view_payments():
    db = connect_db()
    cursor = db.cursor()
    sql = """SELECT P.payment_id, C.name, H.name, R.room_type, P.amount, P.payment_date, P.method
             FROM Payment P
             JOIN Booking B ON P.booking_id = B.booking_id
             JOIN Customer C ON B.cust_id = C.cust_id
             JOIN Hotel H ON B.hotel_id = H.hotel_id
             JOIN Room R ON B.room_id = R.room_id"""
    cursor.execute(sql)
    print("\n--- Payment List ---")
    for row in cursor.fetchall():
        print(row)
    cursor.close()
    db.close()

# ------------------ Main Menu ------------------ #
def main_menu():
    while True:
        print("\n--- Hotel Management System ---")
        print("1. Add Customer")
        print("2. View Customers")
        print("3. View Available Rooms")
        print("4. Add Booking")
        print("5. View Bookings")
        print("6. Add Payment")
        print("7. View Payments")
        print("8. Exit")
        choice = input("Choose an option: ")
        if choice == '1':
            add_customer()
        elif choice == '2':
            view_customers()
        elif choice == '3':
            view_available_rooms()
        elif choice == '4':
            add_booking()
        elif choice == '5':
            view_bookings()
        elif choice == '6':
            add_payment()
        elif choice == '7':
            view_payments()
        elif choice == '8':
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main_menu()
