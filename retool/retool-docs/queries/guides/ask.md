# Write queries and code with Ask AI

Learn how to generate, edit, and fix queries with Ask AI.

Ask AI enables you to leverage AI when writing JavaScript, SQL, or GraphQL queries. You can instruct Ask AI to:

-   **Generate** a new query using natural language instructions.
-   **Edit** an existing query using natural language instructions.
-   **Explain** an existing query and add comments.
-   **Fix** errors in an existing query.

## Set a default model

By default, Retool uses [gpt-4o-mini](https://platform.openai.com/docs/models/gpt-4o-mini) to power Ask AI. To use a different model, navigate to **Resources** > **Retool AI**. Select a different model from the **Default model** drop-down, or set up a different model with an API key.

![Setting a new default model](https://docs.retool.comhttps://docs.retool.com/assets/images/settings-39f36f8d13cc1a4ba10acc6004ccf0f9.png)

## Generate a query

When your query is empty, the AI operates in generate mode and can write you a query using plain English.

Click **Ask AI** to open a text field and make your request.

## Edit a query

If you have a query already, Retool's AI operates in edit mode and can modify the existing query. Click the **Ask AI** icon to open a text field and make your request.

![Using AI to edit a query](https://docs.retool.comhttps://docs.retool.com/assets/images/58cbe845-fe6b-4dca-9685-35971f514a01-7de34776e5dfaeefe2ba5e3e22c83ad8.png)

## Explain a query

For existing queries, you can also set Retool's AI to operate in explain mode, which describes the functionality of the existing query by adding a comment.

Click the **Ask AI** icon and select **Edit** > **Explain** to add a comment to the query.

![Using AI to explain a query](https://docs.retool.comhttps://docs.retool.com/assets/images/2f268912-eedf-4048-943a-c9e4aab6dbcb-7dcab5218df166c88113c7a4885d5e56.png)

## Fix a query

If a query fails to run, click **Run error detected. Debug?** to have Ask AI debug the query and suggest a fix. Ask AI uses context about the query, schema, and the error message. It can then explain the problem and provide a possible fix.