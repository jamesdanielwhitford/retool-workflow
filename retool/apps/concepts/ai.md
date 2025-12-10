# AI in app building

Learn how to utilize AI when building and editing apps.

You can use AI in various ways throughout the app building and editing experience.

To use the following AI features in Retool, **Retool AI** must be enabled in **Settings** > **AI**. On this page, admins can also toggle each individual feature on or off.

## Assist

| Assist Availability |
| --- |
| Cloud | Public beta | 
-   Available on all plans

 |
| Self-hosted Edge 3.283 or later | Public beta | 

-   Available on all plans

 |
| Self-hosted Stable 3.284 or later | Public beta | 

-   Available on all plans

 |

_Assist_ is an app generation assistant within the [app IDE](/apps/concepts/ide) that helps you interact with and build apps. Assist can perform the following tasks:

-   Generate apps from scratch.
-   Edit existing apps.
-   Tell you about the purpose and functionality of an app you're editing.
-   Answer questions about Retool.

[Learn more about Assist](/apps/guides/assist/).

## Ask AI

_Ask AI_ is an assistant that is scoped specifically to queries.

Trigger Ask AI by clicking the icon in the query editor or use / when editing a query.

You can instruct Ask AI to perform a number of actions with JavaScript, SQL, and GraphQL queries:

-   [Generate](/queries/guides/ask#generate-a-query): Write a new query using natural language instructions.
-   [Edit](/queries/guides/ask#edit-a-query): Edit an existing query using natural language instructions.
-   [Explain](/queries/guides/ask#explain-a-query): Add comments to explain what each part of a query does.
-   [Fix](/queries/guides/ask#fix-a-query): Identify and fix errors in an existing query.

Because Ask AI has access to your data schema, Ask AI can accurately reference your data and UI components.

[Read more about Ask AI](/queries/concepts/ask).

## AI-Generated README

Instead of manually writing a README, you can use AI to generate one. The LLM evaluates the purpose and functionality of the current app and writes a detailed and fully-formatted README that is added as a page in your app.

[Read more about AI README generation](/apps/guides/app-management/app-documentation).

## Queries and components

You can also use AI as part of your app functionality, enabling end users of your app to interact with AI.

### AI Actions

The **Retool AI** resource enables you to write queries that instruct [AI models](/data-sources/concepts/models) to perform different actions:

-   _Text actions_ to generate, analyze, and classify text.
-   _Chat actions_ to generate responses based on message history.
-   _Document actions_ to extract text from PDF documents for use with AI Actions.
-   _Image actions_ to generate images based on the provided input.

[Read more about AI actions](/queries/concepts/actions).

### Components

Retool provides two components that allow you to interact with AI in a chat-style interface:

-   [LLM Chat](/apps/guides/forms-inputs/llm-chat) for use with AI actions.
-   [Agent Chat](/apps/guides/forms-inputs/agent-chat) for use with Agents.

[Read more about the chat components](/apps/guides/forms-inputs/chats/).