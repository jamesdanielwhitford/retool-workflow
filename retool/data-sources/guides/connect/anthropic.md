# Connect to Anthropic

Configure Anthropic AI models for Retool AI.

You can get started with Retool AI without needing any API credentials using a [Retool-managed model](/data-sources/concepts/models#retool-managed-and-self-managed-models). This enables you to evaluate and test AI queries before using them in production. When you're ready to use Retool AI in production, configure Anthropic with your own API credentials.

## Supported models

Retool-managed and self-managed Anthropic models are available for use in AI actions and agents.

| Model | AI actions | Agents |
| --- | --- | --- |
| [Claude Sonnet 4.5](https://docs.claude.com/en/docs/about-claude/models/overview#model-comparison-table) |  |  |
| [Claude Sonnet 4](https://docs.anthropic.com/en/docs/about-claude/models#model-comparison-table) |  |  |
| [Claude Opus 4](https://docs.anthropic.com/en/docs/about-claude/models#model-comparison-table) |  |  |
| [Claude Sonnet 3.7](https://docs.anthropic.com/en/docs/about-claude/models#model-comparison-table) |  |  |
| [Claude Haiku 4.5](https://www.anthropic.com/news/claude-haiku-4-5) |  |  |
| [Claude Haiku 3.5](https://docs.anthropic.com/en/docs/about-claude/models#model-comparison-table) |  |  |
| [Claude 3](https://docs.anthropic.com/claude/docs/models-overview#claude-3-a-new-generation-of-ai) |  |  |
| [Claude 2.1](https://docs.anthropic.com/claude/docs/legacy-model-guide) |  |  |
| [Claude 2](https://docs.anthropic.com/claude/docs/legacy-model-guide) |  |  |
| [Claude Instant 1.2](https://docs.anthropic.com/claude/docs/legacy-model-guide) |  |  |

## Set up your Anthropic credentials

To configure Anthropic with your API credentials:

1.  Navigate to the **Resources** tab and select **Retool AI**.
2.  Click **Set up** for the **Anthropic** platform.
3.  Enter the required credentials.
4.  Click **Enable**.
5.  (Optional) Update the **Default model** setting to use this model for [Ask AI](/queries/guides/ask), [workflow generation](/workflows/guides/generate-with-ai), and new [AI Actions](/workflows/guides/blocks/ai-action).

You can retrieve your Anthropic API key from your [Account settings](https://console.anthropic.com/account/keys).

Where possible, create API credentials for each service you use to interact with your chosen AI platform. This allows you to best manage and revoke access without disruption. All API credentials used with Retool are encrypted and stored securely.

![](https://docs.retool.comhttps://docs.retool.com/assets/images/settings-39f36f8d13cc1a4ba10acc6004ccf0f9.png)