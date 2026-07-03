-- Users Table
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    role VARCHAR(20) NOT NULL
);

-- Assets Table
CREATE TABLE assets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    asset_name VARCHAR(100) NOT NULL,
    asset_type VARCHAR(100) NOT NULL,
    asset_tag VARCHAR(100) UNIQUE NOT NULL,
    purchase_date DATE NOT NULL,
    status VARCHAR(30) NOT NULL,
    is_deleted BOOLEAN DEFAULT 0
);

-- Allocations Table
CREATE TABLE allocations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    asset_id INTEGER NOT NULL,
    employee_id INTEGER NOT NULL,
    assigned_date DATE NOT NULL,
    return_date DATE,
    allocation_status VARCHAR(30) NOT NULL,

    FOREIGN KEY(asset_id) REFERENCES assets(id),
    FOREIGN KEY(employee_id) REFERENCES users(id)
);