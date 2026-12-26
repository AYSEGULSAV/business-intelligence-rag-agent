import sqlite3
from pathlib import Path
import pandas as pd

DB_PATH = Path(__file__).parent / "data" / "business.db"

def get_connection():
    DB_PATH.parent.mkdir(exist_ok=True)
    return sqlite3.connect(DB_PATH)


def initialize_database():
    with get_connection() as conn:
        conn.execute("""
        CREATE TABLE IF NOT EXISTS sales (
            sale_id INTEGER PRIMARY KEY,
            sale_date TEXT,
            region TEXT,
            product TEXT,
            quantity INTEGER,
            unit_price REAL
        )""")

        conn.execute("""
        CREATE TABLE IF NOT EXISTS inventory (
            product TEXT PRIMARY KEY,
            stock_quantity INTEGER,
            reorder_level INTEGER,
            warehouse TEXT
        )""")

        # Sales tablosunu yalnızca boşsa doldur
        sales_count = conn.execute(
            "SELECT COUNT(*) FROM sales"
        ).fetchone()[0]

        if sales_count == 0:
            sales = pd.DataFrame([
                ["2026-01-03","Istanbul","Wireless Mouse",12,450],
                ["2026-01-05","Ankara","Keyboard",8,900],
                ["2026-01-09","Izmir","Monitor",4,5200],
                ["2026-02-02","Istanbul","Keyboard",15,900],
                ["2026-02-11","Ankara","Wireless Mouse",20,450],
                ["2026-02-18","Izmir","Monitor",3,5200],
                ["2026-03-04","Istanbul","Monitor",6,5200],
                ["2026-03-12","Ankara","Keyboard",11,900],
                ["2026-03-19","Izmir","Wireless Mouse",17,450],
            ], columns=[
                "sale_date", "region", "product",
                "quantity", "unit_price"
            ])

            sales.to_sql("sales", conn, if_exists="append", index=False)

        # Inventory tablosunu bağımsız olarak kontrol et
        inventory_count = conn.execute(
            "SELECT COUNT(*) FROM inventory"
        ).fetchone()[0]

        if inventory_count == 0:
            inventory = pd.DataFrame([
                ["Wireless Mouse",18,20,"Istanbul"],
                ["Keyboard",42,15,"Ankara"],
                ["Monitor",5,8,"Izmir"],
            ], columns=[
                "product", "stock_quantity",
                "reorder_level", "warehouse"
            ])

            inventory.to_sql(
                "inventory", conn,
                if_exists="append", index=False
            )

    with get_connection() as conn:
        conn.execute("""
        CREATE TABLE IF NOT EXISTS sales (
            sale_id INTEGER PRIMARY KEY,
            sale_date TEXT,
            region TEXT,
            product TEXT,
            quantity INTEGER,
            unit_price REAL
        )""")
        conn.execute("""
        CREATE TABLE IF NOT EXISTS inventory (
            product TEXT PRIMARY KEY,
            stock_quantity INTEGER,
            reorder_level INTEGER,
            warehouse TEXT
        )""")
        count = conn.execute("SELECT COUNT(*) FROM sales").fetchone()[0]
        if count == 0:
            sales = pd.DataFrame([
                ["2026-01-03","Istanbul","Wireless Mouse",12,450],
                ["2026-01-05","Ankara","Keyboard",8,900],
                ["2026-01-09","Izmir","Monitor",4,5200],
                ["2026-02-02","Istanbul","Keyboard",15,900],
                ["2026-02-11","Ankara","Wireless Mouse",20,450],
                ["2026-02-18","Izmir","Monitor",3,5200],
                ["2026-03-04","Istanbul","Monitor",6,5200],
                ["2026-03-12","Ankara","Keyboard",11,900],
                ["2026-03-19","Izmir","Wireless Mouse",17,450],
            ], columns=["sale_date","region","product","quantity","unit_price"])
            sales.to_sql("sales", conn, if_exists="append", index=False)
            inventory = pd.DataFrame([
                ["Wireless Mouse",18,20,"Istanbul"],
                ["Keyboard",42,15,"Ankara"],
                ["Monitor",5,8,"Izmir"],
            ], columns=["product","stock_quantity","reorder_level","warehouse"])
            inventory.to_sql("inventory", conn, if_exists="append", index=False)

def query_business_data(sql):
    """Execute read-only SELECT statements only."""
    normalized = sql.strip().lower()
    if not normalized.startswith("select") or any(x in normalized for x in ["insert ", "update ", "delete ", "drop ", "alter ", "pragma", "attach "]):
        return {"error": "Only read-only SELECT queries are allowed."}
    try:
        with get_connection() as conn:
            df = pd.read_sql_query(sql, conn)
        return {"columns": list(df.columns), "rows": df.head(100).to_dict(orient="records"), "row_count": len(df)}
    except Exception as exc:
        return {"error": str(exc)}
