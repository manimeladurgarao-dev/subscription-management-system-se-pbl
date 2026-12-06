-- MySQL Database Schema for Subscription Management System (SE PBL)

CREATE DATABASE IF NOT EXISTS subscription_management_db;
USE subscription_management_db;

CREATE TABLE IF NOT EXISTS users (
    user_id VARCHAR(20) PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(120) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    role ENUM('Customer', 'Subscription Manager', 'Administrator') DEFAULT 'Customer',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS subscription_plans (
    plan_id VARCHAR(20) PRIMARY KEY,
    plan_name VARCHAR(80) NOT NULL UNIQUE,
    monthly_price DECIMAL(10, 2) NOT NULL CHECK (monthly_price >= 0),
    description TEXT,
    is_active BOOLEAN DEFAULT TRUE
);

CREATE TABLE IF NOT EXISTS subscriptions (
    sub_id VARCHAR(20) PRIMARY KEY,
    user_id VARCHAR(20) NOT NULL,
    plan_id VARCHAR(20) NOT NULL,
    billing_months INT NOT NULL CHECK (billing_months > 0),
    discount DECIMAL(10, 2) DEFAULT 0.00,
    total_amount DECIMAL(10, 2) NOT NULL,
    status ENUM('Active', 'Expired', 'Cancelled') DEFAULT 'Active',
    start_date DATE NOT NULL,
    renewal_date DATE NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE,
    FOREIGN KEY (plan_id) REFERENCES subscription_plans(plan_id) ON DELETE RESTRICT
);

CREATE TABLE IF NOT EXISTS payments (
    payment_id VARCHAR(20) PRIMARY KEY,
    sub_id VARCHAR(20) NOT NULL,
    amount DECIMAL(10, 2) NOT NULL,
    payment_method VARCHAR(50) DEFAULT 'UPI/Card',
    transaction_status ENUM('Pending', 'Confirmed', 'Failed') DEFAULT 'Confirmed',
    payment_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (sub_id) REFERENCES subscriptions(sub_id) ON DELETE CASCADE
);

-- Seed Data matching SRS Section 4.3 Example
INSERT INTO users (user_id, full_name, email, password_hash, role) VALUES
('CUST01', 'ABC', 'abc@customer.com', 'hashed_secret_123', 'Customer'),
('MGR01', 'Subscription Manager', 'manager@sms.com', 'hashed_secret_456', 'Subscription Manager'),
('ADM01', 'System Admin', 'admin@sms.com', 'hashed_secret_789', 'Administrator');

INSERT INTO subscription_plans (plan_id, plan_name, monthly_price, description) VALUES
('PLN01', 'Basic', 199.00, '1 User, Standard Support, Monthly Reports'),
('PLN02', 'Standard', 349.00, '5 Users, Priority Support, Auto-Renewal Alerts'),
('PLN03', 'Premium', 500.00, 'Unlimited Users, 24/7 Support, Full Analytics');

INSERT INTO subscriptions (sub_id, user_id, plan_id, billing_months, discount, total_amount, status, start_date, renewal_date) VALUES
('SUB101', 'CUST01', 'PLN03', 3, 50.00, 1450.00, 'Active', '2026-12-06', '2027-03-06');

INSERT INTO payments (payment_id, sub_id, amount, payment_method, transaction_status) VALUES
('PAY5001', 'SUB101', 1450.00, 'UPI', 'Confirmed');
