import sqlite3
import os

DB_NAME = 'garage_system.db'

def get_connection():
    return sqlite3.connect(DB_NAME)

def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    
    # Bảng Roles
    cursor.execute('CREATE TABLE IF NOT EXISTS roles (id INTEGER PRIMARY KEY, name TEXT)')
    
    # Bảng Users
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY, 
            username TEXT UNIQUE, 
            password TEXT, 
            role_id INTEGER, 
            status TEXT,
            FOREIGN KEY(role_id) REFERENCES roles(id)
        )
    ''')
    
    # Dữ liệu mẫu
    cursor.execute('SELECT count(*) FROM roles')
    if cursor.fetchone()[0] == 0:
        cursor.execute("INSERT INTO roles (name) VALUES ('Admin'), ('Receptionist'), ('Mechanic'), ('Accountant')")
        cursor.execute("INSERT INTO users (username, password, role_id, status) VALUES ('admin', 'admin123', 1, 'Active')")
        cursor.execute("INSERT INTO users (username, password, role_id, status) VALUES ('nhanvien1', '123', 2, 'Active')")
    
    conn.commit()
    conn.close()
