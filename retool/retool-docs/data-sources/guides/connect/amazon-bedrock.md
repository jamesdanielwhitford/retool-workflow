# Connect to Amazon Bedrock

Configure Amazon Bedrock AI models for Retool AI.

You can get started with Retool AI without needing any API credentials using a [Retool-managed model](/data-sources/concepts/models#retool-managed-and-self-managed-models). This enables you to evaluate and test AI queries before using them in production. When you're ready to use Retool AI in production, configure Amazon Bedrock with your own API credentials.

## Supported models

Self-managed Amazon Bedrock models are available for use in AI actions only.

Amazon Bedrock is a managed service that can be configured for different AI models, such as Anthropic or Cohere models. The models available for use with Retool AI depend on the models you configure for Bedrock.

## Set up your Amazon Bedrock credentials

Amazon Bedrock requires the following credentials:

-   **AWS IAM access key ID**.
-   **AWS IAM secret access key**.
-   **AWS Region**.

You can also provide an optional **AWS IAM Session Token**, if required. Log in to the [AWS IAM dashboard](https://us-east-1.console.aws.amazon.com/iamv2/home?) to obtain your IAM credentials.

Retool recommends using an AWS-managed policy instead of building one from scratch. Refer to the [AWS managed policies for Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/security-iam-awsmanpol.html) documentation for more information.

To configure Amazon Bedrock with your API credentials:

1.  Navigate to the **Resources** tab and select **Retool AI**.
2.  Click **Set up** for the **Amazon Bedrock** platform.
3.  Enter the required credentials.
4.  Click **Enable**.
5.  (Optional) Update the **Default model** setting to use this model for [Ask AI](/queries/guides/ask), [workflow generation](/workflows/guides/generate-with-ai), and new [AI Actions](/workflows/guides/blocks/ai-action).

![](https://docs.retool.comhttps://docs.retool.com/assets/images/bedrock-settings-a096926ba9752663d7085090b85c79cc.png)

Where possible, create API credentials for each service you use to interact with your chosen AI platform. This allows you to best manage and revoke access without disruption. All API credentials used with Retool are encrypted and stored securely.

![](https://docs.retool.comhttps://docs.retool.com/assets/images/bedrock-default-92eb6895e9f5ceaf3d9c43bf38eddf47.png)