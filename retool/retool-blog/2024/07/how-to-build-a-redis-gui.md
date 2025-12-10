*This blog post was published on July 22, 2024.*

# Building a Redis GUI in Retool


Redis is one of the wonders of the software world. Its versatility, lightning-fast performance, and ease of use as an in-memory data structure store, cache, and message broker have made it a cornerstone of so many applications.


Managing Redis without a GUI, though, can be more challenging for non-technical teams. Knowing what data is stored, how it's structured, and [how to manipulate it efficiently](https://retool.com/blog/cascading-filters-retool) often requires specialized tools and a deep understanding of Redis commands. This means it's off-limits to the end users who might need it most: sales teams that need [up-to-date dashboards](https://retool.com/blog/building-an-admin-console-in-react-admin), customer support reps who need real-time user session information, or product managers tracking feature usage metrics live.


Building easy-to-use [GUIs for Redis](https://retool.com/blog/top-redis-guis) data is an excellent way for developers to empower their non-technical colleagues and abstract away the complexities of Redis commands.


Let’s get started with this guide to building a Redis GUI in Retool.


## Connecting Redis to Retool


## Connecting Redis to Retool


For this tutorial, we’ll use a cloud-hosted Redis instance from [Redis.io](https://redis.io/). If you’re interested in a Redis GUI, you likely already have a Redis instance up and running somewhere. If not, this is a good option.


You’ll just need four parameters to connect:


- The endpoint URL. Here, that is “redis-11337.c323.us-east-1-2.ec2.redns.redis-cloud.com”
- The port. Here, that is “11337”
- Your username. Here, that is “default”
- Your password. Here, that is “wh@tD0y0uTh!nkWe'r3$tup1d?”


Log into Retool, then within your dashboard, we first want to set up a new resource:


Scroll down to “Databases,” and choose Redis:


This is where we’re going to need the parameters above. First, name your Redis resource, then add the host, port, username, and password:


With those, we can then hit “Test connection” to test everything is working correctly:


It is! Then hit “Create resource,” and we’re ready to rock.


## Creating our Redis GUI


## Creating our Redis GUI


What are we going to create? In our [SQL GUI tutorial](https://retool.com/blog/how-to-build-a-sql-gui), we created an interface for a customer table that gives us more information about each customer. We could do the same thing here, but this data type isn’t Redis’ forte.


The point of in-memory stores is to store data that needs to be accessed quickly and frequently. For our Redis GUI, we will focus on creating an interface that showcases Redis' strengths. We will create that staple of SaaS sales teams everywhere—the sales leaderboard. Here’s our GUI:


We’ve prepopulated Redis with some sales data for each of our reps. Basically, within Redis, we have:


Sales Leaderboard (Sorted Set):


- Key: `sales:leaderboard`
- Members: Sales representative names
- Scores: Total sales amount for each rep
- Purpose: Quickly retrieve top performers and total sales per rep


Individual Sale Records (Hashes):


- Key pattern: `sale:{id}`
- Fields: `rep:` Name of the sales representative, `amount:` Sale amount, `timestamp:` Time of the sale
- Purpose: Store detailed information about each sale


Sales Counter (String):


- Key: `sales:next_id`
- Value: An incrementing integer
- Purpose: Generate unique IDs for new sales


Recent Sales (Sorted Set):


- Key: `sales:recent`
- Members: Sale IDs (in the format `sale:{id}`)
- Scores: Timestamp of the sale
- Purpose: Maintain an ordered list of recent sales for quick access


We’re looking to update this information (individual sales records) or show this data (leaderboard, counter, recent sales) within our GUI. To create our GUI, we’ve used a few Retool components:


- A [Key-Value component](https://docs.retool.com/apps/web/guides/components/key-value) to show the top 3 sales representatives with their names, and total sales.
- There's a [Select component](https://docs.retool.com/reference/components/web/select-inputs/select) for choosing a sales representative.
- The "Sale Amount" field is a [currency input](https://docs.retool.com/reference/components/web/number-inputs/currency) component.
- There's a New Sale [button](https://docs.retool.com/reference/components/web/buttons/button) component.
- The "Number of sales" and "Latest Sale" sections use [statistic](https://docs.retool.com/reference/components/web/presentation/statistic) components to display large numbers with labels.


Various [text](https://docs.retool.com/reference/components/web/presentation/text) components are used for labels, and the entire interface is wrapped in a [container](https://docs.retool.com/reference/components/web/containers-forms/container) component for layout purposes.


## Creating our Redis queries


## Creating our Redis queries


Now, let’s go underneath the GUI to see how it works. Querying Redis is a little different from building an SQL GUI. Redis has its own set of commands to read and write to the database, like [GET](https://redis.io/docs/latest/commands/get/), [SET](https://redis.io/docs/latest/commands/set/), and [DEL](https://redis.io/docs/latest/commands/del/) (to retrieve, set, and delete keys, respectively).


In our case, we need to use some of the more specialized commands to get the data we need. For instance, we’re going to:


- Retrieve the top-performing sales reps using ZREVRANGE on `sales:leaderboard`
- Add new sales and update rep totals atomically using ZINCRBY on `sales:leaderboard`
- Fetch recent sales efficiently using ZREVRANGE on `sales:recent`
- Access detailed information about any specific sale using HGETALL on `sale:{id}`


Let’s start with populating our Key-Value components with the top performers. Here’s what this is going to look like within the Retool Code interface:


The Redis command we are using is:


This retrieves all members of the leaderboard, sorted from highest score (sales amount) to lowest. The -1 means "to the end of the set". WITHSCORES includes the scores (total sales amounts) alongside the members (sales reps).


If this was SQL, we could use this output to quickly create a table. But Redis doesn’t respond with easy-to-manipulate tabular data. Instead, we have to do some JS-fu to get it in the correct format for our component. Here’s our JavaScript transformer:


All this does is extract the name and total sales for the person at the top of the list. We can then use this data in one of our Key-Value components using:


Where i is the index for the rep we want. For instance, if we want the first person in the list, we use:


For the number of sales, we use this command:


This returns the number of members in the sorted set, corresponding to the total sales recorded. This then becomes the value of one of our statistic components using:


Getting the most recent sales data is a little more interesting. We need two different Redis commands to get this information. First, we want to get the key for the most recent sale. We do this by using:


This command returns the ID of the most recent sale (e.g., "sale:123"). We can then use this as the input to another command:


HGETALL returns all fields and values of the hash stored at that key. In this case, we get the rep name and value for the most recent sale that we can then add to our other statistic component. We make the value:


And we can make the caption the name of the rep for completeness:


The only other data we need to initialize our GUI is a list of reps for our selected component. We can get that using the same command for our leaderboard:


Along with our transformer:


This creates a list of names that we add to our select using:


Great! With this, our leaderboard will load our prepopulated data from Redis. But obviously, we want a way to add sales to the database and update the leaderboard. To do that, we will take the rep selected in our dropdown and the amount in the currency field and add them to Redis when the “New Sale 🎉” button is pressed.


This is going to require some daisy-chaining of queries. Luckily, in Retool, we can trigger one query by clicking the button and then have each subsequent query triggered by the previous queries. Let’s first create an `incr_sales query`:


This will create an ID for our new sales. With that ID, we can then set the sales information in Redis. We’ll create an add_sale query that incr_sales will trigger:


Here, we use [HMSET](https://redis.io/docs/latest/commands/hmset/) to create a new hash in Redis representing a single sale. The key for this hash is 'sale:' followed by the new ID we just generated. We set multiple fields in this hash: the rep's name, the sale amount, and the timestamp of the sale. The values for the rep and amount come from our components, while the timestamp is generated using Moment.js built into Retool.


We then set this as the query within the incr_sales event handler -> success:


This will then trigger an `add_recent_sale` query:


Here, we add the new sale to our 'sales:recent' sorted set. The [ZADD](https://redis.io/docs/latest/commands/zadd/) command adds a new member to a sorted set. In this case, the score is the current timestamp from Moment, which allows us to keep the sales ordered by time. The member we're adding is the key to the sale hash we created.


Finally, we use that to trigger `update_leaderboard`:


Here, we update the sales leaderboard by incrementing the score of the sales rep who made the sale. [ZINCRBY](https://redis.io/docs/latest/commands/zincrby/) increases the score of a member in a sorted set by the specified amount. In this case, we're increasing the rep's score (total sales) by the amount of the new sale.


Let’s use it. Emma is crushing it and just made a $20k sale. Baller:


Then, we can see the updated leaderboard with the new sale:


Now Emma can show her team how much she's closed in her new Redis GUI.


## It’s time to build your own Redis GUI


## It’s time to build your own Redis GUI


That's it. We've created a GUI for underlying Redis data using Retool. You can reuse this pattern whether your Redis data is sales, user activity logs, real-time analytics, caching, session management, gaming, inventory, or any other use case requiring fast, frequent data access. Now, your internal teams can have easy-to-use data at their fingertips.


[Sign up](https://login.retool.com/auth/signup?source=navbarcta) for free to start building your own Redis GUI in Retool now.
