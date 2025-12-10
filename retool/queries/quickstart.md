# Queries and code quickstart

Learn about the fundamental concepts of queries and code.

This guide serves as an introduction to queries and code in Retool. It covers many of the concepts and terminology you can expect to use when querying and transforming data, scripting behavior, and executing code. After reading this page, you should have a good understanding of the fundamentals for writing queries and code.

## Introduction

[Web apps](/apps/), [mobile apps](/mobile/), and [workflows](/workflows/) all rely on functional code with which to operate. The code you write, language you use, and where you write it depend on the context and functionality being used.

### Queries

Queries are executable blocks of code that query data, control app behavior, and other functions. Queries must be triggered to run. This can be done with app event handlers or triggered as part of code elsewhere. Some queries can run automatically, such as when a referenced input changes (e.g., a text field) or as part of a workflow.

![](https://docs.retool.comhttps://docs.retool.com/assets/images/retool-000155@2x-4c088e3398a3e370ca207c56e21d0d87.png)

### Embedded expressions

Retool performs [string interpolation](https://en.wikipedia.org/wiki/String_interpolation) and evaluates `{{ }}` embedded expressions as JavaScript. As a result, you can write JavaScript code that evaluates and returns a value synchronously—almost anywhere.

![](https://docs.retool.comhttps://docs.retool.com/assets/images/retool-000151@2x-e79845138a6048b2566a9e8dd03c6c73.png)

### Transformers

[Transformers](/queries/quickstart?apps-workflows=apps#transformers) are reusable blocks of JavaScript code that synchronously transform data. You write JavaScript code that manipulates or reshapes data, such as query results, to meet your needs.

![](https://docs.retool.comhttps://docs.retool.com/assets/images/retool-000153@2x-e05908c9449ee763e1cee05d37fb98f2.png)

### Temporary state

[Variables and localStorage](/queries/quickstart#temporary-state) are data stores for apps that need to temporarily store state.

![Store a value temporarily in a variable.](https://docs.retool.comhttps://docs.retool.com/assets/images/retool-000159@2x-c5d90eb27141566cf14bb291fc0420eb.png)

### Preloaded code

You can specify custom JavaScript code and libraries for use across Retool. You can also make use of built-in and third-party libraries that Retool preloads.

![Using custom Python in a workflow.](https://docs.retool.comhttps://docs.retool.com/assets/images/retool-000154@2x-fbac9498dd489b010de63861c7f056f7.png)

## Queries

Queries are asynchronous blocks of code that execute on-demand. These are globally scoped and can be triggered from any part of an app or workflow. [Query objects](/queries/reference/objects/query) have state, expose properties, and can be controlled with methods.

The `data` property contains the results of the last run. You either select a query or reference it's `data` property to use its results.

[Demo](https://docsdemos.retool.com/embedded/public/8acc8997-9987-4784-9a9d-6776878965d5)

Queries can also reference other values, such as components, and write them back to the data source. Queries can also perform asynchronous actions, run simultaneously, and trigger [event handlers](/apps/guides/interaction-navigation/event-handlers) upon success or failure.

### Resource queries

A resource query is a piece of code you write to interact with a resource (i.e., an API or database) and perform [CRUD](https://en.wikipedia.org/wiki/Create%2C_read%2C_update_and_delete) operations.

### Resource queries in apps

Resource queries are not part of an app's user interface. Users interact with queries via components. For example, a user completes and submits a form in a customer refund app. When the form is submitted, it triggers a `refundCustomer` query which performs a refund API action with Stripe.

If a resource query only reads data, such as retrieving a list of customers, it can automatically run. If a resource query writes data, it must be manually run using an event handler.

![The query retrieves a list of customers from a database using an SQL statement.](https://docs.retool.comhttps://docs.retool.com/assets/images/retool-000124@2x-3c99c948d02f4d5062f86e0f1766227d.png)

### Resource queries in workflows

Workflows use [Resource query](/workflows/guides/blocks/resource-query) blocks to interact with data sources. These are fundamentally the same as app queries. You either select a Resource query block or reference it's `data` property in another block. When you specify the resource to query, Retool presents relevant options based on the resource type.

Resource query blocks run automatically when part of the workflow's control flow or as part of a function.

![The Loop block references the getCustomers query. Its then iterates on the query results to send an email.](https://docs.retool.comhttps://docs.retool.com/assets/images/retool-000131@2x-63e7f06784c618f9d1bf6d51a544a089.png)

#### API resource queries

Queries for API-based resources include relevant options for making API requests. Resources for popular service integrations, (Amazon S3, Google Sheets Twilio, etc.) include a tailored set of options. This abstracts away some of the complexities of working with APIs.

![](https://docs.retool.comhttps://docs.retool.com/assets/images/retool-000121@2x-7ff4bd5a9b3139185d2736841bcc93ef.png)

![](https://docs.retool.comhttps://docs.retool.com/assets/images/retool-000123@2x-bd578c753676d29ce470501991b6c210.png)

Other resources, such as GraphQL-based integrations or custom APIs, include more generic options and require further knowledge of working with the API.

![](https://docs.retool.comhttps://docs.retool.com/assets/images/retool-000122@2x-04cdbd2e196068c50b33eaf2faaa417e.png)

![](https://docs.retool.comhttps://docs.retool.com/assets/images/retool-000126@2x-754ae6c456fdcd6c58e0ebf5db288c1d.png)

#### SQL resource queries

You interact with databases and other structured data stores using SQL. Retool provides two modes with which to interact using SQL: **SQL** and **GUI**.

-   SQL mode is for primarily for reading data from databases. You write (raw) SQL statements that retrieve matching records.
-   GUI mode is for writing and modifying data in databases. Rather than need to write an SQL statement, GUI mode queries contain options to specify what changes to make and the values to use. This method helps prevent against destructive actions that malformed SQL statements could cause, such as dropping a table or overwriting existing data with incorrect values.

![](https://docs.retool.comhttps://docs.retool.com/assets/images/retool-000124@2x-3c99c948d02f4d5062f86e0f1766227d.png)

![](https://docs.retool.comhttps://docs.retool.com/assets/images/retool-000125@2x-058de71fcf6955fd0cec12db223d5482.png)

#### Query variable spoofing prevention

To prevent a user from manipulating network requests to pass in arbitrary values to prepared statements, Retool enables _query spoofing_ by default. This rejects network requests that refer to `current_user` properties (e.g., `current_user.email`) which don’t match the expected values for the user making the query. If you include additional logic in your expression (e.g., `current_user.groups.map(group => group.name)`), query spoofing prevention is not available.

### Code queries

You can write JavaScript code to control app behavior, transform data, set property values, and more. Workflows also supports Python code.

### Code queries in apps

**JavaScript queries** are multiline blocks of JavaScript code. You can write complex JavaScript statements to perform advanced data transformations and control app behavior, such as components and other queries.

![The Loop block references the getCustomers query. Its then iterates on the query results to send an email.](https://docs.retool.comhttps://docs.retool.com/assets/images/retool-000128@2x-6fcca75b7e20e812219f84f7d4fc6331.png)

JavaScript example

The following JavaScript query loops through each row of the specified table (`table1.data`) and triggers the `updateCustomer` query.

Loop through table rows

```
var rows = table1.data;var errors = "";var total = rows.length;function runQuery(i) {  // Update the Status text  Status.setValue("Progress: " + (i.toString() + "/" + total.toString()));  if (i >= rows.length) {    console.log("Finished running all queries");    return;  }  console.log("Running query for row", i);  updateCustomer.trigger({    additionalScope: { i: i }, // This is where we override the `i` variable    // You can use the argument to get the data with the onSuccess function    onSuccess: function (data) {      runQuery(i + 1);    },    onFailure: function (error) {      // Update the Errors text      errors += "Found error at line " + i.toString() + ":  " + error + "\n\n";      Errors.setValue(errors);      runQuery(i + 1);    },  });}runQuery(0);
```

### Code queries in workflows

Workflows can execute both JavaScript and Python code. You can write complex statements to perform advanced data transformations or control workflow behavior, such as triggering functions.

You can use popular [JavaScript](/workflows/guides/blocks/javascript#use-libraries-in-a-workflow) or [Python](/workflows/guides/blocks/python#available-libraries) libraries to further extend the functionality of workflows.

![The Code block executes custom Python code that extends the functionality of a workflow.](https://docs.retool.comhttps://docs.retool.com/assets/images/retool-000132@2x-72ec1980111b095ef270c14afecfd4f1.png)

Python example

This workflow uses a Resource query block to retrieve a list of transactions. It then uses Python to generate a bar chart that counts the total number of subscription plans. The Python code returns a base64-encoded image which can then be stored in Retool Storage or another file store resource.

Generate a chart

```
def display_bar_chart():    import matplotlib.pyplot as plt    import base64    import io    plans = [customer['plan'] for customer in getCustomers.data]    plan_counts = {plan: plans.count(plan) for plan in set(plans)}    plt.bar(plan_counts.keys(), plan_counts.values())    plt.xlabel('Plan Type')    plt.ylabel('Total Counts')    img = io.BytesIO()    plt.savefig(img, format='png')    img.seek(0)    encoded_image = base64.b64encode(img.read()).decode('utf-8')    plt.close()    return encoded_imagereturn display_bar_chart()import matplotlib.pyplot as pltimport base64import iodef display_plan_counts_chart():    data = getCustomers.data    plan_counts = {}    for customer in data:        plan = customer['plan']        if plan in plan_counts:            plan_counts[plan] += 1        else:            plan_counts[plan] = 1    plt.bar(plan_counts.keys(), plan_counts.values())    plt.xlabel('Plan Type')    plt.ylabel('Count')    plt.title('Total Counts for Each Type of Plan')    plt.gcf().set_size_inches(15, 8)    buffer = io.BytesIO()    plt.savefig(buffer, format='png')    buffer.seek(0)    chart_image = base64.b64encode(buffer.read()).decode('utf-8')    return chart_imagereturn display_plan_counts_chart()
```

![The Code block executes custom Python code that extends the functionality of a workflow.](https://docs.retool.comhttps://docs.retool.com/assets/images/retool-000132@2x-72ec1980111b095ef270c14afecfd4f1.png)

![The chart generated by the Python code.](https://docs.retool.comhttps://docs.retool.comdata:image/png;base64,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)

### AI actions

AI actions are queries that interact with AI models. Instead of code, you write a prompt—the instructions for the AI model to follow—and include any relevant data.

![The AI action block references the getCustomers query and contains instructions to generate a Markdown table.](https://docs.retool.comhttps://docs.retool.com/assets/images/retool-000133@2x-9d84d6b713058ec3ad016d2003dd000f.png)

### Analytics tracking

Retool can integrate with third-party analytics tools, such as Google Analytics and Segment. When configured, you can add **Analytics tracking** queries that send configured events when triggered.

Analytics tracking queries trigger on property change and can include conditional statements. When triggered, the query sends the configured payload to your connected analytics service.

![The Code block executes custom Python code that extends the functionality of a workflow.](https://docs.retool.comhttps://docs.retool.com/assets/images/retool-000140@2x-893acbc23199f2b71609aac36b9f5468.png)

### Testing queries

When editing a query, click **Test** to test out your changes with your latest edits. Retool executes your query and displays the result in the **Output** section, but no downstream entities within Retool are updated. For example, components are not updated, and event handlers are not executed.

In most queries, clicking **Test** fully executes the code in your query. Any changes, additions, or deletions that a query makes will in reality be completed when testing.

To be safe, Retool recommends testing your query on non-production data.

For SQL queries, clicking **Test** while using using **GUI** mode does _not_ execute the query, and outputs a mock of the SQL query. This feature helps you avoid making destructive changes.

If you want to update your app state based on the query run, click , then **Run in app**. Retool executes the query against your resource, and propagates the resulting data into your app—components update, and other queries that depend on its value will run.

Once you confirm that the query works as intended, click **Save** to finalize your changes.

## Embedded expressions

Retool performs [string interpolation](https://en.wikipedia.org/wiki/String_interpolation) and evaluates `{{ }}` embedded expressions as JavaScript. As a result, you can write JavaScript code—that evaluates and returns a value synchronously—almost anywhere. This enables you to dynamically set property values using transformations or conditional logic to build complex apps and workflows.

Explore some common JavaScript expressions using the examples below.

### Truthy statement

The Alert component's **Hidden** (`hidden`) property in the IDE uses a truthy statement that evaluates as `true` if the user is a member of the Sales team. Using `!` at the start of the expression inverts the returned value from `true` to `false`. As a result, the alert only appears when a Sales team member is selected.

```
{{ !table1.selectedRow.teams.includes("Sales") }}
```

[Demo](https://docsdemos.retool.com/embedded/public/b8d82158-87b9-4753-a706-8d074c354efb?view=truthy)

![The alert is hidden when the statement evaluates as true.](https://docs.retool.comhttps://docs.retool.com/assets/images/truthy-statement-3fe6ba45aa9bde4df5140dc62aade04f.png)

### Ternary operator

The Alert component's **Type** (`type`) and **Title** (`title`) properties in the IDE use conditional logic to determine what value to use. If the date range doesn't include today's date, the alert changes.

```
// Type{{ +  moment().isBetween(dateRange1.value.start, dateRange1.value.end) ? 'success' : 'error'  + }}// TitleToday is {{ +  moment.isBetween(dateRange1.value.start, dateRange1.value.end) ? null : 'not'  + }} within the date range.
```

[Demo](https://docsdemos.retool.com/embedded/public/b8d82158-87b9-4753-a706-8d074c354efb?view=ternary)

![The **Type** and **Title** values change depending on whether the date range includes the current date.](https://docs.retool.comhttps://docs.retool.com/assets/images/ternary-operator-30d8353a1419faf120786d7b9692478c.png)

### Data transformation

The Table component's **Data source** (`data`) property in the IDE uses `slice()` to retrieve an index range from the `listUsers` query. The start and end values are determined by the Range Slider component. Adjusting the range automatically runs the query and updates the table.

```
{{ +  listUsers.data.slice(rangeSlider1.value.start,rangeSlider1.value.end)  + }}
```

[Demo](https://docsdemos.retool.com/embedded/public/b8d82158-87b9-4753-a706-8d074c354efb?view=transform)

![The expression used in Data source uses slice() to only include a specified range of items from an array.](https://docs.retool.comhttps://docs.retool.com/assets/images/transform-data-304582b65bcfb8bf53c4980fad31a6ae.png)

## Data transformations

While you can use JavaScript within `{{ }}` embedded expressions and JavaScript queries, you may need to manipulate data and implement complex logic to produce values, such as filtering or joining data sets.

### Transformers

A [JavaScript transformer](/queries/guides/transformers) is a reusable block of JavaScript. You reference property values using embedded expressions and the results of the transformation are output on the transformer's `value` property using a `return` statement.

While similar to JavaScript queries, transformers cannot control app behavior. This is because transformers are dynamically evaluated in the same way as embedded expressions. The returned value updates whenever referenced values in the transformer change.

![The Code block executes custom Python code that extends the functionality of a workflow.](https://docs.retool.comhttps://docs.retool.com/assets/images/retool-000141@2x-c914f688040d6e49ce38b40b59d32889.png)

### Query transformations

If a query returns data in a format unsuitable for components or other elements in your app, you can directly transform a query's output. The return value of this transformation is then used wherever you access `query.data`.

You can also use `{{ }}` embedded expressions in query transformations. This can help improve app performance as certain actions, such as filtering, can be performed using JavaScript rather than repeatedly running a query. For example, the following snippet filters query data based on whether the first name of a customer matches the value of a Text Input component.

Query transformation

```
const filteredData = formatDataAsArray(data).filter(  obj => obj.first.includes({{ search.value }}));return filteredData;
```

![The Code block executes custom Python code that extends the functionality of a workflow.](https://docs.retool.comhttps://docs.retool.com/assets/images/retool-000143@2x-56ae28ba412d042c86dde1e5b74a3c9a.png)

## Preloaded code and libraries

You can specify custom code and libraries to use within apps and workflows. This extends the functionality within Retool and enables more flexibility.

### Custom code and libraries in apps

You can preload custom JavaScript statements and libraries on a per-app basis or for the whole organization to extend app functionality with custom logic.

![The Code block executes custom Python code that extends the functionality of a workflow.](https://docs.retool.comhttps://docs.retool.com/assets/images/retool-000138@2x-03802abfbdbc0599d45efe72d5e02a59.png)

![The Code block executes custom Python code that extends the functionality of a workflow.](https://docs.retool.comhttps://docs.retool.com/assets/images/retool-000139@2x-54af9979e1d7d882b0993e71e2f70d83.png)

### Custom code and libraries in workflows

Retool includes support for a selection of popular JavaScript libraries which you can use in a workflow. You can browse and add libraries, configure their imports, and use them in your workflow.

![](https://docs.retool.comhttps://docs.retool.com/assets/images/retool-000059@2x-ecaef3393e4d580594b693111347f804.png)

### Built-in libraries

Retool also provides a series of built-in libraries, which are third-party libraries that you can import.

To use a built-in JavaScript library:

1.  Open the **Libraries** tab.
2.  Click **+**, and click **Add JavaScript Library**.
3.  The pop-up window shows the most commonly used libraries, or you can search for the library that you want to include.
4.  Toggle the checkbox to make it available, and click **Add selected libraries** when you are done.

### Preloaded third-party libraries

Retool automatically imports the following utility libraries for use across Retool. These libraries are available for use in JavaScript queries and within `{{ + + }}` .

| Name | Alias | Description |
| --- | --- | --- |
| [Lodash](https://lodash.com/docs/) | `_` | A modern JavaScript utility library delivering modularity, performance & extras. |
| [Moment.js](https://momentjs.com/docs/) | `moment` | Parse, validate, manipulate, and display dates and times. |
| [UUID](https://github.com/kelektiv/node-uuid) | `uuid` | Generate and validate RFC-compliant UUIDs. |
| [Numbro](https://numbrojs.com/) | `numbro` | Convert, format, and manipulate numbers. |
| [PapaParse](https://www.papaparse.com/docs) | `Papa` | Parse CSV data, and convert between CSV and JSON. |
| [i18next](https://www.i18next.com/) [1](#user-content-fn-apps) | `i18n` | Manage the translation of a web application. |

## Footnotes

1.  Available in web apps only. Not available in workflows or mobile. [↩](#user-content-fnref-apps)
    

## Temporary state

Retool apps can temporarily store data using variables, localStorage, or URL query strings.

### Variables

Variables can temporarily store data for a user while the app is running. They are accessible anywhere on your app using the `value` property.

Each variable has an initial value you configure and methods with which to update it. The variable reverts back to the initial value the next time the user opens the app.

![This variable contains an array of objects as its initial value.](https://docs.retool.comhttps://docs.retool.com/assets/images/retool-000134@2x-a1471b249b49a2e18c08a6d21a472c0c.png)

### localStorage

[localStorage](https://developer.mozilla.org/en-US/docs/Web/API/Window/localStorage) is a flexible solution for temporarily storing data locally to the browser. All apps in your Retool organization have the same [origin](https://developer.mozilla.org/en-US/docs/Glossary/Origin) and share access to the browser's localStorage.

Since users can erase their localStorage at any time though or switch to a different browser, localStorage should not be relied upon as a persistent data store.

![You can store data to the browser's localStorage.](https://docs.retool.comhttps://docs.retool.com/assets/images/retool-000136@2x-6dc21603a79564ffd0cbe275dfca6edb.png)

### URL query and hash strings

URL query strings are best suited for smaller pieces of information that you need to share between apps. You can append [query strings](https://en.wikipedia.org/wiki/Query_string) to an app's URL and retrieve them using the `url` object.

![URL query and hash strings can be used to store values or sync state, such as the ID of a selected customer.](https://docs.retool.comhttps://docs.retool.com/assets/images/retool-000137@2x-1192cbc1878e6e49258a9136787aff8d.png)