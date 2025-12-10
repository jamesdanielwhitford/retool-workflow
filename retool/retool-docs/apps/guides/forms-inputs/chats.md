# Getting started with chat components

Learn how to use chat components to interact with large-language models and Retool Agents.

Retool provides two components that allow you to interact with AI in a chat-style interface:

-   [LLM Chat](/apps/guides/forms-inputs/llm-chat) for use with AI actions.
-   [Agent Chat](/apps/guides/forms-inputs/agent-chat) for use with Agents.

The following tabs outline the differences between the chat types.

To enable comments and discussion between users of your app, choose the [Comment Thread](/apps/guides/forms-inputs/comment-thread) component instead.

### Agent Chat

Use the Agent Chat component to enable users to chat with one of your [agents](/agents/). When you add Agent Chat to your canvas, Retool generates an `Invoke Agent` query that allows you to select the agent you want to call, with no additional configuration needed. Messages to Agent Chat with questions or requests trigger a run of your selected agent.

![Agent Chat configuration.](https://docs.retool.comhttps://docs.retool.com/assets/images/agent-chat-bfe48342a10d2553c03918462664d62d.png)

### LLM Chat

Use the LLM Chat component to enable users to send messages to an LLM. When you add LLM Chat to your canvas, Retool generates a [Retool AI query](/queries/concepts/actions#chat-actions). In this query, you can configure the model you want users to chat with and the [Retool Vectors](/data-sources/quickstarts/retool-vectors) that can add more context to your queries.

![Automatically-generated Retool AI query](https://docs.retool.comhttps://docs.retool.com/assets/images/chat_query-8bc2f797c5bdd8c9becb05c6aad52aa4.png)