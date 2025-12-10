# Configure your organization for Assist

Learn how to configure your organization so your users can use Assist.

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

An organization admin must complete the steps in the following sections to make sure your organization is ready to use Assist.

To learn how to prompt Assist, visit the [prompting guide](/apps/guides/assist/prompt).

## Configure organization settings

Ensure that Assist is enabled and that it has access to the proper resources. These steps differ slightly depending on your plan.

### Free, Team, and Business plans

1.  To ensure your users can access Assist, navigate to **Settings** > **AI**. Verify that the **Retool AI** and **Assist Tab** settings are toggled on.
2.  Navigate to **Resources** > **Retool AI**. Ensure that _both_ OpenAI and Anthropic are enabled in the **Retool managed** section.

### Enterprise plan

1.  To ensure your users can access Assist, navigate to **Settings** > **AI**. Verify that the **Retool AI** and **Assist Tab** settings are toggled on. Enterprise customers can optionally [configure model providers](#optional-configure-model-provider).
2.  Navigate to **Resources** > **Retool AI**. Ensure that each AI provider that you will use is enabled. You can choose to use Retool-managed keys or self-managed keys.

### Optional: Configure model provider

Retool designed Assist to use two AI providers by default: OpenAI and Anthropic. Using both providers enables Assist to optimize for speed and quality.

However, some customers may need to consolidate AI services with a single model provider. To accommodate these customers, admins on the Enterprise plan can configure Assist to work with a single model provider.

Retool currently supports the following options for Assist model providers:

If **Anthropic + OpenAI** is selected, Retool will first attempt to use the Anthropic resource for Anthropic requests. If the Anthropic resource is not enabled, Retool will attempt to send requests to Anthropic through Amazon Bedrock.

-   (Default) Anthropic + OpenAI.
-   Only Anthropic.
-   Only Amazon Bedrock.
-   Only Azure OpenAI.

To enable the use of Amazon Bedrock or Azure OpenAI as a single model provider, reach out to your account manager.

1.  Navigate to **Settings** > **AI**.
2.  Under **Assist Tab**, change the **Choose Assist provider** setting to your selected single model provider.

![AI settings page](https://docs.retool.comhttps://docs.retool.com/assets/images/assist_provider-b058c806d4d498bb29d53e1b9fb85da3.png)

App generation results may not be optimized when using a single model provider. Retool recommends setting **Choose Assist provider** to **Default: (Anthropic + OpenAI)**.

## Self-hosted configuration

Complete the steps in the following sections if your deployment is self-hosted. Skip these steps if you use Retool Cloud.

### Configure environment variables

The following section is required only if your deployment uses [Retool-managed AI models](/data-sources/concepts/models#retool-managed-and-self-managed-models). If you are using a self-managed model, you can skip this section.

Configure environment variables

To enable Assist on self-hosted deployments using a [Retool-managed key](/data-sources/concepts/models#retool-managed-and-self-managed-models), set the following [environment variables](/self-hosted/reference/environment-variables/).

| Environment variable | Value |
| --- | --- |
| `LICENSE_KEY` | Your self-hosted Retool license key. |
| `OPENAI_PROXY_HOST` | Set to `https://spb8yl7d3j.execute-api.us-west-2.amazonaws.com`. |
| `OPENAI_PROXY_API_TOKEN` | Contact your Retool account manager (or `support@retool.com` if you don't have an account manager) to generate a Retool-provided token. |
| `OPENAI_SECRET_KEY` | Set to an empty string. |

For `OPENAI_PROXY_API_TOKEN`, contact your Retool account manager (or `support@retool.com` if you don't have an account manager) to generate a Retool-provided token. Keys provided by Retool are subject to restrictive rate limits and are not suitable for production use cases. If the rate limiting is an issue, use your own key and set it from the **Settings** > **AI** resource page.

### Optional: Configure AI proxy

The following section is required only if your deployment uses [self-managed AI models](/data-sources/concepts/models#retool-managed-and-self-managed-models). If you use Retool-managed models, you can skip this section.

If you use a proxy to make calls to LLM providers (such as [LiteLLM](https://www.litellm.ai/) or [LLM Proxy Server](https://pypi.org/project/llm-proxy-server/)), you must to configure the models for each provider that Assist uses.

Assist models

Retool uses the following models for app generation with Assist:

| Provider | Models |
| --- | --- |
| OpenAI | GPT-5.1  
GPT-5  
GPT-5-mini  
GPT-5-nano  
GPT-4.1  
GPT-4.1-nano |
| Anthropic | Claude Sonnet 4.5  
Claude Sonnet 4  
Claude Sonnet 3.7  
Claude Haiku 4.5  
Claude Haiku 3.5 |
| Amazon Bedrock | Claude Sonnet 4.5  
Claude Sonnet 4  
Claude Sonnet 3.7  
Claude Haiku 4.5  
Claude Haiku 3.5 |
| Azure OpenAI | GPT-5.1  
GPT-5  
GPT-5-mini  
GPT-5-nano  
GPT-4.1  
GPT-4.1-nano |

Enterprise customers can [select a single model provider](#configure-model-provider), but it is not possible to configure which models Assist uses. You must configure your proxy to use all the models associated with your chosen provider.

## Choose a change management strategy

Assist includes an integrated versioning strategy, which identifies an initial version of your app and creates updated versions that it saves to history as users prompt. Users can view the versions in the **Releases and history** tab.

As an admin, consider whether you would like to recommend a particular change management strategy to isolate Assist changes:

-   **Releases**: Organizations on the Team, Business, and Enterprise plan can use [releases](/apps/guides/app-management/releases-history) to manage changes. Users can create a "before" version of the app, and roll back changes to that version if necessary.
-   **Source Control**: Organizations on the Enterprise plan can use Source Control to [protect apps](/source-control/guides/protect/apps) before prompting Retool to make changes. Consider advising that users create a new branch to experiment with Assist.

## Track usage

_For a limited time, all Assist usage is free._

While Assist is free, Retool recommends monitoring your usage of Assist. This will help you make a decision about which plan is best suited for your organization’s usage of Assist.

Organization admins can monitor Assist usage in **Settings** > **Plans & Billing** under the **Assist billing** tab.

![Assist usage interface.](https://docs.retool.comhttps://docs.retool.com/assets/images/billing-cef1333cbb1a4da1d687cc169c86e297.png)

Individual users on Free, Team, and Business plans can monitor their individual usage using the **Credits** button in the Assist interface at any time to view their usage during the current billing cycle.

For more information about usage and billing, refer to the [Assist support documentation.](/support/billing-usage/assist)