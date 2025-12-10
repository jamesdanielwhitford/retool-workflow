# Connect to Amazon SQS

Learn how to connect Amazon SQS to Retool.

| Amazon SQS Integration Availability |
| --- |
| Cloud | Generally Available | 
-   Available on all plans

 |
| Self-hosted Edge 3.102 or later | Generally Available | 

-   Available on all plans

 |
| Self-hosted Stable 3.114 or later | Generally Available | 

-   Available on all plans

 |

You can use the SQS integration to create a resource and make it available in Retool. Once complete, your users can write queries that interact with SQS data.

You can use the Amazon SQS integration in apps and workflows to send, receive, and delete messages from a queue.

## Requirements

The SQS integration requirements depend on whether you have a cloud-hosted or self-hosted Retool organization. You may also need to make SQS configuration changes before creating the resource.

### Cloud-hosted organizations

Sufficient user permissions to create resources

All users for Retool organizations on Free or Team [plans](https://retool.com/pricing/) have global **Edit** permissions and can add, edit, and remove resources. If your organization manages [user permissions](/permissions/guides/configure-permission-groups) for resources, you must be a member of a group with **Edit all** permissions.

Allow Retool to access the data source

If the data source is behind a firewall or restricts access based on IP address, then you must ensure that your Retool organization can access it. If necessary, configure your data source to [allow access from Retool's IP addresses](/data-sources/reference/ip-allowlist-cloud-orgs).

To allow Retool access from one of its outbound regions, you must include the necessary IP addresses in your allowlist if you use inbound firewall rules. You can also use the [Get IP Allowlist by Region](/api/get-ip-allowlist-by-region) endpoint to retrieve this list programmatically.

-   us-west-2
-   eu-central-1
-   ap-southeast-1

CIDR IP addresses

```
35.90.103.132/3044.208.168.68/30
```

Individual IP addresses

```
35.90.103.13235.90.103.13335.90.103.13435.90.103.13544.208.168.6844.208.168.6944.208.168.7044.208.168.71
```

CIDR IP addresses

```
3.77.79.248/30
```

Individual IP addresses

```
3.77.79.2483.77.79.2493.77.79.2503.77.79.251
```

Individual IP addresses

```
47.128.165.25254.169.175.7154.255.139.141
```

Retool is building support for querying firewalled resources without allowlisting Retool’s IP address. To learn more or be considered for early access, contact [cloud-connect@retool.com](mailto:cloud-connect@retool.com).

SQS settings and authentication

You must have sufficient access and familiarity with your SQS data source so you can provide:

-   Required connection settings (e.g., URL and server variables).
-   Authentication credentials (e.g., API keys).

In some cases, you may need to make changes to your SQS configuration, such as generating authentication credentials or allowing access through a firewall. Refer to the [configuration](#configuration) and authentication sections to learn more.

Set up SQS policy credentials

Set up an Amazon SQS queue for Retool to access. Generate an [SQS policy](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-using-identity-based-policies.html) for that resource with rights to the following actions:

```
"Effect":"Allow","Action":[  "sqs:SendMessage",  "sqs:ReceiveMessage",  "sqs:DeleteMessage",  "sqs:GetQueueAttributes",  "sqs:ListTopics"]
```

### Self-hosted organizations

CIDR IP addresses

```
35.90.103.132/3044.208.168.68/30
```

Individual IP addresses

```
35.90.103.13235.90.103.13335.90.103.13435.90.103.13544.208.168.6844.208.168.6944.208.168.7044.208.168.71
```

### us-west-2

CIDR IP addresses

```
3.77.79.248/30
```

Individual IP addresses

```
3.77.79.2483.77.79.2493.77.79.2503.77.79.251
```

### eu-central-1

Individual IP addresses

```
47.128.165.25254.169.175.7154.255.139.141
```

### ap-southeast-1

Sufficient user permissions to create resources

All users for Retool organizations on Free or Team [plans](https://retool.com/pricing/) have global **Edit** permissions and can add, edit, and remove resources. If your organization manages [user permissions](/permissions/guides/configure-permission-groups) for resources, you must be a member of a group with **Edit all** permissions.

Allow your deployment to access the data source

Your self-hosted deployment must have access to the data source. Ensure that any potential firewall rules for either the data source or your deployment instance are updated to allow them to communicate.

SQS settings and authentication

You must have sufficient access and familiarity with your SQS data source so you can provide:

-   Required connection settings (e.g., URL and server variables).
-   Authentication credentials (e.g., API keys).

In some cases, you may need to make changes to your SQS configuration, such as generating authentication credentials or allowing access through a firewall. Refer to the [configuration](#configuration) and authentication sections to learn more.

Set up SQS policy credentials

Set up an Amazon SQS queue for Retool to access. Generate an [SQS policy](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-using-identity-based-policies.html) for that resource with rights to the following actions:

```
"Effect":"Allow","Action":[  "sqs:SendMessage",  "sqs:ReceiveMessage",  "sqs:DeleteMessage",  "sqs:GetQueueAttributes",  "sqs:ListTopics"]
```

## Configure the resource

Sign in to your Retool organization and navigate to the **Resources** tab. Click **Create new > Resource**, then select **SQS**.

### Configuration

Specify the name, location, and description to use for your SQS resource. Retool displays the resource name and type in query editors to help users identify them.

Provide the following configuration settings to create the resource. Depending on how your data source is configured, you may also need to provide optional settings for Retool to connect.

### Cloud-hosted organizations

Name

The name to use for the resource.

Description

A description of the resource. If enabled, [Assist](/apps/guides/assist/) uses the **Description** to gain additional context about the resource. This setting has a max length of 600k characters.

Override default outbound Retool region

Retool connects to your data source from the `us-west-2` region. Choosing a different outbound region can improve performance through geographic proximity.

| Region | Location |
| --- | --- |
| **us-west-2** | US West (Oregon) |
| **eu-central-1** | Europe (Frankfurt, Germany) |
| **ap-southeast-1** | Asia-Pacific (Singapore) |

### Self-hosted organizations

Name

The name to use for the resource.

Description

A description of the resource. If enabled, [Assist](/apps/guides/assist/) uses the **Description** to gain additional context about the resource. This setting has a max length of 600k characters.

### Authentication

The SQS integration supports the following authentication methods. Depending on which authentication method you use, you may need to make changes to your SQS configuration.

### Cloud-hosted organizations

AWS Identity and Access Management

Authentication is performed using the provided [AWS security credentials](https://docs.aws.amazon.com/general/latest/gr/aws-sec-cred-types.html#access-keys-and-secret-access-keys). You must be able to obtain and provide these credentials to create the resource.

Region

The AWS region with which to connect (e.g., `us-east-1`). This is often part of the base URL.

| Region | Location |
| --- | --- |
| **us-east-1** | US East (N. Virginia) |
| **us-east-2** | US East (Ohio) |
| **us-west-1** | US West (N. California) |
| **us-west-2** | US West (Oregon) |
| **af-south-1** | Africa (Cape Town) |
| **ap-east-1** | Asia Pacific (Hong Kong) |
| **ap-northeast-1** | Asia Pacific (Tokyo) |
| **ap-northeast-2** | Asia Pacific (Seoul) |
| **ap-northeast-3** | Asia Pacific (Osaka) |
| **ap-south-1** | Asia Pacific (Mumbai) |
| **ap-south-2** | Asia Pacific (Bahrain) |
| **ap-southeast-1** | Asia Pacific (Singapore) |
| **ap-southeast-2** | Asia Pacific (Sydney) |
| **ap-southeast-3** | Asia Pacific (Jakarta) |
| **ap-southeast-4** | Asia Pacific (Hong Kong) |
| **ca-central-1** | Canada (Central) |
| **eu-central-1** | Europe (Frankfurt) |
| **eu-central-2** | Europe (Warsaw) |
| **eu-north-1** | Europe (Stockholm) |
| **eu-south-1** | Europe (Milan) |
| **eu-south-2** | Europe (London) |
| **eu-west-1** | Europe (Ireland) |
| **eu-west-2** | Europe (London) |
| **eu-west-3** | Europe (Paris) |
| **me-central-1** | Middle East (Bahrain) |
| **me-south-1** | Middle East (Bahrain) |
| **sa-east-1** | South America (São Paulo) |
| **us-gov-east-1** | AWS GovCloud (US-East) |
| **us-gov-west-1** | AWS GovCloud (US-West) |

Access key ID

The access key ID with which to authenticate.

Secret key ID

The secret key ID with which to authenticate.

Role to assume (ARN)

A different role to use for accessing the API.

Queue Name Prefix

The prefix that Retool appends to queues.

### Self-hosted organizations

AWS Identity and Access Management

Authentication is performed using the provided [AWS security credentials](https://docs.aws.amazon.com/general/latest/gr/aws-sec-cred-types.html#access-keys-and-secret-access-keys). You must be able to obtain and provide these credentials to create the resource.

Credential provider chain

Authentication is performed using AWS credentials sourced from the [credential provider chain](https://docs.aws.amazon.com/sdkref/latest/guide/standardized-credentials.html#credentialProviderChain). Use this option to authenticate with credentials provided in environment variables or the underlying instance role.

Region

The AWS region with which to connect (e.g., `us-east-1`). This is often part of the base URL.

| Region | Location |
| --- | --- |
| **us-east-1** | US East (N. Virginia) |
| **us-east-2** | US East (Ohio) |
| **us-west-1** | US West (N. California) |
| **us-west-2** | US West (Oregon) |
| **af-south-1** | Africa (Cape Town) |
| **ap-east-1** | Asia Pacific (Hong Kong) |
| **ap-northeast-1** | Asia Pacific (Tokyo) |
| **ap-northeast-2** | Asia Pacific (Seoul) |
| **ap-northeast-3** | Asia Pacific (Osaka) |
| **ap-south-1** | Asia Pacific (Mumbai) |
| **ap-south-2** | Asia Pacific (Bahrain) |
| **ap-southeast-1** | Asia Pacific (Singapore) |
| **ap-southeast-2** | Asia Pacific (Sydney) |
| **ap-southeast-3** | Asia Pacific (Jakarta) |
| **ap-southeast-4** | Asia Pacific (Hong Kong) |
| **ca-central-1** | Canada (Central) |
| **eu-central-1** | Europe (Frankfurt) |
| **eu-central-2** | Europe (Warsaw) |
| **eu-north-1** | Europe (Stockholm) |
| **eu-south-1** | Europe (Milan) |
| **eu-south-2** | Europe (London) |
| **eu-west-1** | Europe (Ireland) |
| **eu-west-2** | Europe (London) |
| **eu-west-3** | Europe (Paris) |
| **me-central-1** | Middle East (Bahrain) |
| **me-south-1** | Middle East (Bahrain) |
| **sa-east-1** | South America (São Paulo) |
| **us-gov-east-1** | AWS GovCloud (US-East) |
| **us-gov-west-1** | AWS GovCloud (US-West) |

Access key ID

The access key ID with which to authenticate.

Secret key ID

The secret key ID with which to authenticate.

Role to assume (ARN)

A different role to use for accessing the API.

Queue Name Prefix

The prefix that Retool appends to the queue.

## Test the connection

Click **Test Connection** to verify that Retool can successfully connect to the data source. If the test fails, check the resource settings and try again.

Testing a connection only checks whether Retool can successfully connect to the resource. It cannot check whether the provided credentials have sufficient privileges or can perform every supported action.

## Save the resource

Click **Create resource** to complete the setup. You can then click either **Create app** to immediately start building a Retool app or **Back to resources** to return to the list of resources.

## Enable the Java DB Connector

For Retool Self-hosted users, Retool provides a _Java DBConnector_, designed to enhance the performance and stability of certain integrations. This connector is required for the Amazon SQS, Databricks, and Kafka connectors.

The instructions for enabling the Java DB connector differ based on whether you use [Helm](/self-hosted/tutorials/kubernetes/helm) as a package manager:

### With Helm

Always upgrade your deployment to use the latest version of Retool's Helm chart. The latest version is [](https://github.com/tryretool/retool-helm/releases/tag/).

Run `helm search repo retool/retool` to check the current version of Retool's Helm chart that is installed. Use `helm upgrade`to then upgrade the Helm chart version, if required.

Upgrade Retool Helm chart version

```
helm upgrade -f values.yaml my-retool retool/retool --version 
```

Next, add the following to `values.yaml`:

```
dbconnector:  java:    enabled: true
```

Restart your Retool deployment instance for these changes to take effect.

### Without Helm

The Java DBConnector is automatically enabled and no action is required.

To disable the connector, set the `DISABLE_JAVA_DBCONNECTOR` environment variable to `true`, then restart your Retool instance.

## Next steps

Your SQS resource is now ready to use. Check out related [queries and code](/queries/) documentation to learn how to interact with SQS data.

[

## Queries and code quickstart

Fundamental concepts of queries and code.

](/queries/quickstart)

[

## Resource query tutorial

Hands-on introduction to querying APIs and databases.

](/queries/tutorials/resource-query)

[

## Explore database schemas

Learn how to explore database schemas.

](/queries/guides/sql/database-schema)

[

## Read SQL data

Learn how to retrieve data with SQL.

](/queries/guides/sql/queries)

[

## Write SQL data

Learn how to write data with SQL.

](/queries/guides/sql/writes)