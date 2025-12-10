# Resources quickstart

Learn about the fundamental concepts of connecting your data to Retool.

This guide serves as an introduction to resources, data sources, and integrations. It covers many of the concepts and terminology you can expect to use as you connect data sources to use with apps and workflows. After reading this page, you should have a good understanding of the fundamentals for connecting APIs and databases.

## Introduction

You can connect almost any [data source](#data-sources) and make it available for use in your Retool organization as a [resource](#resources). Retool includes a wide range of [integrations](#integrations) and [authentication methods](#authentication-methods) so you can connect to almost any database or API.

Retool also offers a range of [built-in solutions](#built-in-solutions) that you can use instead of external data sources.

## Data sources

A _data source_ is somewhere you store and perform operations with data. This could be a [PostgreSQL database](https://www.postgresql.org/), the [Twilio REST API](https://www.twilio.com/docs/usage/api), an [Amazon S3 bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingBucket.html), etc. You can add as many data sources as you need to Retool and make them available for users to query.

## Resources

A [resource](/data-sources/quickstarts/resources) is a saved set of user-configured properties that determine how Retool interacts with a data source. You create a resource for each data source you want to use with Retool. You can then select the resource when writing a query so you can interact with the data.

![Query the new resource](https://docs.retool.comhttps://docs.retool.com/assets/images/a0991ccd-096c-4523-be64-8d14e903c4ec-4da1d1d94c2538b76e404ca5418c0b39.jpg)

Each resource has its own configuration options that Retool uses when interacting with a data source. This configuration can include:

-   Authentication credentials and flow (username and password, API key, OAuth, etc.)
-   Database connection settings (host, port, database name, etc.)
-   API settings (base URL, default headers, cookies, etc.)

### Retool access to resources

Retool Cloud organizations must ensure that any configured resources, such as APIs and databases, allow access from Retool's IP addresses. If you make use of inbound firewall rules, include the following IP addresses in its allowlist. Refer to your data source or firewall documentation for specific guidance.

Retool is gathering interest in a feature that would enable querying firewalled resources without allowlisting Retool’s IP address. To learn more or be considered for early access, contact [cloud-connect@retool.com](mailto:cloud-connect@retool.com).

By default, Retool uses the AWS `us-west-2` region, based in Oregon, US. To route resources through Europe or other regions, see the [outbound regions documentation](/data-sources/guides/connections/outbound-retool-regions).

To allow Retool access from one of its outbound regions, you must include the necessary IP addresses in your allowlist if you use inbound firewall rules. You can also use the [Get IP Allowlist by Region](/api/get-ip-allowlist-by-region) endpoint to retrieve this list programmatically.

### us-west-2

CIDR IP addresses

```
35.90.103.132/3044.208.168.68/30
```

Individual IP addresses

```
35.90.103.13235.90.103.13335.90.103.13435.90.103.13544.208.168.6844.208.168.6944.208.168.7044.208.168.71
```

### eu-central-1

CIDR IP addresses

```
3.77.79.248/30
```

Individual IP addresses

```
3.77.79.2483.77.79.2493.77.79.2503.77.79.251
```

### ap-southeast-1

Individual IP addresses

```
47.128.165.25254.169.175.7154.255.139.141
```

If you use Retool Self-hosted, refer to the [self-hosted network and storage requirements](/self-hosted/reference/requirements) for additional details.

### Lifecycle

When a resource query runs, Retool proxies the request to the data source, server-side, using the resource's configuration settings. This method ensures only Retool directly connects to a data source, not your users.

Loading diagram...

Retool abstracts away all of the complexities when connecting to a data source from your users. They only need to select the resource to use when writing a query. The type of data source is also displayed but your users only need to specify the resource. In addition, you can connect different data sources of the same type. For example, you can add multiple Amazon S3 buckets as different resources to distinguish their usage.

With this approach, users don't interact directly with your data sources. Retool avoids any client-side connections to the data source that could expose credentials and ensures all interactions use the same conditions. Resources also make [query caching](/queries/concepts/caching#use-query-caching) possible, which allows Retool to serve cached data and reduce the number of requests to a data source—potentially reducing costs.

### Authentication methods

Retool supports wide range of [authentication methods](/data-sources/guides/authentication/api), including:

-   API keys and tokens
-   Auth0
-   AWS IAM
-   Basic HTTP authentication
-   Bearer authentication
-   Digest authentication
-   Google service account
-   Oauth 1.0
-   Oauth 2.0
-   OAuth 2.0 custom applications
-   Session-based

You can also [configure custom authentication](/data-sources/guides/authentication/custom) to perform complex or bespoke resource authorization that require multiple steps.

## Integrations

_Integrations_ are the available data source types for which you can create a resource. Retool includes [built-in integrations](https://retool.com/integrations/) for many popular data sources that require minimal configuration, such as [SQL databases](/data-sources/guides/integrations/), [Twilio](https://retool.com/integrations/twilio), and [Stripe](https://retool.com/integrations/stripe).

If Retool doesn't have a built-in integration for a particular type of data source, you can connect to almost any API using [REST](/data-sources/guides/connect/rest), [GraphQL](/data-sources/guides/connect/graphql), or [SOAP](/data-sources/guides/connect/soap) integrations.

![Select a resource type](https://docs.retool.comhttps://docs.retool.com/assets/images/797f87a1-90a7-46a9-9f40-00a4c3dd2f8a-aa86e72856f0155f00ea7783f7b37c55.jpg)

## Built-in solutions

Retool has a number of built-in resources with which you can store and use data.

### Retool Database

[Retool Database](/data-sources/quickstarts/retool-database) is a fast, secure solution for saving and editing data to use in Retool apps. It combines a PostgreSQL database with a spreadsheet-like interface to manage your data. On Retool Cloud, the underlying database is managed by Retool. On [Self-hosted deployments](/self-hosted/guides/retool-database), you host your own PostgreSQL database.

### Retool Email

[Retool Email](/data-sources/quickstarts/retool-email) is a hosted email resource for cloud-hosted organizations to send emails without needing to configure an email provider. You can build apps and workflows that send emails using the **Retool Email** resource.

### Retool RPC

[Retool RPC](/data-sources/quickstarts/retool-rpc) (Remote Procedure Call) is a fast, secure solution for connecting your own codebase to Retool. You define functions in your backend and then call them from Retool apps using a Retool RPC resource.

### Retool Storage

[Retool Storage](/data-sources/quickstarts/retool-storage) is a Retool-hosted file store for cloud-hosted organizations. Using Retool Storage, you can upload and download files and use them in your apps and workflows. Retool Storage includes up to 5 GB of storage per organization. Files can be up to 40 MB each, although your browser may have settings that restrict this limit further.

Some file input components, such as [Image](https://retool.com/components/image) and [PDF](https://retool.com/components/pdf), have built-in support for files on Retool Storage; automatically uploading files without the need for separate queries.

### Retool Vectors

[Retool-managed Vectors](/data-sources/quickstarts/retool-vectors) is a hosted vector database that enables you to store unstructured text from documents and web pages for use with AI models through Retool. Retool abstracts away the complexities of preparing text and automatically generates the required data for AI models to make decisions using your data.

## Helper resources

_Helper resources_ don't interact with data sources. Instead, they provide you with additional functionality to transform or manipulate data. These resources include:

| Resource | Description |
| --- | --- |
| [Query JSON with SQL](/queries/guides/sql/query-json) | Write SQL statements to query JSON data. |
| [PDF Exporter](/queries/guides/generate-pdfs) | Export data as a PDF file. |
| [ParentWindow](/apps/guides/app-management/embed-apps) | Receive data from the parent page when using an embedded web app. |
| [Run JS Code](/queries/guides/javascript/) | Write JavaScript code to transform data or control app behavior. |
| [Mobile Push Notifications](/mobile/guides/app-management/push-notifications) | Send push notifications to Retool Mobile app users. |
| [Retool Workflow](/queries/guides/workflows) | Run a workflow using provided data and receive the output. |
| User Action | Perform actions for external users. |
| [Import from Query Library](/queries/guides/query-library) | Import a query from the shared Query Library. |