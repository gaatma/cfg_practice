USE foodordering;
-- Retrieve each customer's name, order_id, and order_date.
SELECT c.first_name,
		c.last_name,
		o.order_id ,
		o.order_date 
FROM customers c JOIN orders o
ON c.customer_id = o.customer_id ;

-- Retrieve all orders along with the names of customers who placed them, including customers who haven’t placed an order.
SELECT c.first_name,
		c.last_name,
		o.order_id ,
		o.order_date 
FROM customers c left JOIN orders o
ON c.customer_id = o.customer_id ;

-- Find all menu items ordered by a specific customer (e.g., a customer with customer_id = 3).
SELECT mi.name, oi.quantity  
FROM orders o
JOIN orderitems oi ON o.order_id = oi.order_id 
JOIN menuitems mi ON mi.item_id = oi.item_id 
WHERE customer_id = 3;

-- Retrieve a list of customers who haven’t placed any orders yet.
SELECT c.first_name,
       c.last_name
FROM customers c
LEFT JOIN orders o 
ON c.customer_id = o.customer_id
WHERE o.order_id IS NULL;

-- Inner Join: Retrieve each customer's name, order_id, and order_date from Customers and Orders.

-- Inner Join: Retrieve each customer's name, order_id, and order_date from Customers and Orders.

SELECT c.first_name,
		c.last_name,
		o.order_id ,
		o.order_date 
FROM customers c 
INNER JOIN orders o
ON c.customer_id = o.customer_id ;

-- Left Join: Retrieve all menu items and any corresponding order_ids, even if some items haven’t been ordered yet.

SELECT mi.name,
       oi.order_id  
FROM menuitems mi
left JOIN orderitems oi 
ON mi.item_id = oi.item_id;

-- Right Join: repeat 2.2 using rigth join this time
SELECT mi.name,
       oi.order_id  
FROM menuitems mi
right JOIN orderitems oi 
ON mi.item_id = oi.item_id;

-- Create a view named CustomerOrderSummary
-- The view should include each customer’s full name, total orders, and total quantity ordered
CREATE VIEW CustomerOrderSummary
AS
SELECT CONCAT(c.first_name, ' ', c.last_name) AS full_name,
		COUNT(o.order_id ) AS total_orders,
		SUM(oi.quantity) AS total_quantity
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id 
JOIN orderitems oi ON o.order_id = oi.order_id 
GROUP BY c.customer_id ;

SELECT * FROM CustomerOrderSummary;

-- Create a view called PopularItemsView that stores item names and total quantity ordered.
CREATE VIEW PopularItemsView
AS
SELECT 
    mi.item_id,
    sum(oi.quantity) as total_quantity_ordered
FROM orderitems oi
JOIN menuitems mi 
    ON oi.item_id = mi.item_id
GROUP BY mi.item_id;

SELECT * FROM CustomerOrderSummary;

-- Create a view named CustomerSpendingSummary that includes: customer_id, customer_name, 
-- total_spent (sum of all orders placed by the customer) and total_orders
CREATE OR REPLACE VIEW CustomerSpendingSummary
AS
SELECT CONCAT(c.first_name, ' ', c.last_name) AS full_name,
		COUNT(o.order_id ) AS total_orders,
		SUM(oi.quantity * mi.price) AS total_spent
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id 
JOIN orderitems oi ON o.order_id = oi.order_id
JOIN menuitems mi ON mi.item_id = oi.item_id
GROUP BY c.customer_id ;
SELECT * FROM CustomerSpendingSummary;

-- Find the total revenue for all orders using a subquery inside SELECT.
-- using a subquery inside SELECT
SELECT SUM(oi.quantity * 
	(SELECT price FROM menuitems mi 
	WHERE mi.item_id = oi.item_id ) ) AS total_rev
FROM orderitems oi;

-- Retrieve the most expensive menu item ordered, using a subquery to get the highest price.
SELECT c.first_name,
		c.last_name,
		(SELECT max(o.order_date) 
		FROM orders o 
		WHERE o.customer_id = c.customer_id) AS recent_order_date
FROM customers c;
--  Retrieve each customer’s most recent order date using a subquery.
-- using a subquery to get the highest price.
SELECT mi.name, mi.price
FROM menuitems mi
WHERE mi.price = (SELECT MAX(price) FROM menuitems);