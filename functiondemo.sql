-- DEFINING SQL FUNCTIONS
-- 1. Write a function called CalculateTotalOrderCost
-- 2. The function should take an input parameter called order_id.
-- 3. CalculateTotalOrderCost should return the total_cost (which is a DECIMAL(10,2)) of that order, based on quantity and price.


-- DEFINING SQL FUNCTIONS
-- 4. Use the BEGIN keyword to start the function’s main body and declare the local total_cost variable.
-- 5. Use a SELECT statement to calculate the total cost of the orderID by multiplying the quantity in the OrdersItems table by the 
-- price in the MenuItems table.
-- 6. Finally, RETURN the total_cost result.


--  CONTROL FLOW
-- 1. Write a query that returns the total price of an order. Note you may have to JOIN different tables together
-- 2. Apply the IF function notify if a discount can be applied. 
-- a. If the order is more than £15 then a discount can be applied and display "Discount available"
-- b. Otherwise, display "No discount available"



-- STORED PROCEDURES
-- 1. Create a stored procedure called UpdateMenuItemPrice to update the price of an item.
-- 2. The procedure should take in the item_id and the new_price as input.
-- 3. Call the procedure to update the price of the item_id with the value 1 to £6.99


--  TRIGGERS
-- 1. Create a trigger to auto set the order_date column when a new order is inserted into the Orders table.
-- 2. Insert a new order to verify that the created_at is set automatically


-- EVENTS
-- 1. Create an event called MarkItemsAsUnavailable that marks old items as unavailable
-- 2. The event should:
-- a. Run at midnight every night
-- b. Mark items as unavailable if they haven't been ordered in the last 30 days.