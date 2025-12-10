# Use Retool AI to query vectors with filters and metadata

Learn how to query Retool Vectors using filters and metadata.

You can use AI actions in Retool to reference the embeddings stored in Retool Vectors. Retool Vectors can be queried from [Retool Apps](/apps/) or [Retool Workflows](/workflows/) using [AI Actions](/workflows/guides/blocks/ai-action).

-   _Metadata_ allows you to provide additional context about your data with a key-value pair and can help you organize and manage your vectors.
-   _Filter labels_ help you select and retrieve the vectors that are relevant to a query.

Before you can use Retool AI to query a vector with filters or metadata, they must first be added to a Retool Vector. See [Manage embeddings in Retool-managed Vectors](/data-sources/guides/vectors/embeddings) for more information.

## Generate text with Retool AI

Use the **Generate text** AI action with the filter labels applied to your vectors to generate a text response based on specific embeddings.

1.  Open the **Code** panel.
2.  Click the **+** sign and select **AI Action**, or add a **Resource query** and change the **Resource** field to **Retool AI**.
3.  Select **Generate text** as the **Action**. Refer to [Generate text](/queries/guides/ai/text#generate-text) for more information.
4.  Toggle the checkbox on to **Use Retool Vectors to provide more context to your query**.
5.  Select the vector(s) you want to query in the **Select Vector** field.
6.  In the **Filters** field, select the vector document or URL that you want to use for your query.
7.  Add a prompt to the **Input** field.
8.  Click **Save**.
9.  Click **Run** to display the generated text in the **Output** message.

## Generate chat response with Retool AI

Use the **Generate chat response** AI action with the filter labels applied to your vectors to generate a chat response based on specific embeddings.

1.  Open the **Components** panel.
2.  Search for the **LLM Chat** component and drag it to the canvas.
3.  A chat query is automatically created with the **Generate chat response** AI action selected. Refer to [Retool AI chat actions](/queries/guides/ai/chat) for more information.
4.  Toggle the checkbox on to **Use Retool Vectors to provide more context to your query**.
5.  Select the vector(s) you want to query in the **Select Vector** field.
6.  In the **Filters** field, select the vector document or URL that you want to use for your query.
7.  Click **Save**.
8.  Type a message in the chat component to generate a response.