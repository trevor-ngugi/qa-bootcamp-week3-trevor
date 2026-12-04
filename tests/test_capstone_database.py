from conftest import db
import pytest

@pytest.mark.xfail(strict=True)
def test_email_uniqueness(db):
    cur = db.cursor()
    rows = cur.execute("""
        SELECT email, COUNT(*) FROM customers
        WHERE email IS NOT NULL
        GROUP BY email
        HAVING COUNT(*) > 1;
    """).fetchall()
    assert rows == [], 'The rows should be empty since all emails should be unique'

@pytest.mark.xfail(strict=True)
def test_orders_reference_customers(db):
    cur = db.cursor()
    rows = cur.execute("""
        SELECT orders.id, orders.customer_id
        FROM orders
        LEFT JOIN customers
            ON orders.customer_id = customers.id
        WHERE customers.id IS NULL
    """).fetchall()
    assert rows == [], 'The rows should be empty since all orders should reference a valid customer'