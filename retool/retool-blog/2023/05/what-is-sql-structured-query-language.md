*This blog post was published on May 01, 2023.*

# What is SQL (Structured Query Language)?


**As the omnipresent language for communicating with relational databases nears 50, we explore some essential SQL concepts, and the evolving landscape around it.**


SQL, or Structured Query Language, is a multi-dialect, domain-specific language designed to manage data in relational databases like MySQL or Postgres. It’s a very old language in computer science years, sparked by IBM scientist Edgar Frank “Ted” Codd’s 1970 paper “[A Relational Model of Data for Large Shared Data Banks](https://www.seas.upenn.edu/~zives/03f/cis550/codd.pdf?ref=retool-blog).” Later that decade, Don Chamberlin and Ray Boyce, also IBM scientists, were tasked with creating a query language for IBM’s relational database, System R—and created what would eventually be called SQL. The rest, as they say, is history.


Ready? Let's start our exploration of SQL with some basics.


## How do developers use SQL?


## How do developers use SQL?


Today, SQL is [the most popular](https://learnsql.com/blog/most-popular-databases-2022/?ref=retool-blog) data querying language for relational databases. (Some non-relational databases use a different, but SQL-like syntax, too.) It’s used by software developers, database administrators, and others as they query, manage, and manipulate data in databases. And its influence is enormous: there are countless SQL databases, [with leading projects](https://learnsql.com/blog/most-popular-databases-2022/?ref=retool-blog) including [Postgres](https://retool.com/integrations/postgresql?ref=retool-blog), [MySQL](https://retool.com/integrations/mysql?ref=retool-blog), SQLite, [Microsoft SQL Server](https://retool.com/integrations/microsoft-sql-server?ref=retool-blog), and MariaDB.


In fact, SQL has achieved a “lingua franca” status for data access. Similar to how JavaScript is a common example for general-purpose scripting and programming, SQL is omnipresent for anything related to data querying and manipulation. Even in a world of ORMs (object relational mapping software) and abstraction layers, raw SQL is often still necessary.


## What are common SQL commands?


## What are common SQL commands?


SQL commands are the instructions you send to the database. Some of the most common SQL commands are `CREATE`, `INSERT`, `SELECT`, `UPDATE`, and `DELETE`.


## CREATE


## CREATE


The `CREATE` command is used to create data structures in a database. `CREATE` is used to both create tables and create relationships between those tables. For `CREATE` to work, the developer needs to provide the relevant data types or tables for the table or relationships respectively.


## INSERT


## INSERT


The `INSERT` command is used to add entries to a table. An `INSERT` command would look something like the following:


This adds a new `customer` to the `customers` table with the name Jane Smith, email jane.smith@example.com, and phone number 555-555-5555.


## SELECT


## SELECT


The `SELECT` command is used to fetch specific columns from a table. Which rows are accessed could be constrained with a `WHERE` clause, and all columns can be accessed with the wild-card character `*`. For example, a `SELECT` statement might looking something like this:


`SELECT name, email FROM users WHERE age > 18;`


As in the above example, `SELECT` commands are often paired with `WHERE` clauses which filter the data that is retrieved.


## UPDATE


## UPDATE


The `UPDATE` command is used to make changes to existing entries in a table. An example would look like:


`UPDATE users SET email = 'new@example.com' WHERE id = 123;`


`UPDATE` commands are almost always paired with a `WHERE` clause because they’re typically targeting a single entry or tight collection of entries.


## DELETE


## DELETE


Predictably, the **DELETE** command deletes entries from a database. For example:


`DELETE FROM employees WHERE id = 1;`


Like `UPDATE`, `DELETE` commands are typically paired with a `WHERE` clause to specify which data is being deleted. (If *all* data is to be deleted from a table, developers typically skip `DELETE` and use the efficient `TRUNCATE TABLE` command.)


## What does a schema written in SQL look like?


## What does a schema written in SQL look like?


SQL is used to define table schemas, which dictate the various types of data stored in a table. It also outlines data’s relationships with other fields in other tables. Table schemas are the core building block of how relational databases work.


For example, using SQL to create two tables with relationships between the tables might look like:


In this example, the `orders` table has a foreign key relationship with the `users` table. The `user_id` field in the orders table references the `id` field in the `users` table. Because the `id` field is the primary key, it is used by the database to efficiently look up values.


## What are SQL dialects?


## What are SQL dialects?


If you’re already familiar with SQL, you may have come across some other flavors of it, too. That’s because not unlike many spoken languages, SQL has [dialects](https://arctype.com/blog/sql-dialects/?ref=retool-blog). Each of these is tuned to a specific database program. While SQL dialects share a similar vocabulary— `SELECT`, `FROM`, `WHERE`, `JOIN`, `LIMIT`, etc.—dialects might differ in how punctuation is used, what commands have defaults, and what logical elements are permitted. For instance, [while SQL itself is not Turing-complete, PG/SQL, or Postgres’s SQL dialect, is](https://news.ycombinator.com/item?id=35320722&ref=retool-blog). (That is, it has the same logical capacity as any other Turing-complete language.)


[A common misconception](https://www.quora.com/Why-wasnt-SQL-ever-standardized-across-implementations?ref=retool-blog) is that SQL lacks a standardized syntax. But [SQL is standardized](https://www.itl.nist.gov/div897/ctg/dm/sql_info.html?ref=retool-blog#:~:text=SQL%20is%20a%20popular%20relational,International%20Electrotechnical%20Commission%20(IEC).)) by ANSI (American National Standards Institute), who are more or less *the* people for standardization. What’s more at play here is that there are many relational databases, most trying to optimize for a certain use case. Achieving their specific optimizations might require [adding something new and independent of the ANSI SQL standard](https://www.quora.com/Why-wasnt-SQL-ever-standardized-across-implementations?ref=retool-blog). Eventually, if the optimization becomes popular, ANSI may even add it to the standard. (Though by then, competing databases might have already added their own flavor of the feature—and the dialect proliferation continues!)


## Why do developers have a love/hate relationships with SQL?


## Why do developers have a love/hate relationships with SQL?


It’s no secret that SQL is a language that [most developers know](https://bootcamp.berkeley.edu/blog/most-in-demand-programming-languages/?ref=retool-blog#:~:text=According%20to%20Stack%20Overflow%27s%202020,%25)%20and%20Java%20(38.4%25).), but [very few prefer](https://www.reddit.com/r/SQL/comments/2ht49w/why_do_people_hate_sql/?ref=retool-blog). But why?


## A different structure


## A different structure


One common explanation is that SQL doesn’t look like most programming languages. Take, for instance, this SQL implementation of adding two integers.


This looks very different from a JavaScript implementation of the same function. It’s not exactly controversial to say that the JavaScript version is much simpler:


`const add = (a, b) => a + b;`


Even in a somewhat tricky language, like C, the function is more readable:


Granted, this difference in design is well-warranted. JavaScript, C, and most other languages are designed to execute arbitrary logic and have a syntax that represents that. SQL, on the other hand, was designed to transverse and modify relational data. A more typical SQL query would look like the following statement. (This one fetches users that live in California in ascending order based on `name`.)


## A tough runtime


## A tough runtime


SQL is notorious for returning unhelpful errors. This is partially because SQL statements, unlike most statements in languages like JavaScript, are very long. SQL statements involve filtering data, sorting data, joining data, etc.


For instance, take the erroneous query:


which, on MariaDB, results in the [following error message](https://stackoverflow.com/questions/43815200/syntax-error-message-for-mysql?ref=retool-blog):


`#1064 — You have an error in your SQL syntax; check the manual that corresponds to your MariaDB server version for the right syntax to use near 'CREATE TABLE IF NOT EXISTS `product` (`


SQL lets you know about the syntax error but gives very little detail about where the error is. In this error, it’s implied that the syntax issue is near the start of the statement, but in reality, it’s a missing parenthesis at the end!


Of course, this isn’t too different from other languages—but because those languages tend to have shorter statements (like `const a = 45;`), the syntax error can be a bit more obvious.


## High stakes


## High stakes


SQL is often used to interface with massive amounts of data in a database. Given that databases often don’t have an easy “undo” function, a small mistake in SQL could have significant consequences.


Imagine the following update statement:


This statement compiles and runs, but it’s incorrectly setting a flag for users under the age of 65. (The correct statement would flag users above the age of 65.) This is a simple example of how easy it is to make a big mistake. Given SQL’s unique syntax, developers tasked with writing complex SQL are often stressed that a small mistake could mess up a *lot* of data. While database backups can undo some mistakes, it’s not as simple as hitting Control+Z, and data loss may still occur depending on when the last backup was saved.


## Is that everything I need to know about SQL?


## Is that everything I need to know about SQL?


No way—you could spend ages digging into how JOINs work, learning to create Views, and uncovering SQL’s memory utilization. But if you’re looking for the essentials, know that SQL is a massively successful language for querying data from relational databases. You can use it to run applications of all sorts, leveraging popular products like [Postgres](https://retool.com/integrations/postgresql?ref=retool-blog), [MySQL](https://retool.com/integrations/mysql?ref=retool-blog), or [Oracle](https://retool.com/integrations/oracle?ref=retool-blog). (Try [building a SQL GUI](https://retool.com/use-case/sql-gui?ref=retool-blog)!)


And plenty of opportunities lie ahead. With [recent advancements in large language models (LLMs)](https://blog.dataiku.com/large-language-model-chatgpt?ref=retool-blog) such as [ChatGPT](https://openai.com/blog/chatgpt?ref=retool-blog), we’re seeing them get pretty good [at writing SQL](https://medium.com/geekculture/using-chatgpt-to-learn-sql-53067465076e?ref=retool-blog)—and optimizing it. (Not only does SQL already have an English-like format, but it also has ridiculous amounts of online documentation that LLMs were trained on.) At Retool, for example, we’ve released a GPT-powered [Smart Block](https://retool.com/blog/gpt4-in-retool/) that enables developers to write SQL by simply describing a query… and that’s just *one* example of how SQL can continue to permeate and proliferate.


In short? SQL is flourishing, the ecosystem for writing and managing it is only improving, there’s plenty to learn today and tomorrow—and surviving SQL’s error messages will only make you stronger.


*Looking for a SQL GUI for your data warehouse? Need to build a SQL admin panel? Thinking about CRUD operations? We’ve got you covered.*
