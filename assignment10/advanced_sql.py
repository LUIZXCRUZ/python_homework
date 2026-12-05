import sys
import sqlite3

conn = sqlite3.connect("../db/lesson.db")
conn.execute("PRAGMA foreign_keys = 1")
cursor = conn.cursor()

query = """
SELECT o.order_id, 
    ROUND(SUM(li.quantity * p.price), 2) AS total_price
FROM orders AS o 
JOIN line_items AS li
    ON o.order_id = li.order_id
JOIN products AS p
    ON li.product_id = p.product_id
GROUP BY o.order_id
ORDER BY o.order_id
LIMIT 5;
"""

cursor.execute(query)

results = cursor.fetchall()

print("Task 1 - First five order totals:")

for order in results:
    print(order)

query2 = """
SELECT c.customer_name, 
        ROUND(AVG(ot.total_price), 2) AS average_total_price
FROM customers AS c 
LEFT JOIN (
    SELECT o.customer_id AS customer_id_b,
            SUM(li.quantity * p.price) AS total_price
    FROM orders AS o 
    JOIN line_items AS li 
        ON o.order_id = li.order_id
    JOIN products AS p
        ON li.product_id = p.product_id
    GROUP BY o.order_id, o.customer_id
) AS ot
    ON c.customer_id = ot.customer_id_b
GROUP BY c.customer_id, c.customer_name
ORDER BY c.customer_id;
"""

cursor.execute(query2)
results2 = cursor.fetchall()

print("\nTask 2 - Average order price per customer:")

for customer in results2:
    print(customer)

cursor.execute(
    "SELECT customer_id FROM customers WHERE customer_name = ?",
    ("Perez and Sons",)
)

customer = cursor.fetchone()
customer_id = customer[0]

print("\nTask 3 - Customer ID:")
print(customer_id)

cursor.execute(
    """
    SELECT employee_id
    FROM employees 
    WHERE first_name = ? AND last_name = ?
    """,
    ("Miranda", "Harris")
)

employee = cursor.fetchone()
employee_id = employee[0]

print("Task 3 - Employee ID:")
print(employee_id)

cursor.execute(
    """
    SELECT product_id, product_name, price
    FROM products 
    ORDER BY price ASC, product_id ASC 
    LIMIT 5; 
    """
)

products = cursor.fetchall()

print("\nTask 3 - Five cheapest products:")
for product in products:
    print(product)

product_ids = []

for product in products:
    product_ids.append(product[0])

print("\nProduct IDs to order:")
print(product_ids)

RUN_TASK3 = "--run-task3" in sys.argv

if RUN_TASK3:
    try: 
        conn.execute("BEGIN")

        cursor.execute(
            """
            INSERT INTO orders (customer_id, employee_id)
            VALUES (?, ?)
            RETURNING order_id; 
            """,
            (customer_id, employee_id)    
        )

        new_order_id = cursor.fetchone()[0]

        for product_id in product_ids:
            cursor.execute(
                """
                INSERT INTO line_items (order_id, product_id, quantity)
                VALUES (?, ?, ?);
                """,
                (new_order_id, product_id, 10)
            )

        cursor.execute(
            """
            SELECT li.line_item_id, li.quantity, p.product_name
            FROM line_items AS li
            JOIN products AS p 
                ON li.product_id = p.product_id
            WHERE li.order_id = ?
            ORDER BY li.line_item_id;
            """,
            (new_order_id,)
        )

        new_items = cursor.fetchall()

        conn.commit()

        print(f"\nTask 3 - Order {new_order_id} created:")
        for item in new_items:
            print(item)

    except sqlite3.Error as error:
        conn.rollback()
        print("Task 3 - Transactions failed:", error)

query4 = """
SELECT 
    e.employee_id,
    e.first_name, 
    e.last_name, 
    COUNT(o.order_id) AS order_count
FROM employees AS e
JOIN orders AS o
    ON e.employee_id = o.employee_id
GROUP BY e.employee_id, e.first_name, e.last_name
HAVING COUNT(o.order_id) > 5
ORDER BY order_count DESC; 
"""

cursor.execute(query4)
results4 = cursor.fetchall()

print("\nTask 4- Employees with more than 5 orders:")

for row in results4: 
    print(row)

conn.close()