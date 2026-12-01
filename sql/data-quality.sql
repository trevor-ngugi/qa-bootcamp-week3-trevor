
-- Every order belongs to a customer that exists.

SELECT o.*
FROM orders o
LEFT JOIN customers c
    ON o.customer_id = c.id
WHERE c.id IS NULL;

-- No two customers share an email address.
SELECT email, COUNT(*) AS duplicate_count
FROM customers
GROUP BY email
HAVING COUNT(*) > 1;


-- Every order item has a quantity of at least 1.
SELECT  oi.order_id,oi.product_id,oi.quantity  FROM order_items oi WHERE  oi.quantity <1 ;

-- No product has negative stock.
SELECT * from products p WHERE  p.stock <0;


-- Every order has at least one item.
SELECT * from order_items oi WHERE oi.quantity =1











