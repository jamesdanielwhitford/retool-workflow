# Connect to OpenAI

Configure OpenAI models for Retool AI.

You can get started with Retool AI without needing any API credentials using a [Retool-managed model](/data-sources/concepts/models#retool-managed-and-self-managed-models). This enables you to evaluate and test AI queries before using them in production. When you're ready to use Retool AI in production, configure OpenAI with your own API credentials.

## Supported models

Retool-managed and self-managed OpenAI models are available for use in AI actions and agents.

| Model | AI actions | Agents | Assist |
| --- | --- | --- | --- |
| [GPT-5](https://platform.openai.com/docs/models/gpt-5.1) |  |  |  |
| [GPT-5](https://platform.openai.com/docs/models/gpt-5) [1](#user-content-fn-temp) |  |  |  |
| [GPT-5-mini](https://platform.openai.com/docs/models/gpt-5-mini) |  |  |  |
| [GPT-5-nano](https://platform.openai.com/docs/models/gpt-5-nano) |  |  |  |
| [GPT-4.1-nano](https://platform.openai.com/docs/models/gpt-4.1-nano) |  |  |  |
| [GPT-4.1-mini](https://platform.openai.com/docs/models/gpt-4.1-mini) |  |  |  |
| [GPT-4.1](https://platform.openai.com/docs/models/gpt-4.1) |  |  |  |
| [GPT-4o-mini](https://platform.openai.com/docs/models/gpt-4o-mini) |  |  |  |
| [GPT-4o](https://platform.openai.com/docs/models/gpt-4o) |  |  |  |
| [GPT-4](https://platform.openai.com/docs/models/gpt-4) |  |  |  |
| [o3](https://platform.openai.com/docs/models/o3) |  |  |  |
| [o3-mini](https://platform.openai.com/docs/models/o3-mini) |  |  |  |
| [DALL·E](https://platform.openai.com/docs/models/dall-e) |  |  |  |
| [o1](https://platform.openai.com/docs/models#o1) |  |  |  |
| [ChatGPT-4o-latest](https://platform.openai.com/docs/models#gpt-4o) [2](#user-content-fn-prod) |  |  |  |

## Footnotes

1.  Temperature is not supported for GPT-5. In Agents, when GPT-5 is selected the temperature control slider is disabled and the temperature is set to 1. [↩](#user-content-fnref-temp)
    
2.  Not intended for production use. [↩](#user-content-fnref-prod)
    

## Set up your AI platform credentials

To configure an AI platform with your API key, navigate to the **Resources** tab and select **Retool AI**. Select the AI model below for configuration instructions.

Configuring your own OpenAI API key disables the Retool-managed OpenAI connection. All existing AI Action queries using OpenAI automatically start using your connection.

To configure OpenAI with your API credentials:

1.  Navigate to the **Resources** tab and select **Retool AI**.
2.  Click **Set up** for the **OpenAI** platform.
3.  Enter the required credentials.
4.  Click **Enable**.
5.  (Optional) Update the **Default model** setting to use this model for [Ask AI](/queries/guides/ask), [workflow generation](/workflows/guides/generate-with-ai), and new [AI Actions](/workflows/guides/blocks/ai-action).

You can retrieve your OpenAI API key from the [API Keys](https://platform.openai.com/account/api-keys) page in your OpenAI account.

Where possible, create API credentials for each service you use to interact with your chosen AI platform. This allows you to best manage and revoke access without disruption. All API credentials used with Retool are encrypted and stored securely.

![](https://docs.retool.comhttps://docs.retool.com/assets/images/settings-39f36f8d13cc1a4ba10acc6004ccf0f9.png)