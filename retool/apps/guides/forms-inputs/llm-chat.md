# Getting started with LLM Chat

Learn how to use the LLM Chat component to provide access to an AI chatbot.

The [LLM Chat](/apps/reference/components/llm-chat) component provides an interface for users to interact with AI. You can choose how the AI model behaves and the actions it takes in response to user messages.

[Demo](https://playground.docsdemos.retool.com/p/web/chat)

## Features

Key features of LLM Chat include:

-   An automatically-generated [Retool AI query](/queries/concepts/actions#chat-actions).
-   Configurable [AI models](/data-sources/concepts/models).
-   [Retool Vectors](/data-sources/quickstarts/retool-vectors) to add more context to your queries.
-   Event handlers.
-   Customizeable styles.

The following video also provides an exploration of the LLM Chat features.

## Specify content options

The **Content** section of the Inspector contains settings that control the content of LLM Chat, such as:

-   **AI name** and **Sender name**, which define the name of the user and the AI in the chat.
-   **Actions**, which enable the user to copy AI responses.
-   **Add-ons**, which customize the layout of the content in the AI chat, including **Avatar** and **Header**.

### Configure Retool AI

When you add the LLM Chat component to the canvas, Retool automatically generates a query that accesses [Retool AI](/queries/concepts/actions#chat-actions). You can customize this query as necessary.

![Automatically-generated Retool AI query](https://docs.retool.comhttps://docs.retool.com/assets/images/chat_query-8bc2f797c5bdd8c9becb05c6aad52aa4.png)

The query uses your default [Retool AI model](/data-sources/concepts/models). If you haven't set one up, this is a Retool-managed OpenAI configuration. Click **Configure more models** to [set up a different AI model](/data-sources/guides/integrations/ai/) to use in your LLM Chat.

### Add context to answers

In the Retool AI query, you can update the **Input**, **Message history**, and **System Prompt** to reference components and queries in the app. Otherwise, the AI does not have access to the contents of the app. For example, set **System Prompt** to `You are a helpful assistant. Use {{ customersTable.data }} to answer questions about customers, and {{ billingTable.data }} to answer questions about billing.`

Optionally toggle the **Use Retool Vectors to provide more context to your query** setting. [Retool Vectors](/data-sources/quickstarts/retool-vectors) enables you to use a [vector database](https://en.wikipedia.org/wiki/Vector_database) to store unstructured text from documents and web pages for use with Retool AI. If you enable this setting, the LLM Chat component incorporates information from your the selected vector in responses to users.

### Configure data streaming

[Data streaming](/data-sources/concepts/streaming) is enabled by default on queries that use the **Generate chat response** action type. Streaming enables LLM Chat to incrementally update the user interface as soon as a row or chunk of data arrives, and the `data` property continuously updates.

To turn off data streaming for LLM Chat, open the **Advanced** settings of your Retool AI query and uncheck the **Stream response data and update app model incrementally** setting.

## Configure user interaction

The **Interaction** section of the Inspector contains settings that control user interaction, such as:

-   **Query to trigger**, which identifies which query to trigger when a user sends a message. You can update this setting to trigger any other [Retool AI query](/queries/guides/ai/chat).
-   **Disable send**, which disables the input field and send button.
-   **[Event handlers](/apps/guides/interaction-navigation/event-handlers)**, which listen for and handle interactions with your components.

As with other components, you can access LLM Chat component properties using [JavaScript](/queries/concepts/javascript). For example, LLM Chat components have a `messageHistory` property that contains all messages in the chat log. You can reference specific messages using `{{ chat1.messageHistory[0].content }}`.

## Customize appearance

You can customize the presentation of your component in the **Spacing** and **Appearance** sections of the Inspector.

All components have a **Hidden** setting, which you can dynamically control with a truthy value that evaluates to `true` or `false`. You can also control the `hidden` property for a component using the `.setHidden()` method from event handlers and JavaScript queries.

You can also create custom style rules using the **Styles** setting. Each component has different styles that you can configure, but common ones include colors, fonts, and text styles. Use [app-level or organization-level themes](/apps/guides/presentation-styling/themes) to set these styles across all components.