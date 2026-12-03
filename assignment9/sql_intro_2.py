import sqlite3
import pandas as pd

conn = sqlite3.connect("../db/lesson.db")

print("Connected to lesson.db successfully!")

cursor = conn.cursor()

cursor.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type = 'table'
""")

tables = cursor.fetchall()

print("Tables in lesson.db:")
for table in tables: 
    print(table[0])

query = """
    SELECT 
        line_items.line_item_id,
        line_items.quantity, 
        line_items.product_id,
        products.product_name, 
        products.price
    FROM line_items
    JOIN products
        ON line_items.product_id = products.product_id
"""

df = pd.read_sql_query(query, conn)

print("\nOrder data:")
print(df.head())

df["total"] = df["quantity"] * df["price"]

print("\nOrder data with totals:")
print(df.head())

order_summary = df.groupby("product_id").agg({
    "line_item_id": "count",
    "total": "sum",
    "product_name": "first"
})

order_summary = order_summary.sort_values("product_name")

print("\nOrder summary by product:")
print(order_summary.head())

order_summary.to_csv("order_summary.csv")

print("Order summary exported successfully!")

conn.close()