USE foodordering;
-- retrieve all columns in customer table
select last_name 
from Customers;


-- retrieve first and last names of all customers
select first_name, last_name 
from Customers;

-- use aliases
select first_name AS users_name
from customers;

-- retrieve menu items names and prices that are more expensive than £6
select name, price
from menuitems
where price > 6;

-- retrieve menu items names and prices that are more expensive than £8 and are available
select name, price
from menuitems
where price > 8 and availability is TRUE;

-- order menu items by price
select *
from menuitems
order by price DESC;

-- get the top two expensive menu items


-- order customers by first name and then by last name


-- change the pizza price to £12


-- delete menu item with id=5

-- SUBSTRING


-- retrieve the full names of customers with the month of account creation


-- count all customers
-- COUNT(*) counts rows


-- COUNT(first_name)ignores NULL values in first_anme


-- find the average price of all items that are in stock


-- group customers by first name and count how many customers hold the same name


-- show distinct customer names

-- distinct affects all selected columns



