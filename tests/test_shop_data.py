from conftest import db

# Every order belongs to a customer that exists.
def test_order_belongs_to_customer(db):
    cur = db.cursor()
    rows =  cur.execute("""
        SELECT o.*
        FROM orders o
        LEFT JOIN customers c
        ON o.customer_id  = c.id
        WHERE c.id IS NULL;
        """
    ).fetchall()
    assert rows == [], 'The rows should be 0 since orders should be linked to exsiting customers'

# No two customers share an email address.
def test_unique_emails_in_database(db):
    cur = db.cursor()
    rows = cur.execute("""
        SELECT c.email  , COUNT(*) FROM customers c
        WHERE c.email IS NOT NUll
        GROUP BY c.email  HAVING COUNT (*) > 1;
        """).fetchall()

    assert rows == [], 'The rows should be empty since all emails should be nil'