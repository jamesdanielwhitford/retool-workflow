# Write and run JavaScript

Learn how to run JavaScript in your Retool apps.

You can write JavaScript to interact with components and queries, which is useful for adding custom logic to your apps. This guide covers common use cases of JavaScript in Retool. For more comprehensive references, visit the [JavaScript API reference](/queries/reference) and the [Component reference](https://retool.com/components).

To get started, open the code list and create a query. Select **Query** in the **JavaScript** section.

In the editor, you can write code to set component properties, trigger queries, and access useful JavaScript libraries.

To ensure safety and security for all users, certain interactions with the browser and context outside of Retool apps can't be run. For example, you can't access browser events or use libraries like jQuery.

## Run an API request for each row in a table

This examples makes an API request for each row in a table, and then shows any errors returned in the process.

### 1\. Add a table

Add a Table component to your app. Select **Use an array** in the **Data source** dropdown menu, then paste this JSON into the **Data source** attribute.

```
[  {    "id": 1,    "name": "Hanson Deck",    "email": "hanson@deck.com",    "sales": 37  },  {    "id": 2,    "name": "Sue Shei",    "email": "sueshei@example.com",    "sales": 550  },  {    "id": 3,    "name": "Jason Response",    "email": "jason@response.com",    "sales": 55  },  {    "id": 4,    "name": "Cher Actor",    "email": "cher@example.com",    "sales": 424  },  {    "id": 5,    "name": "Erica Widget",    "email": "erica@widget.org",    "sales": 243  }]
```

### 2\. Create a query

Create a query using the **RestQuery (restapi)** resource. Set the **Action type** to **Post** and use this URL: `https://approvals.tryretool.com/api/users/approve?email={{table1.data[i].email}}`. The URL parameters are populated automatically.

By default, the `i` property is `0` but JavaScript in a subsequent step will increment this value so the query runs on each row.

![Adding a REST query](https://docs.retool.comhttps://docs.retool.com/assets/images/4e1f4016e818fd09fb0aee6aae7584dd-1800-c46107fe43148f309c2b37608a7a442c.jpg)

### 3\. Add a Button and Text components

Add a Button and two Text components to your app. **Status** shows the query's progress and **Errors** displays any errors while the query runs.

![](https://docs.retool.comhttps://docs.retool.comdata:image/png;base64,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)

### 4\. Write the JavaScript query

Create a JavaScript query named `query2` and add the following JavaScript.

```
var rows = table1.data;var errors = "";var total = rows.length;function runQuery(i) {  // Update the Status text  Status.setValue("Progress: " + (i.toString() + "/" + total.toString()));  if (i >= rows.length) {    console.log("Finished running all queries");    return;  }  console.log("Running query for row", i);  query1.trigger({    additionalScope: { i: i }, // This is where we override the `i` variable    // You can use the argument to get the data with the onSuccess function    onSuccess: function (data) {      runQuery(i + 1);    },    onFailure: function (error) {      // Update the Errors text      errors += "Found error at line " + i.toString() + ":  " + error + "\n\n";      Errors.setValue(errors);      runQuery(i + 1);    },  });}runQuery(0);
```

### 5\. Add an event handler to your button

After saving `query2`, add an [event handler](/apps/guides/interaction-navigation/event-handlers) to your button that triggers the JavaScript query.

![](https://docs.retool.comhttps://docs.retool.com/assets/images/a150375-Screen_Shot_2022-04-28_at_12.13.26_PM-7b1c494e184c19f35182e6a1eeab5599.png)

Now click the **Submit** button to test the app. As the query runs on each row, the status updates and errors are displayed. Since the API endpoint at `https://approvals.tryretool.com/api/users/approve` doesn't exist, all the requests fail.

![](https://docs.retool.comhttps://docs.retool.com/assets/images/3f001d7-Screen_Shot_2022-04-29_at_7.58.48_AM-6691dfea70b08f0410a10753982efbe7.png)

## Clear state after running a query

You can use the following snippet to clear state after a query runs.

```
userInput.setValue("");emailInput.setValue("");pricingTierDropdown.setValue(null);
```

## Trigger a query

This snippet programmatically triggers a query.

```
query1.trigger();
```

You can also pass additional arguments to customize the behavior of a query.

```
query1.trigger({  additionalScope: {    name: "hi",  },  // You can use the argument to get the data with the onSuccess function  onSuccess: function (data) {    console.log("Successully ran!");  },});
```

The `additionalScope` option allows you to pass more variables to the query that aren't defined on the global scope. In this example, `name` is now passed to `query1`, and `query1` can access `{{name}}`. The `onSuccess` or `onFailure` callback is called after the function completes.

Queries that reference values within `additionalScope` initially show an error because there's no global property of the specified name. This error resolves when you populate the **Additional Scope** field or save and run the query.

Here's an example of `additionalScope` used in an app.

## Retrieve triggering components

The variable `triggeredById` returns the name of the component that triggered a query. You can reference this inside of `{{ }}` in any query to return the name of the component that triggered it. If the query is triggered by another query, `triggeredById` returns `undefined`.

```
text1.setValue("I was triggered by component: " + triggeredById);
```

## Retrieve triggering component indexes

If a query is triggered by a table action or a button in a list view, the variable `i` is defined in the query and returns the component's index in that table or list view.

```
text1.setValue("I was triggered by component at index: " + i);
```

## Trigger a query for each item in an array

This script triggers a query for each item in an array.

```
var rows = [{ a: 1 }, { a: 2 }, { a: 3 }, { a: 4 }];function runQuery(i) {  if (i >= rows.length) {    console.log("Finished running all queries");    return;  }  var data = rows[i];  console.log("Running query for row", data);  query1.trigger({    additionalScope: {      data: data,    },    // You can use the argument to get the data with the onSuccess function    onSuccess: function (data) {      runQuery(i + 1);    },  });}runQuery(0);
```

## Return data

Besides manipulating components and queries, JavaScript queries can also return data. For example, this script generates a random number.

```
return Math.random();
```

When this query is triggered, you can access the number generated using the `.data` property: `{{ generateRandomNumber.data }}`.

## Promises and async queries

JavaScript queries can be asynchronous. If you return a [Promise](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise), Retool waits for the promise to resolve before considering the query complete.

### Simple promise

Passing in a query to be triggered as the first argument in a `Promise.resolve()` triggers the other query, waits for it to finish, and then returns the `.data` result from the triggered query.

```
return Promise.resolve(query1.trigger());
```

### Access data from an asynchronous function

Use [await](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/await) to wait for a `Promise` and access the data it returns. The following example [triggers a query](/queries/reference/objects/query#properties#trigger) named `getCountry` within a `for` loop. Using `await`, the loop waits for data to be returned before repeating.

```
const countries = ["spain", "france", "germany"];let allResults = [];for (let country of countries) {  let countryResult = await getCountry.trigger({    additionalScope: { countryName: country },  });  allResults.push(countryResult);}return allResults;
```

### Promising an array of query returns

You can also pass in an array of items that are dependent on query triggers, and use `Promise.all()` to return all of their results in an array of the same length. In this case, you would trigger `query1` for each row in `table1`, and pass in the `id` value from each row. Using `{{id}}` inside `query1` evaluates as the provided row id when it's run.

```
const promises = table1.data.map((row) => {  return query1.trigger({    additionalScope: {      id: row.id,    },  });});return Promise.all(promises);
```

### Resolve and reject

If you want to return a value from the query, you can pass it in as a parameter to the Promise's `resolve` function. You can also use the `reject` function from the Promise to fail the query.

In the following example, the query takes two seconds to run, and returns the value `12345` through the resolve function.

```
return new Promise((resolve, reject) => {  setTimeout(() => {    resolve(12345);  }, 2000);});
```

If you're running into any issues with writing JavaScript or scripting in Retool, check out some of the [answered questions on our community forums](https://community.retool.com/search?q=javascript), or [ask one of your own](https://community.retool.com/).