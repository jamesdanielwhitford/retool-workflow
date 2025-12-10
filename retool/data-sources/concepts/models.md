# Retool AI providers and models

Learn about the different AI providers and models that Retool supports.

AI providers use _models_ that are trained on specific types of data to make relevant decisions and perform tasks. For example, you would interact with one type of model to generate chat responses and a different model to generate images. AI models are also known as LLMs (large language models).

In general, a model is a collective group of model instances, each of which vary in terms of functionality or data. For example, there are different instances of OpenAI's GPT-4 model, such as `GPT-4o` and `GPT-4o-mini`. You can specify the exact model instance when configuring Retool AI.

Retool [supports a number of AI providers](#available-ai-providers-and-models) and their models for use with AI [actions](/queries/quickstart#ai-actions) and [agents](/agents/quickstart).

## AI tokens

Use OpenAI's [tokenizer tool](https://platform.openai.com/tokenizer) to calculate how many tokens would result from a passage of text.

AI models use _tokens_, rather than characters or bytes, to represent the commonality of sequences and usage. In general, a single token can equate to approximately four characters.

The text you provide in an AI query is converted by the model into tokens, after which it can generate the necessary response.

## Retool-managed and self-managed models

LLM interactions work by making API requests with an AI provider. As with most other APIs, these requests require authorization credentials, such as an API key. Retool provides access to certain AI models using Retool-managed connections that use Retool's own API keys.

A Retool-managed LLM connection enables you to start building and testing with AI models straight away without needing any additional tools or services. Once you're ready to use your AI actions or agents in production, you then need to provide your own authorization credentials. The connection then becomes self-managed.

For instance, you can immediately start building an agent using `GPT-4o-mini` with the Retool-managed OpenAI connection. Once your agent is ready for use, you then update the OpenAI connection and provide your own OpenAI API key.

Some AI models are only available for use as self-managed connections.

## Available AI providers and models

Retool supports a number of [AI providers](/data-sources/concepts/models) and their models for use with [AI actions](/queries/concepts/actions) and [agents](/agents/). Agents only support models that allow tool creation. Refer to the following information to learn which models are supported with AI actions or agents.

### OpenAI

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
    

### Anthropic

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

### Google Gemini

Self-managed Google Gemini models are available for use in AI actions and agents.

| Model | AI actions | Agents |
| --- | --- | --- |
| [Gemini 3 Pro Preview](https://ai.google.dev/gemini-api/docs/models#gemini-3-pro) |  |  |
| [Gemini 2.5 Pro](https://ai.google.dev/gemini-api/docs/models#gemini-2.5-pro) |  |  |
| [Gemini 2.5 Flash](https://ai.google.dev/gemini-api/docs/models#gemini-2.5-flash) |  |  |
| [Gemini 2.0 Flash](https://ai.google.dev/gemini-api/docs/models#gemini-2.0-flash) |  |  |

### Azure OpenAI

Self-managed Azure OpenAI models are available for use in AI actions and agents.

Rather than selecting from a predefined set of models, you create and deploy an Azure OpenAI service with a [specific model](https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/models). You then provide the endpoint and model name when configuring the API credentials. Refer to [Connect to Azure OpenAI](/data-sources/guides/connect/azure-openai) for how to get started.

Retool charges a flat-rate hourly fee with the self-managed LLM key [model price](#retool-agents-pricing) for Azure OpenAI.

### Amazon Bedrock

Self-managed Amazon Bedrock models are available for use in AI actions only.

Amazon Bedrock is a managed service that can be configured for different AI models, such as Anthropic or Cohere models. The models available for use with Retool AI depend on the models you configure for Bedrock.

### Baseten

Retool-managed and self-managed Baseten models are available for use in AI agents only.

| Model | AI actions | Agents |
| --- | --- | --- |
| [DeepSeek-V3](https://api-docs.deepseek.com/news/news1226#-api-pricing-update) |  |  |
| [DeepSeek-r1](https://api-docs.deepseek.com/news/news250120) |  |  |
| [Kimi K2 Instruct](https://moonshotai.github.io/Kimi-K2/) |  |  |

### Custom AI provider

Self-managed custom AI provider models are available for use in AI actions and agents.

You can connect a [custom AI provider](/data-sources/guides/connect/custom-ai-provider) to Retool that adheres to an OpenAI, Anthropic, Google, or Cohere schema.

## AI usage rate limiting

Retool imposes the following rate limits on Retool-managed key usage. Rate limits are per organization, per hour (over a rolling time window).

| Feature | Hourly rate limit |
| --- | --- |
| Retool Agents | 20,000,000 tokens |
| Assist | 100,000,000 tokens |
| All other AI functionality [1](#user-content-fn-ai) | 250,000 tokens |

This rate limit is intended to prevent abuse of resources and to limit Retool-managed key usage to non-production instances. Each AI provider also imposes their own rate limits, which also apply to Retool users.

If you encounter a rate limit imposed by Retool or by an AI provider, you will receive a `429` error with a message describing the kind of rate limit that was hit.

Rate limits are cumulative, and they encompass all AI usage. For example, if you are using [Vectors](/data-sources/guides/vectors/), you may reach this limit very quickly. These rate limits apply to any customer using Retool-provided keys, regardless of deployment method or plan type. Retool is unable to make exceptions to or raise this rate limit.

If you do not wish to be subject to Retool-imposed rate limits, or are ready to use AI in production, [configure AI platforms](/data-sources/guides/integrations/) to use your own API credentials. Self-managed connections are not subject to Retool-imposed rate limits.

## Model usage and pricing

Retool's pricing for AI model usage differs between Retool features.

### Assist pricing

Usage for [Assist](/apps/guides/assist/) is measured by _credit_. For a limited time, free plans can use up to 100 credits for free, and paid plans (Team, Business, and Enterprise) can use unlimited free credits.

Refer to the [Assist billing and usage](/support/billing-usage/assist) support documentation for more information.

### Retool Agents pricing

Usage for [Retool Agents](/agents/) is measured by _hour_, and the hourly rate differs for Retool-managed LLMs and self-managed LLMs. Refer to the [Agents billing and usage](/support/billing-usage/agents) support documentation for more information.

### Retool-managed LLMs

Retool provides access to [OpenAI](https://openai.com), [Anthropic](https://www.anthropic.com), and [Baseten](https://www.baseten.co) AI models for Agents through a Retool-managed connection.

Retool uses an hourly rate for billable usage of managed LLM connections. The exact cost varies depending on provider costs, as shown in the table below.

### Self-managed LLMs

You can provide your own authorization credentials for each AI provider and the models supported by Retool. Retool also supports the use of [custom AI providers](#custom-ai-provider), allowing you to make use of many more models.

Once you are ready to use Retool Agents in a production environment, you must provide your own credentials. This ensures that your agents aren't restricted by the Retool-managed connection limits.

To simplify billing, Retool charges a flat-rate hourly fee when using a self-managed LLM connection, as shown in the **Self-managed LLM/key** entry of the table below.

[View app](https://ai.docsdemos.retool.com/p/pricing/models)

Refer to [Agent usage](/support/billing-usage/agents) for more information about [Billing and usage](/support/billing-usage) for Retool Agents.

## Footnotes

1.  Including, but not limited to: [AI actions](/queries/concepts/actions), [Ask AI](/queries/concepts/ask), [AI-generated READMEs](/apps/guides/app-management/app-documentation), [Retool Vectors](/data-sources/quickstarts/retool-vectors), and the [LLM Chat component](/apps/guides/forms-inputs/llm-chat). [↩](#user-content-fnref-ai)