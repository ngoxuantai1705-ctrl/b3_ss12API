CREATE DATABASE shipment_db;
use shipment_db;
CREATE TABLE shipments (
    id INT AUTO_INCREMENT PRIMARY KEY,
    tracking_code VARCHAR(50) NOT NULL,
    receiver_name VARCHAR(100) NOT NULL,
    delivery_address VARCHAR(255) NOT NULL,
    CONSTRAINT uq_tracking_code UNIQUE (tracking_code)
);

INSERT INTO shipments (tracking_code, receiver_name, delivery_address)
VALUES ('TRK123456', 'Nguyen Van A', 'Ha Noi');
