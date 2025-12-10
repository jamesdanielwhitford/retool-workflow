*This blog post was published on March 21, 2023.*

# CRUD operations in SQL: Examples and explanations


Many companies use SQL-compatible databases for their reliability and transactional support. However, SQL can prove difficult for the average non-technical user, especially when complex filters, sorting, or data merging are required. To combat this, organizations build internal tools that facilitate CRUD operations to interact with the underlying database:


- **C**reating the data
- **R**etrieving the data
- **U**pdating the data
- **D**eleting the data


In this tutorial, we’ll explore how to use SQL statements to perform all four CRUD operations.


**Quick Caveat**. Keep in mind that SQL is a flavored language: popular databases such as [MySQL](https://retool.com/integrations/mysql), [PostgreSQL](https://retool.com/integrations/postgresql), and [Oracle](https://retool.com/integrations/oracle) each use a different dialect of SQL. Thankfully, these dialects don’t have enormous differences between them, and the syntax for basic CRUD operations is fairly consistent.


**Want to follow along? **If you’d like to try out these queries, [you can use Retool to connect to an existing Postgres database](https://retool.com/integrations/postgresql) or [download Postgres](https://www.postgresql.org/) locally and access it through the command line.


## Example table structure


## Example table structure


For our CRUD operations, we’ll create a table, `CUSTOMER`, with four columns of varying data types. To be clear, this is **not** a CRUD operation (even though it’s called a `CREATE` operation)—this is just provisioning the table to query from.


We’ll use the `CREATE TABLE` statement to create the table.


This statement creates the following:


- `CUSTOMER_ID` is the [primary key](https://www.w3schools.com/sql/sql_primarykey.ASP). This column is used to uniquely identify a row in the table. Accordingly, the primary key column only accepts unique values and doesn't accept null values. We can also define triggers to auto-increment the values of the primary key column.
- `CUSTOMER_CODE` is a column with a `UNIQUE` constraint, which means the column can store only unique values. Unlike primary key columns, unique constraint columns will accept null values.
- `CONTACT_NAME` is a column without any constraints. It will accept any type of value, including duplicate values and null values.
- `ACTIVE` is a column without any constraints, but a `DEFAULT` value is defined as `0`. It is of type `TINYINT`, which spans values `0` to `255`. Here, `TINYINT` is used as a hack-y boolean because mySQL and SQL Server lack a native boolean type (which is otherwise available in Postgres). If the user doesn't specify any explicit value for this column when inserting the record, the value 1 will be assigned by default.


Now, we’ll explore how different CRUD operations are performed on this table structure.


## INSERT (Create)


## INSERT (Create)


The `INSERT` operation is used to add records to the table. `INSERT` statements can pick and choose which columns to fill when adding a row; alternatively, developers can provide values for all the fields.


Let’s explore various `INSERT` operations.


## Inserting values to all columns


## Inserting values to all columns


If we want to insert a new row with values for all columns, we can use the following syntax:


For the earlier syntax to work:


- The values must be in the same order as they are defined in the database table.
- Accordingly, the number of values must be equal to the number of columns in the table.


[SQL](https://retool.com/blog/what-is-sql-structured-query-language/) is a *very* picky language when it comes to syntax. Ask any SQL developer: given the error messages are often vague, SQL errors can make a grown dev cry.


We’ll now add **two** entries to the database by using **two** `INSERT` queries, separated by SQL’s favorite character: `;`.


Upon success, any SQL database should inform us that two rows have been successfully added. Here, we’re using `1` to signify **true** and `0` to signify **false**.


While this format makes for a good example, this add-all-fields syntax isn’t typically used because the script would need to be updated whenever a column is added, removed, or modified. This creates a real hazard because databases are often changed; they are also typically maintained and accessed by various people spanning departments.


## Inserting values to specific columns


## Inserting values to specific columns


In order to insert values into specific columns, SQL expects a tuple—of the same length as the values—to identify the columns. Anything omitted will be filled by a static default value (like “Untitled”), an auto-calculated value (like automatically incrementing IDs), or `NULL`.


The syntax’s general structure is defined as the following:


SQL expects users to name the columns and state the values in the same respective order. If there is a mismatch of type or column/value length, SQL will return an error.


Let’s use this `INSERT` pattern to add another row:


When we execute the query, a single new record will be inserted into the `CUSTOMERS` table. Though the value for the column `ACTIVE` is not specified in the insert query, the value 1 will automatically be assigned as it’s the default value.


## SELECT (Retrieve)


## SELECT (Retrieve)


The `SELECT` statement is used to retrieve records from the database table. While the `SELECT` statement will return all data from all columns and rows by default, we can specify which rows and/or columns we need.


## Select all columns and rows


## Select all columns and rows


We can use the `*` operator to select all columns and rows from a database table.


Typically, this query is significantly slower than querying specific rows or columns; constraints limit the data that needs to be looked up and transmitted, thereby expediting results.


Right now, if we ran the following query:


we would get an output that looks like this:


## Selecting specific columns


## Selecting specific columns


We can specify columns from a database table within the `SELECT` statement:


We will use the following query statement to select the `CONTACT_NAME` and `ACTIVE` columns of the `CUSTOMERS` table. We can use this to check if the customer is an active customer or not.


The output will look like this:


## Selecting specific rows


## Selecting specific rows


To select specific rows from the database table, we will need to use the [where clause](https://www.w3schools.com/sql/sql_where.asp), which will filter the records based on the condition specified.


Similarly, we can use the statement below to retrieve all columns from all *active* customers.


Accordingly, all the customers with the `ACTIVE` value `1` will be retrieved:


## UPDATE


## UPDATE


The `UPDATE` statement is used to update existing records in the database table.


Using the `UPDATE` statement, we can update one or more columns in specific row(s) by coupling it with a where clause. Predictably, the where specifies which rows need to be updated.


We will use the following syntax to update specific column(s) based on the specified condition.


Previously, we inserted one customer with the `Active` value `0`. Suppose this originally inactive customer is now an active customer, and we want to update them in the database accordingly.


We can use the statement below to update the `Active` column to `1` specifically for the customer with the `CUSTOMER_ID` that is `2`.


To validate that the records have been updated correctly, we can retrieve the active customers using the following query:


Which returns the expected output:


## DELETE


## DELETE


The `DELETE` statement is used to delete the records from the database table.


Just like `UPDATE`, when using the `DELETE` statement, we can specify one or more row(s) to be deleted by using the where clause. The `where` clause is critical—otherwise, on some SQL databases, we will delete all of our data. (Yes, all **three** rows of it, the horror!)


We’ll use the following syntax to delete specific row(s) from the database table.


For example, if we want to delete a customer whose `CUSTOMER_ID` is `2`, we can use this statement:


This will delete one row. Now when we select all rows from the table using the `SELECT` statement, we only see two rows:


with the output:


## Conclusion


## Conclusion


In this tutorial, we explored how to use CRUD operations in SQL to insert, retrieve, update, and delete information from a database table. These CRUD operations help connect databases with user-facing applications, from external products to internal apps.


If you’re interested in building an internal application to work with relational data in any SQL database, Retool makes it easy to build and maintain internal tools. Retool provides a UI toolkit via a drag-and-drop interface for displaying and visualizing data retrieved via CRUD operations. [Give it a try for free here](https://login.retool.com/auth/signup?plan=free).


*Thanks to Vikram Aruchamy for writing and Mathew Pregasen for contributing to this post.*
