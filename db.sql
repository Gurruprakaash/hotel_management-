CREATE DATABASE IF NOT EXISTS hotel_db;
USE hotel_db;


CREATE TABLE IF NOT EXISTS Hotel (
    hotel_id INT PRIMARY KEY,
    name VARCHAR(100),
    location VARCHAR(100),
    rating DECIMAL(2,1)
);

CREATE TABLE IF NOT EXISTS Room (
    room_id INT PRIMARY KEY,
    hotel_id INT,
    room_type VARCHAR(50),
    price DECIMAL(10,2),
    status VARCHAR(20),
    FOREIGN KEY (hotel_id) REFERENCES Hotel(hotel_id)
);

CREATE TABLE IF NOT EXISTS Customer (
    cust_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100),
    phone VARCHAR(15),
    email VARCHAR(100),
    address VARCHAR(200),
    aadhar_no VARCHAR(12) UNIQUE
);

CREATE TABLE IF NOT EXISTS Booking (
    booking_id INT PRIMARY KEY AUTO_INCREMENT,
    cust_id INT,
    hotel_id INT,
    room_id INT,
    check_in DATE,
    check_out DATE,
    total_amount DECIMAL(10,2),
    FOREIGN KEY (cust_id) REFERENCES Customer(cust_id),
    FOREIGN KEY (hotel_id) REFERENCES Hotel(hotel_id),
    FOREIGN KEY (room_id) REFERENCES Room(room_id)
);

CREATE TABLE IF NOT EXISTS Payment (
    payment_id INT PRIMARY KEY AUTO_INCREMENT,
    booking_id INT,
    amount DECIMAL(10,2),
    payment_date DATE,
    method VARCHAR(50),
    FOREIGN KEY (booking_id) REFERENCES Booking(booking_id)
);

CREATE TABLE IF NOT EXISTS Staff (
    staff_id INT PRIMARY KEY,
    hotel_id INT,
    name VARCHAR(100),
    role VARCHAR(50),
    salary DECIMAL(10,2),
    FOREIGN KEY (hotel_id) REFERENCES Hotel(hotel_id)
);

INSERT INTO Hotel VALUES (1, 'Hotel Sunshine', 'Pune', 4.5);
INSERT INTO Hotel VALUES (2, 'Hotel Elite', 'Mumbai', 4.2);


INSERT INTO Room VALUES (101, 1, 'Single', 1500, 'Available');
INSERT INTO Room VALUES (102, 1, 'Double', 2500, 'Available');
INSERT INTO Room VALUES (103, 1, 'Suite', 5000, 'Available');
INSERT INTO Room VALUES (201, 2, 'Single', 2000, 'Available');
INSERT INTO Room VALUES (202, 2, 'Double', 3000, 'Available');


INSERT INTO Staff VALUES (1, 1, 'Rahul Sharma', 'Manager', 50000);
INSERT INTO Staff VALUES (2, 1, 'Sita Verma', 'Reception', 25000);
INSERT INTO Staff VALUES (3, 2, 'Anil Kapoor', 'Manager', 55000);
