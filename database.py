import sqlite3

DB_NAME = "transactions.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id TEXT,
            status TEXT,
            amount REAL,
            timestamp TEXT
        )
    """)
    conn.commit()
    conn.close()

def insert_transaction(order_id, status, amount, timestamp):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO transactions (order_id, status, amount, timestamp) VALUES (?, ?, ?, ?)",
                   (order_id, status, amount, timestamp))
    conn.commit()
    last_id = cursor.lastrowid   # ✅ get auto-incremented ID
    conn.close()
    return last_id


def get_transactions():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM transactions ORDER BY id DESC")
    rows = cursor.fetchall()
    conn.close()
    return rows
