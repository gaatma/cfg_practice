'''
-- single line comment

\* */  => multi-line comment

how many people have age 21 in the database

Data Type Definition
Integer Any whole number (no decimal points)
Decimal (m,d) Decimal numbers (where m is the total digits and d is the
number of digits after the decimal)
Varchar (size) String of text (where size is the number of characters to
store, max 255)
Boolean When a value is 0, then this data type is considered FALSE
and any other value is TRUE
Date Date displayed as ‘YYYY-MM-DD’

In SQL, NULL is a special marker which indicates that a data value doesn’t
exist in a DB.

'''

'''
1. INT
2. VARCHAR(,)
 String of text (where size is the number of characters to
store, max 255)
3. VARCHAR
4. INT
5. VARCHAR
6. Boolen
7. DATE


8. DECIMAL(,)  

(where m is the total digits and d is the
number of digits after the decimal)


This can be done using the INSERT INTO keywords:
INSERT INTO table_name VALUES (value1, value2, …);

CONSTRAINT TYPE DEFINITION
NULL Allows you to insert NULL values.
NOT NULL Does not allow you to insert NULL values.
Inserting a NULL would raise an error.
UNIQUE Each column entry must be unique.
PRIMARY KEY A unique identifier for each record in a table.
FOREIGN KEY Column(s) in one table that link to column(s) in
another table.
'''