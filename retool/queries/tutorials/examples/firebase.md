# Firebase query tutorial

Learn how to write queries directly against the Firebase Admin SDK in Retool.

Retool supports Firebase's Admin API and allows you to build CRUD apps on top of Firestore, RealtimeDB, and Auth data.

## Working with Firestore

You need to connect a Firebase resource before you can work with Firestore. Follow the [Connect to Firebase](/data-sources/guides/connect/firebase) guide to connect a Firebase resource if you haven't yet.

Retool built a [template](https://retool.com/templates/firestore-admin-panel) that can help you get started with CRUD operations. To use the template, click **Create new** and then **Create from template** on your Retool homepage. Select the Firestore Admin Panel template to get started.

### Query Firestore and get Collections

To query Firestore, create a new resource query and select **Firestore** from the **Service type** dropdown. Set the **Action type** to **Query Firestore**. You can also specify a collection using the dropdown, or input a custom value by clicking **Use raw id**.

Retool lets you query using a key (a document field), operators (`==`, `in`, `>=`, etc.), and a value. You can add as many statements as you need, and you can also set limits, order results by field, etc.

You can set the value of your key or value dynamically with JavaScript, which you can use to implement features like search. For example, you can use a Text Input component to pass a search term into the `value` input.

### Format Firestore query results for a Table component

You can display the query's results in a Table component to view all the documents in a collection. Either select the query in the **Data source** dropdown, or use JavaScript (`{{ query_name.data }}`).

You may need to use `lodash` or other [JavaScript libraries](/queries/guides/javascript/custom) to reformat your data for display in the Table component. For example, use`{{ _.values(query_name.data) }}`, or for more advanced use cases, use `.zipWith`:

```
_.zipWith(_.keys(query_name.data), _.values(query_name.data), (key, value) => Object.assign({}, { key: key}, value))
```

You can write this code in the **Data source** field of the table, apply it as a transformer in your query, or create a transformer. See the [transformer docs](/queries/guides/transformers) to learn more. You can also use helper functions, such as [formatDataAsArray](/queries/reference/libraries/tools), but you might need to do some custom formatting.

Retool allows you to query available Firestore collections (top level or under a specific document ID), which you can use to dynamically select which documents to display in the table. To get started, create a query that lists top level collections.

![Query that lists all collections](https://docs.retool.comhttps://docs.retool.com/assets/images/ef66720227226cb2e440d7c8f8d184fb-1800-ae2c2e5f573c481e6b771a7c62765c76.jpg)

To query a nested collection, specify the **Parent document ID**. You can also specify the document path (e.g., `home/locations/restaurants`).

Next, display the results of this query in a Select component.

Then connect the value of the Select component to your original query (`query1` in the example) by changing the **Collection** to use a raw ID and pass the value of the Select component. Make sure that your first query is set to run when inputs change.

### Update documents in Firestore

To update a Firestore document, you need the document’s ID and the object to update it with. Create a new query, select your Firebase resource, choose **Firestore** from the **Service type** dropdown, and choose **Update Document** as the **Action type**.

Passing a partial object as the value updates only your passed fields.

![Update document query](https://docs.retool.comhttps://docs.retool.com/assets/images/0c518a2c032eea87b3eb80e0dc68e9b7-1800-1b9ecae108ee87d677c37b0eb3d22b7c.jpg)

There are a few ways to build a UI for the update flow:

1.  Use a Form component with Text Input components for each document field you want to update.
2.  Use a JSON Editor component that lets you update values directly, and submit the changed values with a Button component.
3.  Make columns in the Table component editable.

You can choose whichever pattern fits your users’ needs, as long as you format the results as a JSON object and pass it in the **Value** field of your query. Both the document ID and value can be dynamic, so you can pass their values using JavaScript in `{{ }}`. For this guide, a Table component is used to make updates.

Select the table to make the columns editable. To simplify the example, a single column is made editable.

This makes the columns editable on the frontend but doesn't save the changes to your resource. To save the changes, open the query you created previously that updates a document.

For document ID, pass the ID of the edited row with `{{ table1.changesetArray['0'].id }}` (this works for updating a single row, but you'll learn how to [update multiple rows](#update-multiple-rows) in a subsequent section). Enable **Use raw id** for the collection, and pass the selected value from the dropdown.

When you edit tables, the changes are stored in the `changesetArray` property until they're saved. You can pass values from this property into queries. For this example, set the **Value** in the query to `{ "streetname": "{{ table1.changesetArray['0'].streetname }}"}`. Your query should now look something like this.

![Firebase query that updates a row](https://docs.retool.comhttps://docs.retool.com/assets/images/05d63b7e07e44d6bf2e952b320a1156c-1800-1d319f683a7d0caf3ed3e370bbb0b74a.jpg)

Make sure to save the query. If some of the values display an `undefined` error, this is expected if the table hasn't been edited yet.

When a change is saved, the update query needs to run, but the table also needs to be refreshed after the update. To do this, add a **Save action** to the table, connect it to the update query, and then add a success event handler to the update query that triggers your original query. The demo below illustrates this process.

Edit the `streetname` for one of the rows and then click **Save** to test the workflow.

#### Update multiple rows

The app currently supports updating a single row. To update multiple rows, create a JavaScript query that iterates through the table's `changesetArray` property, which contains all the changes. On each iteration, you trigger the update query for the changed row.

```
const toUpdate = table1.changesetArraytoUpdate.forEach ((record) => {  query3.trigger({    additionalScope: {      document_id: record.id,      document_object: record    }  })})
```

This code uses `additionalScope` to pass values from `table1.changesetArray` to `query3`, which updates each row.

![Creating a JavaScript query](https://docs.retool.comhttps://docs.retool.com/assets/images/1a25d49b85c32f9c07cdcf4971341dc2-1800-d9fbcda7fe4db78320fb73fb6be5407d.jpg)

To connect your JavaScript to the update query, set the **Document ID** to `{{ document_id }}` and **Value** to `{{ document_object }}`. These values are passed from `additionalScope`.

![Passing additionalScope values to the update query](https://docs.retool.comhttps://docs.retool.com/assets/images/0b83ff632662a1b71f1be08efd89e0c0-1800-acd3aa0847864f6929d8c29a9b9e5b08.jpg)

Finally, update the save action on the table to trigger the JavaScript query instead of the update query.

![Updating the table's save action](https://docs.retool.comhttps://docs.retool.com/assets/images/f986595d9f14093deac00195ff9821d2-1800-9269442d0834ad8d37445d15f27a4a5d.jpg)

You can now edit multiple street names to test this functionality.

### Use references in Firestore queries

If your Firestore query needs to use [Database References](https://firebase.google.com/docs/reference/js/database.databasereference.md), you can reference them in Retool using the `$ref` identifier in the value of your query.

![Using ref in a query](https://docs.retool.comhttps://docs.retool.com/assets/images/309553fc9e0123364189260ccc9b944b-1800-31fc7f0658471e98e7efadf85aae5055.jpg)

The syntax is similar to [MongoDB Extended JSON](https://docs.mongodb.com/manual/reference/mongodb-extended-json/) syntax, where `$ref` specifies that the string should be a ref.

### Insert a document

Create another query and select your Firebase resource. Then set:

-   **Service type** to **Firestore**.
-   **Action type** to **Insert document**.
-   Your **Collection** value.

Inserting a document in Retool takes the same format as updating a document, but you can leave the document ID blank if you want Firestore to automatically generate one.

![Insert document query](https://docs.retool.comhttps://docs.retool.com/assets/images/62b7b120e8afea9eeea2f8233925106b-1800-ef131ed5e66205ff9a9e78f2ac8adf13.jpg)

### Delete a document

Create another query and select your Firebase resource. Then set:

-   **Service type** to **Firestore**.
-   **Action type** to **Delete document**.
-   Your **Collection** value.

The only parameter you need to provide is a document ID, which you can pass dynamically based on the selected row (e.g., `{{ table1.selectedRow._id }}`).

![Delete document query](https://docs.retool.comhttps://docs.retool.com/assets/images/272e55ede9b0547abef5d81d0557a043-1800-fcf2867f2e1b58d00b2cc68ac35d9c12.jpg)

### Get document by ID

Create another query and select your Firebase resource. Then set:

-   **Service type** to **Firestore**.
-   **Action type** to **Get Document by ID**.
-   Your **Collection** value.

The only parameter you need to provide is a document ID, which you can pass dynamically based on the selected row (e.g., `{{ table1.selectedRow._id }}`).

![Get document using an ID](https://docs.retool.comhttps://docs.retool.com/assets/images/34a33708064e145230258650fe5849cd-1800-f623697d1c023e30021bea1107269d0d.jpg)

## Working with RealtimeDB

Retool lets you get, update, and delete records in your RealtimeDB.

You must provide the **Firebase database URL** to query Firebase Realtime Database.

### Query the database

To query the RealtimeDB, create a query and select your Firebase resource. Then set:

-   **Service type** to **Realtime Database**.
-   **Action type** to **Query Database**.
-   Your [DatabaseReference](https://firebase.google.com/docs/reference/js/database.databasereference.md).

![Configuring the database query](https://docs.retool.comhttps://docs.retool.com/assets/images/68d0dd693558c13a4dd9de195a382221-1800-437ac22c32b9b14c9f1dbcdb5d519527.jpg)

If you enable **Use ordering**, you can access these ordering and filtering options.

-   Order by child, key, or value.
-   Limit to the first or last item.
-   Use `equalTo`, `startAt`, and `endAt` to [filter your queries](https://firebase.google.com/docs/reference/js/database.query).

### Set and update data

The Firebase database offers [two APIs for updating data](https://medium.com/@jasonbyrne/closer-look-at-firebase-set-versus-update-eceff34d056b): `.set()` and `.update()`.

The `.set()` method _replaces_ your chosen object with the value that you provide. For example, if your initial object has five fields, and you use `.set()` to only pass three fields, the updated object only contains the three fields. To use this method in Retool, choose **Set** from the **Action type** dropdown. You need to provide a database ref and an object to set.

![Setting data with the Set method](https://docs.retool.comhttps://docs.retool.com/assets/images/e47556075b3bfeb4e72bcb9cb30efba8-1800-6e2d82981ef506281abe8746eb56c594.jpg)

The `.update()` method updates fields if they exist, but doesn't replace an entire object. The query format is the same as `.set()`, except that you set the **Action type** to **Update data** and provide your database ref and update object.

You can't run `.update()` or `.set()` queries on the root of your database. If your database ref doesn't have a `/` in it (e.g., references a child), your queries fail. If you input a database ref but the query still fails, you might need to try prepending it with a slash (e.g., `/characters` instead of `characters`).

### Delete fields

Retool doesn't support deleting fields or objects directly, but you can use the `set()` method to change a value to `null`. When you `.set()` a property to `null`, it is deleted from the database. Make sure to pass `null` as JavaScript in curly braces, e.g., `{{ null }}`.

![Setting a value to null](https://docs.retool.comhttps://docs.retool.com/assets/images/d4e1b61c2e930ed446be7d2e50227743-1800-ec8d23cb37aef288447d8d8bc4eb6ac3.jpg)

## Working with Firebase Auth

Retool lets you view, update, add, and delete users from your Firebase Authentication setup.

If want to do basic CRUD operations on your Firebase Auth data, Retool built a template that can help you get started. [See more details](https://retool.com/templates/firebase-auth-admin-panel) or click **Create new** and then **Create from template** on your Retool homepage. Look for the Firebase Auth Admin Panel template to get started.

### List users

To list your existing Firebase Auth users, create a query and select your Firebase resource. Then set:

-   **Service type** to **Firebase Auth (user management)**.
-   **Action type** to **List users**.

You can display the results of the query in a table by selecting the query as the table's **Data source**.

![Displaying users in a table](https://docs.retool.comhttps://docs.retool.com/assets/images/677daf91961d0163b224d14b4457c48a-1800-bc40a45ea3b06bb6f87d0f2d337a5c66.jpg)

You can limit the number of users the query returns using the **Number of users to retrieve** property. You can set this value manually or use a dynamic value referencing a component's value—for example, `{{ textInput1.value }}`.

### Get a user by UID, email, or phone number

To get a user by UID, email, or phone number, create a query and select your Firebase resource. Then set:

-   **Service type** to **Firebase Auth (user management)**.
-   **Action type** to UID, email, or phone number.

The example query below retrieves a user by their email address, which is passed in dynamically from a Text Input component.

![Query that retrieves a user by email address](https://docs.retool.comhttps://docs.retool.com/assets/images/d764f88c5299232559074843d72e3089-1800-4d0aeb85b3ae72a2954b210d38324db1.jpg)

### Delete a user

To delete a user, create a query and select your Firebase resource. Then set:

-   **Service type** to **Firebase Auth (user management)**.
-   **Action type** to **Delete a user**.

You also need to pass the user's UID. In the example query below, the ID of the selected user is passed into the query.

![Query that deletes the user selected in the table](https://docs.retool.comhttps://docs.retool.com/assets/images/e7d75ebac93faebc140e8ba2590e53c5-1800-e90199dcd562c2dff23d74b0d4209578.jpg)

### Update a user’s information

To update a user’s information, create a query and select your Firebase resource. Then set:

-   **Service type** to **Firebase Auth (user management)**.
-   **Action type** to **Update a user**.

You also need to pass the user's UUID and the update object.

![Query that updates a user](https://docs.retool.comhttps://docs.retool.com/assets/images/08e9675e36c54729d9b2037812ccde4e-1800-04c1b0eee491347cd4c5f3d1f96799ec.jpg)

You can design your UI for updating users in various ways: a form, a raw JSON object, an editable table, etc. If you want to use a table, see the section above on [updating documents](#update-documents-in-firestore) for an example.

A common use case for Firebase Auth in Retool is verifying email addresses. You can use the [update example](#update-a-users-information) for this.

![Query that verifies a user's email](https://docs.retool.comhttps://docs.retool.com/assets/images/6795ee61a4870d8eea6ccdff61d9246c-1800-83ff053627a263b2574037bcc5e53cf8.jpg)

### Create a new user

To create a new user, create a query and select your Firebase resource. Then set:

-   **Service type** to **Firebase Auth (user management)**.
-   **Action type** to **Create a user**.

You also need to provide a user object. Technically, the Firebase API doesn’t require you to include any fields, but Retool recommends passing at least an email address and password.

![Query that creates a user](https://docs.retool.comhttps://docs.retool.com/assets/images/6f530d410069e67eabd71cad3a7d1bc4-1800-da074698fe3325e1ff2ad1ed7c86bffc.jpg)

Remember that the user object field is dynamic, so you can pass values from other Retool components (a form, two text inputs, etc.) as you build your UI.

If you're running into any issues with Firebase/Firestore in Retool, check out some of the [answered questions on our community forums](https://community.retool.com/search?q=firebase), or [ask one of your own](https://community.retool.com/).

## Use timestamps in Firestore queries

Firestore uses a custom data type for timestamps and does not support string values. To write timestamps back to Firestore, provide the timestamp directly in a query, such as `{ lastUpdatedAt: {{ moment() }} }` or `{ lastUpdatedAt: {{ new Date() }} }`. Any values provided to a query using `additionalScope` are strings and cannot be used.