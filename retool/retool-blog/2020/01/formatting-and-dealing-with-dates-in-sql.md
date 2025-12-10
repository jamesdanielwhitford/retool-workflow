*This blog post was published on January 21, 2020.*

# Formatting and dealing with dates in SQL


**It’s 3AM, and you’re sleeping soundly in your room**. But slowly, your sweet dream turns into a nightmare: all of the queries you wrote earlier in the day are parsing dates wrong, your app is down, and your boss is angry. It turns out migrating from Redshift to Bigquery was not “as easy as 123” and your DBA switched all of your timestamps to unix time. Nice.


Nobody likes dates, especially programmers, but they’re a critical part of pretty much every application. In Javascript you’ve got Moment, but parsing dates in [SQL](https://retool.com/blog/what-is-sql-structured-query-language/) is a bit more complex. This post will run through how you can effectively work with dates in SQL, resolve your issue quickly, and get back to bed.


> Sidebar: With Retool you can build and internal tools remarkably fast using 50+ drag-and-drop components (including date and time pickers).Get started for free👉


## SQL dialects and function prototypes


## SQL dialects and function prototypes


Part of why writing SQL is annoying is that there are hundreds of different flavors. Syntax is slightly different from MySQL to PostgreSQL (for example), and some dialects have functions that others don’t (e.g. `PIVOT` in Snowflake). When you’re working with dates, there are prototypes for types of functions: even though the exact syntax might differ between dialects, the idea is the same. We’ll tackle 5 broad categories:


- **Formatting**
- **Time differences / deltas**
- **Intervals**
- **Time zones**
- **Current times**


For each function prototype, we’ll provide the right syntax and documentation for 5 of the more popular SQL dialects:


- [MySQL](https://www.mysql.com/) – the world’s most popular open source relational database (thanks, Oracle)
- [PostgreSQL](https://www.postgresql.org/) – the world’s second most popular open source relational database, and a developer favorite for syntax
- [BigQuery](https://cloud.google.com/bigquery/) – Google’s cloud based data warehouse that shares SQL syntax with other GCP databases (Standard SQL)
- [Redshift](https://aws.amazon.com/redshift/) – Amazon’s cloud based data warehouse (or at least one of them)
- [Presto](https://prestodb.io/) – a popular open source query engine built by Facebook and often used with HDFS / Hive


Something that often gets confusing is the difference between `DATE` and `TIMESTAMP`. A `TIMESTAMP` is just a `DATE` with an additional two levels of precision: fractional seconds and fractional seconds with time zones.


In general, we’ll use “date” in this tutorial but the distinction isn’t super important. Let’s go!


## Formatting


## Formatting


Dates never seem to be in the format you want them to be in.


Computers interpret dates in all different formats, from unixtime to strings and timestamps, and they’re usually not friendly to each other. Here are the function prototypes:


- `FROM_UNIXTIME()` – convert a unix time date into a normal date.
- `TO_UNIXTIME()` – convert a regular date format into a unix time date.
- `TO_DATE()` – convert a string to a date format. Sometimes you’ll need to specify what format the string is in through the function arguments.
- `FORMAT_DATE()` – convert a date into a string. This function is usually used to format dates in specific ways as strings, so the arguments are the important part.


Unix time (which is also called epochs time) is kind of funky: it corresponds to the number of seconds that have elapsed since January 1st, 1970. A typical unix timestamp might look like this: `1284352323`.


Here’s how these different conversion functions look across major SQL dialects:


**Function** **MySQL** **PostgreSQL** **BigQuery** **Redshift** **Presto** Convert unix time to date format [FROM_UNIXTIME()](https://dev.mysql.com/doc/refman/5.5/en/date-and-time-functions.html#function_from-unixtime) [TO_TIMESTAMP()](https://www.postgresql.org/docs/current/functions-datetime.html) [DATE_FROM_UNIX_DATE()](https://cloud.google.com/bigquery/docs/reference/standard-sql/date_functions#date_from_unix_date) [TIMESTAMP 'epoch' + your_timestamp_column * INTERVAL '1 second'](https://stackoverflow.com/questions/39815425/how-to-convert-epoch-to-datetime-redshift) [FROM_UNIXTIME()](https://prestodb.io/docs/current/functions/datetime.html) Convert date format to unix time [UNIX_TIMESTAMP()](https://dev.mysql.com/doc/refman/5.5/en/date-and-time-functions.html#function_unix-timestamp) [EXTRACT(EPOCH FROM TIMESTAMP )](https://www.postgresql.org/docs/current/functions-datetime.html#FUNCTIONS-DATETIME-EXTRACT) [UNIX_DATE()](https://cloud.google.com/bigquery/docs/reference/standard-sql/date_functions#unix_date) [DATE_PART(EPOCH, )](https://docs.aws.amazon.com/redshift/latest/dg/r_DATE_PART_function.html) [TO_UNIXTIME()](https://prestodb.io/docs/current/functions/datetime.html) Convert string to date format [STR_TO_DATE()](https://dev.mysql.com/doc/refman/8.0/en/date-and-time-functions.html#function_str-to-date) [TO_DATE()](https://www.postgresql.org/docs/current/functions-formatting.html) [PARSE_DATE()](https://cloud.google.com/bigquery/docs/reference/standard-sql/date_functions#parse_date) [TO_DATE()](https://docs.aws.amazon.com/redshift/latest/dg/r_TO_DATE_function.html) [DATE_PARSE()](https://prestodb.io/docs/current/functions/datetime.html) Convert date to string format [DATE_FORMAT()](https://dev.mysql.com/doc/refman/8.0/en/date-and-time-functions.html#function_date-format) [TO_CHAR()](https://www.postgresql.org/docs/current/functions-formatting.html) [FORMAT_DATE()](https://cloud.google.com/bigquery/docs/reference/standard-sql/date_functions#format_date) [TO_CHAR()](https://docs.aws.amazon.com/redshift/latest/dg/r_TO_CHAR.html) [DATE_FORMAT()](https://prestodb.io/docs/current/functions/datetime.html)


Here’s how we’d use these functions in Postgres, with expected inputs and outputs:


There’s a whole “language” of string formatting arguments that developers need to frantically search Google for every time they use them. Almost every single dialect follows the C strftime standard, except for Postgres. These are usually the same across `TO_DATE()` and `FORMAT_DATE()`.


**Subscribe to the Retool monthly newsletter**
Once a month, we send out top stories (like this one) along with Retool tutorials, templates, and product releases.


## Date rounding


## Date rounding


Date rounding lets you lower the specificity of your date; this is useful for aggregations and looking at trends over time. The prototype function here is `DATE_TRUNC()`, which truncates your date to a lower level of specificity, like month or year. Here’s how things look across dialects:


**Function** **MySQL** **PostgreSQL** **BigQuery** **Redshift** **Presto** Truncate date specificity [DATE_FORMAT()](https://dev.mysql.com/doc/refman/8.0/en/date-and-time-functions.html#function_date-format) [DATE_TRUNC()](https://www.postgresql.org/docs/current/functions-datetime.html#FUNCTIONS-DATETIME-TRUNC) [DATE_TRUNC()](https://cloud.google.com/bigquery/docs/reference/standard-sql/date_functions#date_trunc) [DATE_TRUNC()](https://docs.aws.amazon.com/redshift/latest/dg/r_DATE_TRUNC.html) [DATE_TRUNC()](https://prestodb.io/docs/current/functions/datetime.html)


For a more concrete example of when you’d use a date truncation function, imagine we have a table of order where each row represents an order, and each order has a date. If we want to look at order growth month over month, we’d use a truncation function in Postgres:


The `DATE_TRUNC()` function grabs the month and year from the date so you can get a monthly view.


## Date parts


## Date parts


If you have a timestamp, date part functions will pick out a particular part of that timestamp; this is useful if you want to display what day of the week a user logged in, what hour someone made an order, or aggregate event data by month to see which months of the year your website gets the most traffic. Our function prototype:


- `DATE_PART()` – extract a specific part of a date, like the day of the week or year.


Here’s how it plays out across different types of SQL:


**Function** **MySQL** **PostgreSQL** **BigQuery** **Redshift** **Presto** Extract specific part of date [EXTRACT()](https://dev.mysql.com/doc/refman/8.0/en/date-and-time-functions.html#function_extract) [DATE_PART()](https://www.postgresql.org/docs/current/functions-datetime.html) [EXTRACT()](https://cloud.google.com/bigquery/docs/reference/standard-sql/date_functions#extract) [DATE_PART()](https://docs.aws.amazon.com/redshift/latest/dg/r_DATE_PART_function.html) [EXTRACT()](https://prestodb.io/docs/current/functions/datetime.html)


In Postgres, we can extract just the day of a user’s order using `DATE_PART()`:


Each SQL dialect has different approaches for how to specify data parts to extract, so be sure to check the documentation linked in the table above.


## Differences / Deltas


## Differences / Deltas


If you need to calculate the duration or difference between two dates, most SQL dialects have functions for that. The popular one here is DATE_DIFF():


- `DATE_DIFF()` – get the difference between two dates in any specificity (days, years).


If you want to get the difference between two dates in days (i.e. how many days exist between date number one and date number two) you’d use something like `DATE_DIFF(‘day’, ‘2019-01-01’, ‘2019-01-06’)`. Weirdly, in some languages, time deltas are their own data type (see, for example, [the Pandas package in Python](https://pandas.pydata.org/pandas-docs/version/0.23.4/generated/pandas.Timedelta.html)). Here’s how these functions line up:


**Function** **MySQL** **PostgreSQL** **BigQuery** **Redshift** **Presto** Get difference between two dates at some specificity [DATEDIFF()](https://dev.mysql.com/doc/refman/8.0/en/date-and-time-functions.html#function_datediff) [Subtraction](http://www.sqlines.com/postgresql/how-to/datediff) [DATE_DIFF()](https://cloud.google.com/bigquery/docs/reference/standard-sql/date_functions#date_diff) [DATEDIFF()](https://docs.aws.amazon.com/redshift/latest/dg/r_DATEDIFF_function.html) [DATE_DIFF()](https://prestodb.io/docs/current/functions/datetime.html)


Here’s how we’d use this in Postgres:


A closely related cousin to time deltas is interval functions.


## Intervals


## Intervals


Intervals let you add and subtract time from dates in SQL. This kind of function is useful for calculating rolling widows, like filtering your data for every record in the past 7 days or the past year.


- `DATE_ADD()` – add an amount of time to a date.
- `DATE_SUB()` – subtract an amount of time from a date.
- `INTERVAL` – use plus and minus signs to add time to a date.
- `PARSE_DURATION()` – parse a formatted duration into a date. This is useful if you want to create a duration from scratch instead of subtracting two dates from each other.


The first two behave like normal functions, but in Postgres and Presto, using the `INTERVAL` operator is funky.


**Function** **MySQL** **PostgreSQL** **BigQuery** **Redshift** **Presto** Add time to a date [DATE_ADD()](https://dev.mysql.com/doc/refman/8.0/en/date-and-time-functions.html#function_date-add) [+ INTERVAL](https://www.postgresql.org/docs/9.1/functions-datetime.html) [DATE_ADD()](https://cloud.google.com/bigquery/docs/reference/standard-sql/date_functions#date_add) [DATEADD()](https://docs.aws.amazon.com/redshift/latest/dg/r_DATEADD_function.html) [DATE_ADD()](https://prestodb.io/docs/current/functions/datetime.html) Subtract time from a date [DATE_SUB()](https://dev.mysql.com/doc/refman/8.0/en/date-and-time-functions.html#function_date-sub) [- INTERVAL](https://www.postgresql.org/docs/9.1/functions-datetime.html) [DATE_SUB()](https://cloud.google.com/bigquery/docs/reference/standard-sql/date_functions#date_sub) [DATEADD() with negative values](https://docs.aws.amazon.com/redshift/latest/dg/r_DATEADD_function.html) [DATE_ADD() with negative values](https://prestodb.io/docs/current/functions/datetime.html) Extract date difference [MAKE_INTERVAL()](https://www.postgresql.org/docs/current/functions-datetime.html) [PARSE_DURATION()](https://prestodb.io/docs/current/functions/datetime.html)


The `INTERVAL` operator in SQL has unusual syntax: you usually need to use the keyword, follow it with a number in single quotes, and then a date interval. In Presto, for example, you can add one day to your date by using `<some_date> + INTERVAL ‘1’ day`. Notice how the string quotes are only around the quantity (1) and not the chosen interval (day).


If we wanted to see the number of orders users have made in the past 7 days:


And here’s how we’d use the `MAKE_INTERVAL()` function in Postgres:


## Time zones


## Time zones


Time zones are one of the biggest nightmares in date handling, and chances are you’re not sitting in UTC right now. Thankfully, most SQL dialects have a bunch of functions to handle TZ conversion. Our function prototypes:


- `AT_TIMEZONE()` – add a timezone to a date. Useful if the date doesn’t have an existing timezone attached to it.
- `CONVERT_TZ()` – convert between timezones. Useful if that date already has an existing timezone.


Timezones also rear their ugly head when dealing with string parsing and date formatting. Here’s how these functions line up across dialects:


**Function** **MySQL** **PostgreSQL** **BigQuery** **Redshift** **Presto** Add timezone to a date [CONVERT_TZ()](https://dev.mysql.com/doc/refman/8.0/en/date-and-time-functions.html#function_convert-tz) or system settings [AT TIME ZONE](https://www.postgresql.org/docs/current/functions-datetime.html#FUNCTIONS-DATETIME-ZONECONVERT) [In strings](https://cloud.google.com/bigquery/docs/reference/standard-sql/timestamp_functions#timezone_definitions) [AT TIME ZONE](https://docs.aws.amazon.com/redshift/latest/dg/r_AT_TIME_ZONE.html) [AT TIME ZONE](https://prestodb.io/docs/current/functions/datetime.html) Convert date to timezone or convert between timezones [CONVERT_TZ()](https://dev.mysql.com/doc/refman/8.0/en/date-and-time-functions.html#function_convert-tz) [AT TIME ZONE](https://www.postgresql.org/docs/current/functions-datetime.html#FUNCTIONS-DATETIME-ZONECONVERT) [FORMAT_DATE()](https://www.pascallandau.com/bigquery-snippets/convert-timestamp-date-datetime-to-different-timezone/) [CONVERT_TIMEZONE()](https://docs.aws.amazon.com/redshift/latest/dg/CONVERT_TIMEZONE.html) [AT TIME ZONE](https://prestodb.io/docs/current/functions/datetime.html)


Here’s how we’d add a timezone to a user’s click event or convert between timezones in Postgres:


In a few of these dialects, you use the same function (`AT TIMEZONE`) to add a timezone to a date, as well as convert a date that already has a timezone to a different one. MySQL also has a dedicated function (`UTC_DATE()`) for converting dates to UTC time. For more about MySQL timezones, check out this wonderful cheatsheet.


## Current times


## Current times


The last big category of time related functionality is getting the current time. This kind of functionality is useful in similar cases as intervals, like building a rolling window. Because most of these functions return timestamps, they’re often used in conjunction with something like `DATE_TRUNC` to pick the right intervals.


- `NOW()` – gets the current timestamp at query run time.


This is a pretty popular series of functions, so there are often a bunch of aliases. Here’s how things stack up across SQL flavors:


**Function** **MySQL** **PostgreSQL** **BigQuery** **Redshift** **Presto** Get the current timestamp [NOW()](https://dev.mysql.com/doc/refman/8.0/en/date-and-time-functions.html#function_now), [CURTIME()](https://dev.mysql.com/doc/refman/8.0/en/date-and-time-functions.html#function_curtime) [CURRENT_DATE](https://www.postgresql.org/docs/current/functions-datetime.html#FUNCTIONS-DATETIME-CURRENT) or 10 others [CURRENT_DATE()](https://cloud.google.com/bigquery/docs/reference/standard-sql/date_functions) [CURRENT_DATE](https://docs.aws.amazon.com/redshift/latest/dg/r_CURRENT_DATE_function.html) [NOW()](https://prestodb.io/docs/current/functions/datetime.html)


General best practice is to keep all of your dates and timestamps in UTC time, and display them based on the client’s timezone. If we wanted to log the time that a user logs in using Postgres, here’s what our query might look like:


Keep in mind that some of these functions return a date that’s tied to the timestamp that your system is set to, which can vary pretty widely across database engines. Postgres returns UTC by default when using `CURRENT_TIMESTAMP`, so no worries here.


The truth is that as useful as some of these dialects are, scripting languages are often easier to parse dates in ([Moment.js](https://momentjs.com/) is a really popular one for Javascript). If you’d prefer to use more fluid programming languages like JS to work with your relational data that's already in a SQL database, give Retool a spin.


> Retool gives you a complete set powerful building blocks for building internal tools:Assemble your app in 30 seconds by dragging and dropping from50+ pre-built components. Connect to dozens ofdata integrationsand anything with a REST or GraphQL API.Get started for free👉
