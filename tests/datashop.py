import sqlite3

connection = sqlite3.connect(
    'file:data/shop.db?mode=ro',
    uri=True
)

cursor = connection.cursor()

# Get all tables
cursor.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type = 'table'
""")

# Check customer email duplicates
cursor.execute("""
    SELECT email, COUNT(*)
    FROM customers
    GROUP BY email
    HAVING COUNT(*) > 1
""")
print("Duplicate emails:", cursor.fetchall())


# Check orders without matching customers
cursor.execute("""
    SELECT orders.id, orders.customer_id
    FROM orders
    LEFT JOIN customers
        ON orders.customer_id = customers.id
    WHERE customers.id IS NULL
""")
print("Orders with missing customers:", cursor.fetchall())


# Check order items without matching orders
cursor.execute("""
    SELECT order_items.id, order_items.order_id
    FROM order_items
    LEFT JOIN orders
        ON order_items.order_id = orders.id
    WHERE orders.id IS NULL
""")
print("Order items with missing orders:", cursor.fetchall())

tables = cursor.fetchall()

for table in tables:
    table_name = table[0]

    print(f"\nTABLE: {table_name}")

    # Inspect columns
    cursor.execute(f'PRAGMA table_info("{table_name}")')

    for column in cursor.fetchall():
        print(column)

    # Inspect foreign keys
    cursor.execute(f'PRAGMA foreign_key_list("{table_name}")')

    for foreign_key in cursor.fetchall():
        print("FOREIGN KEY:", foreign_key)

for table_name in ["customers", "products", "orders", "order_items"]:
    print(f"\nTABLE: {table_name}")

    cursor.execute(f'PRAGMA index_list("{table_name}")')
    print("INDEXES:", cursor.fetchall())

    cursor.execute(f'PRAGMA foreign_key_list("{table_name}")')
    print("FOREIGN KEYS:", cursor.fetchall())

connection.close()