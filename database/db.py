import sqlite3
from pathlib import Path

# Ruta donde se guardará la base de datos
DB_PATH = Path(__file__).resolve().parent / "customers.db"

def create_connection():
    conn = sqlite3.connect("database/customers.db")
    conn.row_factory = sqlite3.Row 
    return conn

def create_table(conn):
    create_table_sql = """
    CREATE TABLE IF NOT EXISTS customers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE,
        age INTEGER,
        signup_date TEXT NOT NULL
    );
    """
    
    cursor = conn.cursor()
    cursor.execute(create_table_sql)
    conn.commit()

def insert_customers(conn, df):
    sql = """
    INSERT OR IGNORE INTO customers (name, email, age, signup_date)
    VALUES (?, ?, ?, ?)
    """
    
    cursor = conn.cursor()
    
    df["signup_date"] = df["signup_date"].astype(str)
    
    data = [
        (row["name"], row["email"], row["age"], row["signup_date"])
        for _, row in df.iterrows()
    ]
    
    cursor.executemany(sql, data)
    conn.commit()
