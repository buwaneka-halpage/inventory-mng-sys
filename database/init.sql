-- Create database if not exists
CREATE DATABASE IF NOT EXISTS inventory_db;
USE inventory_db;

-- Create tables
CREATE TABLE IF NOT EXISTS categories (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE,
    description TEXT,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_category_name (name)
);

CREATE TABLE IF NOT EXISTS suppliers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    contact_person VARCHAR(255),
    email VARCHAR(255),
    phone VARCHAR(50),
    address TEXT,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_supplier_name (name)
);

CREATE TABLE IF NOT EXISTS items (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    description TEXT,
    sku VARCHAR(100) NOT NULL UNIQUE,
    category VARCHAR(100) NOT NULL,
    quantity INT NOT NULL DEFAULT 0,
    unit_price DECIMAL(10, 2) NOT NULL,
    supplier VARCHAR(255),
    location VARCHAR(255),
    min_stock_level INT DEFAULT 10,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_item_name (name),
    INDEX idx_item_sku (sku),
    INDEX idx_item_category (category),
    INDEX idx_item_quantity (quantity)
);

-- Insert sample data
INSERT INTO categories (name, description) VALUES
('Electronics', 'Electronic devices and components'),
('Office Supplies', 'General office and administrative supplies'),
('Hardware', 'Tools and hardware equipment'),
('Software', 'Software licenses and digital products');

INSERT INTO suppliers (name, contact_person, email, phone, address) VALUES
('TechCorp Ltd', 'John Smith', 'john@techcorp.com', '+1-555-0123', '123 Tech Street, Silicon Valley, CA'),
('Office Pro Inc', 'Sarah Johnson', 'sarah@officepro.com', '+1-555-0456', '456 Business Ave, New York, NY'),
('Hardware Solutions', 'Mike Wilson', 'mike@hardwaresol.com', '+1-555-0789', '789 Industrial Blvd, Detroit, MI');

INSERT INTO items (name, description, sku, category, quantity, unit_price, supplier, location, min_stock_level) VALUES
('Wireless Mouse', 'Ergonomic wireless mouse with USB receiver', 'WM-001', 'Electronics', 25, 29.99, 'TechCorp Ltd', 'Warehouse A-1', 10),
('Office Chair', 'Adjustable height office chair with lumbar support', 'OC-001', 'Office Supplies', 8, 199.99, 'Office Pro Inc', 'Warehouse B-2', 5),
('Screwdriver Set', '12-piece precision screwdriver set', 'SS-001', 'Hardware', 15, 24.99, 'Hardware Solutions', 'Warehouse C-1', 10),
('Laptop Computer', 'Business laptop with 16GB RAM and 512GB SSD', 'LP-001', 'Electronics', 5, 899.99, 'TechCorp Ltd', 'Warehouse A-2', 3);