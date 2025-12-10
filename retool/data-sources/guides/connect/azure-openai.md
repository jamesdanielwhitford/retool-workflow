# Connect to Azure OpenAI

Configure Azure OpenAI AI models for Retool AI.

You can get started with Retool AI without needing any API credentials using a [Retool-managed model](/data-sources/concepts/models#retool-managed-and-self-managed-models). This enables you to evaluate and test AI queries before using them in production. When you're ready to use Retool AI in production, configure Azure OpenAI with your own API credentials.

## Supported models

Self-managed Azure OpenAI models are available for use in AI actions only.

## Set up your Azure OpenAI credentials

Azure OpenAI requires the following credentials:

-   API key.
-   Azure endpoint URL.
-   Deployment name (AI model).

To configure Azure OpenAI with your API credentials:

1.  Navigate to the **Resources** tab and select **Retool AI**.
2.  Click **Set up** for the **Azure OpenAI** platform.
3.  Enter the required credentials.
4.  Click **Enable**.
5.  (Optional) Update the **Default model** setting to use this model for [Ask AI](/queries/guides/ask), [workflow generation](/workflows/guides/generate-with-ai), and new [AI Actions](/workflows/guides/blocks/ai-action).

You can retrieve your Azure OpenAI credentials from the [Azure Portal](https://portal.azure.com).

Where possible, create API credentials for each service you use to interact with your chosen AI platform. This allows you to best manage and revoke access without disruption. All API credentials used with Retool are encrypted and stored securely.

When using Azure OpenAI, all AI Actions use the model specified in this configuration.

![](https://docs.retool.comhttps://docs.retool.com/assets/images/settings-39f36f8d13cc1a4ba10acc6004ccf0f9.png)