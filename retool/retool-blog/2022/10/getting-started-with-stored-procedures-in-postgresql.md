*This blog post was published on October 28, 2022.*

# Getting Started with Stored Procedures in PostgreSQL


Ever written a bunch of [SQL](https://retool.com/blog/what-is-sql-structured-query-language/) once and hoped you’d never have to see it again? Stored procedures in Postgres are your friend—they’re reusable functions that you can call as part of a query and store in your actual database. This post will walk through how to build and use them, performance implications, and what makes a stored procedure vs. a function.


## The basics - what is a stored procedure?


## The basics - what is a stored procedure?


Functions have existed in Postgres for quite some time. Much like in any programming language, Postgres functions allow you to define reusable bits of code that take inputs and produce outputs. In Postgres specifically, functions *must* produce an output. If you’ve got a multistep query that involves multiple tables, or just grouped business logic that you want to execute as part of a single transaction, functions make a lot of sense for storing that information in the database.


In Postgres 11, the concept of the dedicated stored procedure was introduced formally. It’s a [special type of function](https://dba.stackexchange.com/questions/2357/what-are-the-differences-between-stored-procedures-and-stored-functions) that:


- Doesn’t have an explicit return value (i.e. returns VOID by default)
- Can commit and abort transactions
- Is invoked via the CALL keyword, instead of existing inside a SQL command like SELECT


Stored procedures are a good fit for tasks that *do* something, as opposed to transforming input data or some kind of smaller function you’d want to include nested inside a normal SQL statement. While Postgres functions can be called inside of a SELECT, a WHERE, etc., stored procedures are called via CALL and cannot be nested inside other statements.


## Using a stored procedure in Postgres


## Using a stored procedure in Postgres


An example, you ask? Imagine you’re building an e-commerce application, and you need to build some database logic for handling new subscriptions. After the user clicks the “subscribe” button, the data workflow looks something like this:


- Insert credit card information into credit cards table
- Insert new row into the subscriptions table
- Update the user’s subscription status in the users table


If you were to build this as 3 separate queries, you’d write something like:


And that would be just fine, pending your ability to handle running these together in your application logic (more on this later). But you could also put these interdependent queries together into a stored procedure:


And then call it with:


Note that this is a good use case for stored procedures over regular functions because your task here has no return value – you just need your database to *do a few things*.


The [create procedure syntax](https://www.postgresql.org/docs/current/sql-createprocedure.html) is simple enough: at a minimum you need to define a name, arguments and data types, and a string defining the procedure. If the body is in SQL then Postgres will assume the language type is SQL, otherwise you specify the language you want to use with the `LANGUAGE` keyword. You can also replace an existing procedure of the same name with `CREATE OR REPLACE`.



We’ve used SQL as the language for the stored procedure here, but you have several other options. Out of the box, Postgres lets you use SQL, pgSQL, or C. You can also work with extensions to use [Python](https://www.postgresql.org/docs/current/plpython-funcs.html), [Perl](https://www.postgresql.org/docs/current/plperl-funcs.html), and others. Here’s how we’d update an existing stored procedure for assigning user permissions to a new user, as well as adding them to our internal users table:


We’ve used the `BEGIN ATOMIC` and `END` syntax here, which is functionally equivalent to the earlier `AS $$` – you can use whichever you find more convenient. The SQL we’ve executed here could have been written in regular SQL, but there’s at least [a shot](https://stackoverflow.com/questions/17388355/pgsql-stored-procedure-internal-c-or-sql-language-is-the-best) it runs faster in pgSQL. Note that to create and use stored procedures, your database user is going to need [a special set of permissions](https://www.postgresql.org/docs/11/sql-createprocedure.html). To create a stored procedure, you’ll need USAGE privileges on the procedure language and argument types. To call said procedure, your user needs to be granted call permissions on it.


## Altering existing stored procedures


## Altering existing stored procedures


Outside of replacing the entire procedure, Postgres has `ALTER` [functionality for changing](https://www.postgresql.org/docs/current/sql-alterprocedure.html) your procedures:


- Name
- Owner
- Schema
- Action (basically, any params you configured it with)


You need to be an `OWNER` of the procedure to make any of these changes. A simple name change might look something like:


You can move a stored procedure to a different schema with:


Speaking of schemas, stored procedures default to being stored in whichever schema is currently selected when they’re created. In other words, they’re stored on a schema basis, and you cannot use cross-schema procedures (this is a technical term I made up). You can specify which schema you want to create your procedure in by prefacing your procedure name with a particular schema. If you want to change it after the fact though, your user will need `CREATE` privileges in the target schema.


## Why am I storing my business logic in the database?


## Why am I storing my business logic in the database?


Generally, databases should be for storing data and code should be for manipulating it. The obvious question when looking at stored procedures is why would you use these instead of putting multi-query (business?) logic in your application code? Obviously not *just* because some senior-staff-engineer-who-was-born-querying-postgres at your company told you to – there are actually [a few use cases](https://stackoverflow.com/questions/43922915/business-logic-in-stored-procedures-vs-middle-layer) where it makes sense (which is why the feature exists):


- You want to share logic between several servers / microservices and you don’t want to replicate the logic in several languages / services
- The stored procedure logic all relates to a single transaction that shouldn’t be committed until all of the logic is executed
- You have a table that’s entirely dependent on another table’s changes or data


A useful framework to apply: is the logic required for data consistency or integrity? If so, it makes sense to store in the database. If not, it should be in your server side code.


## Performance implications of stored procedures


## Performance implications of stored procedures


Like any peripheral feature in a database (see: [indexes](https://planetscale.com/blog/how-do-database-indexes-work)), there are performance implications for stored procedures in Postgres. In general, if you’re executing SQL in your stored procedures, they should run pretty much as quickly as raw SQL.


However – if your procedure is defined in anything other than SQL, it’s basically [a black box to the query planner](https://www.cybertec-postgresql.com/en/avoiding-unnecessary-stored-procedure-calls-in-postgresql/). If you have a particularly strong reason to use another language (Python, C, etc.) do so, but keep in mind that you’re going to take a performance hit.


If you’re writing your stored procedure in pgSQL, functions execute those commands like [prepared statements](https://www.postgresql.org/docs/current/sql-prepare.html). Prepared statements help you optimize the performance of your queries, but work specifically well when you plan on running a large number of relatively similar queries in a single DB session by pre-analyzing your queries before executing them. If that’s not your use case, using prepared statements can actually *slow down* your query’s execution, which in turn would [apply to stored procedures as well](https://dba.stackexchange.com/questions/8119/function-performance).


On the whole though, both of these issues are avoidable and arguably pretty niche. For most use cases, you won’t suffer much perf-wise from using a stored procedure vs. application layer logic.


## Next steps


## Next steps


In this post, we learned the basics of stored procedures in Postgres, discussed when you might want to use them, and considered the performance implications of stored procedures versus other query types. Stored procedures are a great option when you have complex query logic that should be shared among multiple consumers of a database, like micro-services built in different programming languages. For more information on stored procedures in Postgres, you can [reference the official documentation here](https://www.postgresql.org/docs/current/sql-createprocedure.html). To learn more about using Postgres to build internal applications with Retool, [check out the Postgres connector docs here](https://docs.retool.com/docs/postgresql-integration)!
