import sqlite3

def init_db():
    conn = sqlite3.connect("profitmax.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_name TEXT,
            quantity INTEGER,
            buy_price REAL,
            extra_costs REAL,
            waste_percent REAL,
            market_price REAL,
            total_costs REAL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def save_transaction(data, results):
    conn = sqlite3.connect("profitmax.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO transactions 
        (product_name, quantity, buy_price, extra_costs, waste_percent, market_price, total_costs)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        data["product_name"],
        data["quantity"],
        data["buy_price"],
        data["extra_costs"],
        data["waste_percent"],
        data["market_price"],
        results["total_costs"]
    ))

    conn.commit()
    conn.close()
