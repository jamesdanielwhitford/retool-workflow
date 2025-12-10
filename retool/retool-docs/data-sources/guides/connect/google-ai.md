# Connect to Google Gemini

Configure Google AI models for Retool AI.

You can get started with Retool AI without needing any API credentials using a [Retool-managed model](/data-sources/concepts/models#retool-managed-and-self-managed-models). This enables you to evaluate and test AI queries before using them in production. When you're ready to use Retool AI in production, configure Google Gemini with your own API credentials.

## Supported models

Self-managed Google Gemini models are available for use in AI actions and agents.

| Model | AI actions | Agents |
| --- | --- | --- |
| [Gemini 3 Pro Preview](https://ai.google.dev/gemini-api/docs/models#gemini-3-pro) |  |  |
| [Gemini 2.5 Pro](https://ai.google.dev/gemini-api/docs/models#gemini-2.5-pro) |  |  |
| [Gemini 2.5 Flash](https://ai.google.dev/gemini-api/docs/models#gemini-2.5-flash) |  |  |
| [Gemini 2.0 Flash](https://ai.google.dev/gemini-api/docs/models#gemini-2.0-flash) |  |  |

## Set up your Google Gemini credentials

To configure Google with your API credentials:

1.  Navigate to the **Resources** tab and select **Retool AI**.
2.  Click **Set up** for the **Google** platform.
3.  Enter the required credentials.
4.  Click **Enable**.
5.  (Optional) Update the **Default model** setting to use this model for [Ask AI](/queries/guides/ask), [workflow generation](/workflows/guides/generate-with-ai), and new [AI Actions](/workflows/guides/blocks/ai-action).

You can retrieve your Google API key from either the [Google AI Studio dashboard](https://makersuite.google.com/app/apikey).

Where possible, create API credentials for each service you use to interact with your chosen AI platform. This allows you to best manage and revoke access without disruption. All API credentials used with Retool are encrypted and stored securely.

![](https://docs.retool.comhttps://docs.retool.com/assets/images/settings-39f36f8d13cc1a4ba10acc6004ccf0f9.png)