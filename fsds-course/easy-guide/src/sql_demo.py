import sqlite3, pandas as pd
con=sqlite3.connect(':memory:')
con.executescript("""
CREATE TABLE customers(customer_id INTEGER PRIMARY KEY, name TEXT, city TEXT);
CREATE TABLE orders(order_id INTEGER PRIMARY KEY, customer_id INTEGER REFERENCES customers(customer_id), order_date TEXT, amount REAL);
INSERT INTO customers VALUES (1,'Asha','London'),(2,'Ben','Leeds'),(3,'Chloe','London'),(4,'Dev','Manchester');
INSERT INTO orders VALUES (101,1,'2026-01-05',120),(102,2,'2026-01-09',80),(103,1,'2026-02-11',200),
(104,3,'2026-02-14',50),(105,2,'2026-03-02',150),(106,1,'2026-03-20',90),(107,3,'2026-03-25',300);
""")
qs={
'where':"SELECT order_id, amount FROM orders WHERE amount >= 100 ORDER BY amount DESC;",
'agg':"SELECT COUNT(*) n, SUM(amount) total, AVG(amount) avg, MIN(amount) mn, MAX(amount) mx FROM orders;",
'group':"SELECT customer_id, COUNT(*) AS n_orders, SUM(amount) AS total FROM orders GROUP BY customer_id ORDER BY total DESC;",
'having':"SELECT customer_id, SUM(amount) AS total FROM orders GROUP BY customer_id HAVING SUM(amount) > 300;",
'inner':"SELECT c.name, o.order_id, o.amount FROM customers c INNER JOIN orders o ON c.customer_id=o.customer_id ORDER BY o.order_id;",
'left':"SELECT c.name, COUNT(o.order_id) AS n_orders, COALESCE(SUM(o.amount),0) AS total FROM customers c LEFT JOIN orders o ON c.customer_id=o.customer_id GROUP BY c.name ORDER BY total DESC;",
'city':"SELECT c.city, SUM(o.amount) AS revenue FROM customers c JOIN orders o ON c.customer_id=o.customer_id GROUP BY c.city ORDER BY revenue DESC;",
'case':"SELECT order_id, amount, CASE WHEN amount>=150 THEN 'Large' WHEN amount>=90 THEN 'Medium' ELSE 'Small' END AS size FROM orders ORDER BY order_id;",
'month':"SELECT substr(order_date,1,7) AS month, SUM(amount) AS revenue FROM orders GROUP BY month ORDER BY month;",
'sub':"SELECT order_id, amount FROM orders WHERE amount > (SELECT AVG(amount) FROM orders);",
'cte':"WITH totals AS (SELECT customer_id, SUM(amount) AS total FROM orders GROUP BY customer_id) SELECT c.name, t.total FROM totals t JOIN customers c ON c.customer_id=t.customer_id WHERE t.total > 200;",
'win':"SELECT customer_id, order_id, amount, SUM(amount) OVER (PARTITION BY customer_id ORDER BY order_date) AS running_total, RANK() OVER (ORDER BY amount DESC) AS amount_rank FROM orders ORDER BY customer_id, order_date;",
'p1':"SELECT name FROM customers WHERE city='London';",
'p2':"SELECT COUNT(*) FROM orders WHERE order_date >= '2026-02-01' AND order_date < '2026-03-01';",
'p3':"SELECT c.name, MAX(o.amount) biggest FROM customers c JOIN orders o USING(customer_id) GROUP BY c.name ORDER BY biggest DESC;",
'p4':"SELECT customer_id, order_id, amount, LAG(amount) OVER (PARTITION BY customer_id ORDER BY order_date) prev FROM orders ORDER BY customer_id, order_date;",
'p5':"SELECT c.name FROM customers c LEFT JOIN orders o USING(customer_id) WHERE o.order_id IS NULL;",
'p6':"SELECT month, revenue, ROUND(100.0*revenue/SUM(revenue) OVER (),1) pct FROM (SELECT substr(order_date,1,7) month, SUM(amount) revenue FROM orders GROUP BY month);",
}
for k,q in qs.items(): print('==',k); print(pd.read_sql(q,con).to_string(index=False))
