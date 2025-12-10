# Connect to Kafka

Learn how to connect Kafka to Retool.

| Apache Kafka Integration Availability |
| --- |
| Cloud | Generally Available | 
-   Available on all plans

 |
| Self-hosted Edge 3.94 or later | Generally Available | 

-   Available on all plans

 |
| Self-hosted Stable 3.114 or later | Generally Available | 

-   Available on all plans

 |

You can use the Kafka integration to create a resource and make it available in Retool. Once complete, your users can write queries that interact with Kafka data.

You can use the Kafka integration in Retool Apps and Retool Workflows to produce, consume, or commit messages to a topic.

## Requirements

The Kafka integration requirements depend on whether you have a cloud-hosted or self-hosted Retool organization. You may also need to make Kafka configuration changes before creating the resource.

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

Kafka settings and authentication

You must have sufficient access and familiarity with your Kafka data source so you can provide:

-   Required connection settings (e.g., URL and server variables).
-   Authentication credentials (e.g., API keys).

In some cases, you may need to make changes to your Kafka configuration, such as generating authentication credentials or allowing access through a firewall. Refer to the [configuration](#configuration) and authentication sections to learn more.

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

Kafka settings and authentication

You must have sufficient access and familiarity with your Kafka data source so you can provide:

-   Required connection settings (e.g., URL and server variables).
-   Authentication credentials (e.g., API keys).

In some cases, you may need to make changes to your Kafka configuration, such as generating authentication credentials or allowing access through a firewall. Refer to the [configuration](#configuration) and authentication sections to learn more.

CA Certificates

If your Kafka implementation's SSL certificates are signed by an internal CA, your Retool deployment cannot connect until you configure it to trust your CA. You do this by setting `NODE_EXTRA_CA_CERTS` to the absolute path of your certificate files. The files need to include one or more trusted certificates in PEM format. For more information, refer to [Configure SSL and custom certificates](/self-hosted/guides/certificates).

## Configure the resource

Sign in to your Retool organization and navigate to the **Resources** tab. Click **Create new > Resource**, then select **Kafka**.

### Configuration

Specify the name, location, and description to use for your Kafka resource. Retool displays the resource name and type in query editors to help users identify them.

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

The Kafka integration supports the following authentication methods. Depending on which authentication method you use, you may need to make changes to your Kafka configuration.

### Cloud-hosted organizations

SASL mechanism

The Simple Authentication and Security Layer (SASL) mechanism. Options include `PLAIN`, `SCRAM-SHA-256`, and `SCRAM-SHA-512`. Defaults to `SCRAM-SHA-512`.

Security Protocol

The security protocol. Options include `SASL_SSL`, `SSL`, `SASL_PLAINTEXT`, `PLAINTEXT`. Defaults to `SASL_SSL`.

Bootstrap Servers

The Kafka brokers in the cluster that you want to connect to, in a comma-separated list.

Username and password

Authentication is performed with a username and password. You must be able to obtain and provide these credentials to create the resource.

### Self-hosted organizations

SASL mechanism

The Simple Authentication and Security Layer (SASL) mechanism. Options include `PLAIN`, `SCRAM-SHA-256`, and `SCRAM-SHA-512`. Defaults to `SCRAM-SHA-512`.

Security Protocol

The security protocol. Options include `SASL_SSL`, `SSL`, `SASL_PLAINTEXT`, `PLAINTEXT`. Defaults to `SASL_SSL`.

Bootstrap Servers

The Kafka brokers in the cluster that you want to connect to, in a comma-separated list.

Username and password

Authentication is performed with a username and password. You must be able to obtain and provide these credentials to create the resource.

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

## Query the Kafka resource

When querying the Kafka resource, you can choose from one of three actions:

-   Produce messages for a topic
-   Consume messages from a topic
-   Commit messages in a topic

Consumer groups are automatically deleted after 7 days without use, unless you [edit Kafka's `offsets.retention.minutes` value](https://kafka.apache.org/documentation/#brokerconfigs_offsets.retention.minutes).

To create a new `Consumer Group` within Retool, click the button and enter the desired value. After refreshing, the new value appears in the dropdown.

## Next steps

Your Kafka resource is now ready to use. Check out related [queries and code](/queries/) documentation to learn how to interact with Kafka data.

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