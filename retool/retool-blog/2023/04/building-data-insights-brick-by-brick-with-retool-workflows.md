*This blog post was published on April 27, 2023.*

# Building data insights brick-by-brick with Retool Workflows


Analyzing and visualizing data is a crucial part of any business or organization, but it can be tedious and time-consuming. As someone who likes finding ways to save time and effort, I’m game to explore anything that can make this kind of work faster and easier. That’s where Retool Workflows come in.


Retool Workflows make it easy for developers to create automated processes that send custom alerts, and analyze and visualize data using a graphical interface—and to run those processes on a schedule.


With [Python support added to Retool Workflows](https://retool.com/blog/introducing-python-in-retool-workflows/), I wanted to play around and do some fun data analysis with it. I thought about some datasets to use—IMDb movie ratings, global coffee production statistics, UFO sightings... But I kept coming back to something that I love even as an adult—something that felt a little poetic, given the parallels I recognized with Retool: LEGO!


Just like how LEGO pieces of different shapes and sizes connect to build pretty much anything you can dream up, Retool Workflows provide a way to drag and drop blocks of code, customize them, and connect them to create a seamless automation for data analysis. Building with Retool Workflows is, I realized, like building a LEGO model, but instead of using plastic bricks, you’re using Python/JavaScript code blocks. Instead of creating a castle or a spaceship, you can build a data analysis workflow that streamlines your ETL and reporting tasks.


So, with LEGO as inspiration, allow me to demonstrate how Retool Workflows can be used to analyze data and create stunning visualizations using Python libraries like [pandas](https://pypi.org/project/pandas/), [seaborn](https://pypi.org/project/seaborn/), and [matplotlib](https://pypi.org/project/matplotlib/).


We’ll use [this dataset available on Kaggle.com](https://www.kaggle.com/datasets/rtatman/lego-database?select=sets.csv) to analyze and visualize the following:


- **Number of LEGO sets released over the years:** We’ll dive into the data to see how many LEGO sets were produced each year and track how that number has evolved over time, allowing us to gain insights into the growth of the LEGO world.
- **Average number of pieces per LEGO set over the years:** How many pieces does the average LEGO set contain? We’ll crunch the numbers to find out, and explore how this has changed over time as sets have become more complex and detailed.


You can download the JSON for these workflows here: [Workflow 1: Number of sets produced over the years](https://gist.github.com/ajot/d46a7a01f2cc6c50aa31c369a9f97ae3), and [Workflow 2: Average number of pieces per LEGO set over the years](https://gist.github.com/ajot/8252b64ec7f3b4601cf656acbfe9d704)), and [import it into your Retool account](https://docs.retool.com/workflows/guides/import-and-export).


Ready? Let’s get building.


## Analyzing LEGO set data with Retool Workflows


## Analyzing LEGO set data with Retool Workflows


Here’s the basic outline that we'll be following to build the workflows for each of these analyses:


- **Workflow Start Trigger:** This block will be the starting point of our Retool workflow. We can configure this block to [trigger our workflow](https://docs.retool.com/workflows/guides/triggers) at regular intervals using Schedule/Cron or Webhook.
- **Fetch your data (getLEGOSetsData):** This block will use [SQL](https://retool.com/blog/what-is-sql-structured-query-language/) to query [Retool Database](https://retool.com/database) for the LEGO set data we want to analyze.
- **Customize with code (LEGOSetsPerYear):** This is where the magic happens! We’ll use Python libraries like `pandas`, `seaborn`, and `matplotlib` to analyze the data and create visualizations. For example, we can use `pandas` to group our data by year and then use `seaborn` to create a bar chart showing the number of sets produced each year.
- **Fire an action (UploadToAmazonS3Bucket **and** getS3URL):** Once we have our visualizations, we can save them to a file buffer and then use Retool’s native integration for [Amazon S3](https://docs.retool.com/data-sources/guides/connect/amazon-s3) to upload the files to our S3 bucket. This will allow us to easily share the images with others or include them in reports.
- **SendEmail:** Finally, we’ll use Retool’s native integration for [SendGrid](https://docs.retool.com/data-sources/guides/connect/sendgrid) to send the visualizations in an email. This is a great way to share our analysis with others or to receive automated reports.


Here’s what the final workflow will look like:

Bird's eye view of the final Python workflow to visualize the number of LEGO sets released over the years

## Let’s build the workflow


## Let’s build the workflow


The StartTrigger block is the entry point for the workflow. You can select this to either be a **Schedule/Cron job** or a **Webhook**. We’ll just let it be at its default value, but feel free to play around with it if you like.

You can select the Start Trigger to either be a Schedule/Cron job or a Webhook. 

Click on the “+” button on the left side bar, and then click on “Resource Query”. Then click on the canvas to place it next to the StartTrigger block.



Inside the Resource Query block, choose the source for your database. This could be any of the [data integrations](https://retool.com/integrations/) supported by Retool, including any REST/GraphQL API, or databases like PostgreSQL, DynamoDB, or MongoDB. In this case, I downloaded [this LEGO dataset available on Kaggle.com](https://www.kaggle.com/datasets/rtatman/lego-database?select=sets.csv) in CSV format, and imported it data into Retool’s built-in database using the CSV import feature.


So, we’ll choose `retool_db (postgresql)` as the resource, and then type the SQL query to retrieve the LEGO data set from Retool Database.



You can run each block individually to see the results of that block, like we did to run the SQL query.

Write SQL to get the data for LEGO sets


Now that we have our LEGO data available in our workflow, we’re ready to write some Python code to analyze this data.


## Analysis 1: The number of sets produced over the years


## Analysis 1: The number of sets produced over the years


We’ll add a “Code” block to our workflow, and write some Python code to analyze the data using the Python libraries mentioned earlier.

Add a Code block to write some Python code to analyze the data

## What’s this Python code doing?


## What’s this Python code doing?


To get started, I’ve imported three handy libraries: `pandas`, `seaborn`, and `matplotlib`.


`pandas` is a library that helps us work with tables of data. It’s useful when we have a lot of data to work with or when we need to combine different types of data (like numbers and text), like we do with our LEGO dataset.


`seaborn` helps us make pretty graphs and charts from data. We can use it to visualize data in different ways to better understand patterns and relationships.


`matplotlib` helps us make all kinds of graphs and charts. It’s very versatile, in the sense that we can use it to make simple or complex visualizations. We can use it to make things like line graphs, scatter plots, and bar charts. We’ll use a combination of `seaborn` and `matplotlib` to generate this graph to find out **the number of sets released over the years.**


We also use the library `io` which is a part of Python and helps you work with input and output, like reading and writing files, strings, or byte arrays. We use this to create a file buffer object that stores the image data generated by our plotting libraries in memory as bytes.


We then get the image data from the file buffer object for further use—in this case, we’re storing it in an S3 bucket and using that to send an email.

Visualization of the Number of LEGO Sets Released per Year

💡**Side note:** Apart from the drop off we see in 2017, which is probably because the dataset only covers up until July of that year, it’s quite evident from this chart that LEGO is now producing more sets than in decades past, which is great news.


Next, we’ll connect this to another resource query, this time for an S3 bucket.

Upload the image file to Amazon S3 Bucket using Retool's built-in Amazon S3 integration


To make it easier to reference the URL in our email, we’ll add another little Python code block to clean up the S3 URL, and we’ll grab the link to our file.

Extract the S3 URL from the response sent by Amazon S3 using a Python code block

Finally, we’ll reference that URL in our SendGrid email block.

Send an email using Retool’s built-in SendGrid integration

Here’s what the final workflow looks like:


Bird's eye view of the final Python workflow to visualize the number of LEGO sets released over the years

## Testing and deploying the workflow


## Testing and deploying the workflow


Now that we have the workflow setup, we can test it by clicking on the “Run” button at the top. This will manually run the entire workflow, so you can test if it’s functioning correctly. Once you’re satisfied, you can enable and deploy it, so it will fire off using the settings in the StartTrigger block.



## Analysis 2: Average number of pieces per LEGO set over the years


## Analysis 2: Average number of pieces per LEGO set over the years


We can follow the same process using this code to get the average number of pieces per LEGO set over the years.

Visualization of the Average Number of Pieces per LEGO Set over the Years


We can see from this chart that the sets are becoming larger on average. More LEGOs!


🧱**Fun Fact:** As of 2021 the largest LEGO set in terms of the number of pieces is the [LEGO Art World Map set](https://www.lego.com/en-us/product/world-map-31203), which contains 11,695 pieces.


## Putting the pieces together


## Putting the pieces together


To wrap up, with Retool Workflows’ support for Python, we were able to analyze a LEGO dataset using popular Python libraries like `pandas`, `seaborn`, and `matplotlib` to create visualizations that helped us gather some pretty interesting insights.


With Retool’s native integrations for [Amazon S3](https://docs.retool.com/docs/s3-integration) and [SendGrid](https://docs.retool.com/data-sources/guides/connect/sendgrid), we were able to have the workflow upload the images to an S3 bucket and send the image in an email—all automatically.


The libraries we used in this post are only the tip of the iceberg. Retool comes pre-installed with over [20 popular Python libraries and packages](https://docs.retool.com/workflows/guides/blocks), including [openai](https://pypi.org/project/openai/), [beautifulsoup4](https://pypi.org/project/beautifulsoup4/), and [pillow](https://pypi.org/project/pillow/), making it a powerful tool for any data science project.


You can download the JSON for these workflows here: [Workflow 1: Number of sets produced over the years](https://gist.github.com/ajot/d46a7a01f2cc6c50aa31c369a9f97ae3), and [Workflow 2: Average number of pieces per LEGO set over the years](https://gist.github.com/ajot/8252b64ec7f3b4601cf656acbfe9d704)), and [import it into your Retool account](https://docs.retool.com/workflows/guides/import-and-export).


I hope you found this post helpful in demonstrating how to use Retool Workflows to automate your data analysis projects. Questions, comments, or favorite LEGO sets? [Feel free to reach out to me on Twitter](https://x.com/amit).


*P.S. My favorite LEGO set is the Seinfeld set—it has a total of 1,326 pieces!*

