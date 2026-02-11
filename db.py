import sqlite3

def init_db():
    conn = sqlite3.connect("finance.db")
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS movements (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        type TEXT,  -- income | expense
        description TEXT,
        amount REAL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()

def insert_movement(mtype, description, amount):
    conn = sqlite3.connect("finance.db")
    c = conn.cursor()

    c.execute("""
        INSERT INTO movements (type, description, amount)
        VALUES (?, ?, ?)
    """, (mtype, description, amount))

    conn.commit()
    conn.close()

def get_balance():
    conn = sqlite3.connect("finance.db")
    c = conn.cursor()

    c.execute("""
        SELECT 
        SUM(CASE WHEN type='income' THEN amount ELSE 0 END) -
        SUM(CASE WHEN type='expense' THEN amount ELSE 0 END)
        FROM movements
    """)

    result = c.fetchone()[0]
    conn.close()

    return result if result else 0
