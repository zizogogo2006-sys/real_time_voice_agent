import sqlite3
import os

DB_PATH = os.getenv("DB_PATH", "data/inventory.db")

def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("CREATE TABLE IF NOT EXISTS inventory (item TEXT, quantity INTEGER)")
        conn.execute("INSERT INTO inventory (item, quantity) VALUES ('widgets', 100) ON CONFLICT DO NOTHING")

def check_inventory(item: str) -> int:
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.execute("SELECT quantity FROM inventory WHERE item = ?", (item,))
        row = cursor.fetchone()
        return row[0] if row else 0
