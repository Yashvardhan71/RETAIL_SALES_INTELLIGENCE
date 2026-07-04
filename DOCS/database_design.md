# Database Design

## Business Problem

Retail businesses generate thousands of sales transactions every day.

Business managers need a centralized database that stores customers, products, stores, employees, and sales transactions so they can analyze revenue, profit, customer behavior, and inventory performance.

The objective is to design a normalized relational database that supports reporting, analytics, and future dashboard development.

## Business Requirements

The system should:

- Store customer information
- Store product information
- Store store details
- Store employee details
- Record every sales transaction
- Track quantity sold
- Track sales amount
- Track profit
- Support business analytics


Step 4: Identify Entities

Now think...

What "things" exist in this business?

These become database tables.

Our project will start with these entities:

Entity	Description
Customer	Buyer
Product	Item sold
Category	Product category
Store	Store location
Employee	Salesperson
Sales	Transaction

These will become tables.

Step 5: Attributes

Each table needs columns.

Customer
CustomerID
CustomerName
Gender
Age
City
State
Product
ProductID
ProductName
CategoryID
Price
Cost
Category
CategoryID
CategoryName
Store
StoreID
StoreName
City
State
Employee
EmployeeID
EmployeeName
StoreID
Sales
SaleID
Date
CustomerID
ProductID
EmployeeID
StoreID
Quantity
SalesAmount
Profit
Step 6: Relationships

Now connect the tables.

Category
    │
    │
Product
    │
    │
Sales
   │ │ │
   │ │ └── Store
   │ │
   │ └──── Employee
   │
   └────── Customer

This is how real relational databases are designed.

Step 7: Primary Keys

Every table needs one unique identifier.

Table	PK
Customer	CustomerID
Product	ProductID
Category	CategoryID
Store	StoreID
Employee	EmployeeID
Sales	SaleID
Step 8: Foreign Keys

Now decide relationships.

Table	Foreign Key
Product	CategoryID
Employee	StoreID
Sales	CustomerID
Sales	ProductID
Sales	EmployeeID
Sales	StoreID
Final ER Diagram (Text Version)
Category
---------
CategoryID (PK)
CategoryName
      │
      │
      ▼

Product
---------
ProductID (PK)
CategoryID (FK)
ProductName
Price
Cost
      │
      │
      ▼

Sales
---------
SaleID (PK)
CustomerID (FK)
ProductID (FK)
EmployeeID (FK)
StoreID (FK)
Date
Quantity
SalesAmount
Profit
 ▲      ▲       ▲
 │      │       │
 │      │       │
Customer Employee Store