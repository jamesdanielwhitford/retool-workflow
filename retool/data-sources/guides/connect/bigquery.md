# Connect to BigQuery

Learn how to connect your BigQuery data to Retool.

You can use the BigQuery integration to create a resource and make it available in Retool. Once complete, your users can write queries that interact with BigQuery data.

## Requirements

The BigQuery integration requirements depend on whether you have a cloud-hosted or self-hosted Retool organization. You may also need to make BigQuery configuration changes before creating the resource.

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

BigQuery settings and authentication

You must have sufficient access and familiarity with your BigQuery data source so you can provide:

-   Required connection settings (e.g., URL and server variables).
-   Authentication credentials (e.g., API keys).

In some cases, you may need to make changes to your BigQuery configuration, such as generating authentication credentials or allowing access through a firewall. Refer to the [configuration](#configuration) and authentication sections to learn more.

Custom OAuth 2.0 client credentials

Authentication is performed using a custom OAuth 2.0 client app. You must create this client and then provide its credentials. Once configured, your users are redirected to BigQuery to sign in and authorize Retool to access data.

OAuth apps typically require the following values during creation:

-   **OAuth callback URL**: The URL to which users are redirected once they have successfully signed in.
-   **Scopes** : The permissions granted to Retool. Each scope defines a specific set of permissions (e.g., `messages:read` to read messages `users:write` to create new users). You must ensure that any scopes defined in your OAuth app matches the scopes you specify when configuring the resource.

Once you've created an OAuth app you can obtain its credentials, such as the **Client ID** and **Client secret**. You then provide these to configure Retool for OAuth authentication.

Refer to the [BigQuery documentation](https://docs.retool.com/data-sources/guides/authentication/google-oauth) for detailed instructions on creating an OAuth app.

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

BigQuery settings and authentication

You must have sufficient access and familiarity with your BigQuery data source so you can provide:

-   Required connection settings (e.g., URL and server variables).
-   Authentication credentials (e.g., API keys).

In some cases, you may need to make changes to your BigQuery configuration, such as generating authentication credentials or allowing access through a firewall. Refer to the [configuration](#configuration) and authentication sections to learn more.

Custom OAuth 2.0 client credentials

Authentication is performed using a custom OAuth 2.0 client app. You must create this client and then provide its credentials. Once configured, your users are redirected to BigQuery to sign in and authorize Retool to access data.

OAuth apps typically require the following values during creation:

-   **OAuth callback URL**: The URL to which users are redirected once they have successfully signed in.
-   **Scopes** : The permissions granted to Retool. Each scope defines a specific set of permissions (e.g., `messages:read` to read messages `users:write` to create new users). You must ensure that any scopes defined in your OAuth app matches the scopes you specify when configuring the resource.

Once you've created an OAuth app you can obtain its credentials, such as the **Client ID** and **Client secret**. You then provide these to configure Retool for OAuth authentication.

Refer to the [BigQuery documentation](https://docs.retool.com/data-sources/guides/authentication/google-oauth) for detailed instructions on creating an OAuth app.

## Configure the resource

Sign in to your Retool organization and navigate to the **Resources** tab. Click **Create new > Resource**, then select **BigQuery**.

### Configuration

Specify the name, location, and description to use for your BigQuery resource. Retool displays the resource name and type in query editors to help users identify them.

Provide the following configuration settings to create the resource. Depending on how your data source is configured, you may also need to provide optional settings for Retool to connect.

### Cloud-hosted organizations

Name

The name to use for the resource.

Description

A description of the resource. If enabled, [Assist](/apps/guides/assist/) uses the **Description** to gain additional context about the resource. This setting has a max length of 600k characters.

Region qualifier

The dataset's location, if outside the US.

| Region | Location |
| --- | --- |
| **us** | United States |
| **eu** | Europe |
| **us-central1** | Iowa, USA |
| **us-east1** | South Carolina, USA |
| **us-east4** | Northern Virginia, USA |
| **us-east5** | Northern Virginia, USA |
| **us-west1** | Oregon, USA |
| **us-west2** | Los Angeles, USA |
| **us-west3** | Salt Lake City, USA |
| **us-west4** | Las Vegas, USA |
| **northamerica-northeast1** | Montreal, Canada |
| **northamerica-northeast2** | Toronto, Canada |
| **southamerica-east1** | São Paulo, Brazil |
| **southamerica-west1** | Santiago, Chile |
| **europe-central2** | Warsaw, Poland |
| **europe-north1** | Hamina, Finland |
| **europe-west1** | Belgium |
| **europe-west2** | London, UK |
| **europe-west3** | Frankfurt, Germany |
| **europe-west4** | Eemshaven, Netherlands |
| **europe-west6** | Zürich, Switzerland |
| **europe-west8** | Hamina, Finland |
| **europe-west9** | London, UK |
| **europe-southwest1** | Milan, Italy |
| **asia-east1** | Changhua County, Taiwan |
| **asia-east2** | Hong Kong |
| **asia-northeast1** | Tokyo, Japan |
| **asia-northeast2** | Osaka, Japan |
| **asia-northeast3** | Seoul, South Korea |
| **asia-south1** | Mumbai, India |
| **asia-south2** | Delhi, India |
| **asia-southeast1** | Jurong West, Singapore |
| **asia-southeast2** | Jakarta, Indonesia |
| **australia-southeast1** | Sydney, Australia |
| **australia-southeast2** | Melbourne, Australia |

Your [dataset location](https://cloud.google.com/bigquery/docs/locations) is required so Retool can fetch the dataset's [metadata](https://cloud.google.com/bigquery/docs/information-schema-intro) to power query autocomplete. Defaults to `region-us` if no value is provided.

Disable converting queries to prepared statements

Whether to disable SQL injection protection that allows dynamically generated SQL using JavaScript.

Show write GUI mode only

Whether to prevent users from writing raw SQL statements and only make changes using GUI mode queries.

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

Region qualifier

The dataset's location, if outside the US.

| Region | Location |
| --- | --- |
| **us** | United States |
| **eu** | Europe |
| **us-central1** | Iowa, USA |
| **us-east1** | South Carolina, USA |
| **us-east4** | Northern Virginia, USA |
| **us-east5** | Northern Virginia, USA |
| **us-west1** | Oregon, USA |
| **us-west2** | Los Angeles, USA |
| **us-west3** | Salt Lake City, USA |
| **us-west4** | Las Vegas, USA |
| **northamerica-northeast1** | Montreal, Canada |
| **northamerica-northeast2** | Toronto, Canada |
| **southamerica-east1** | São Paulo, Brazil |
| **southamerica-west1** | Santiago, Chile |
| **europe-central2** | Warsaw, Poland |
| **europe-north1** | Hamina, Finland |
| **europe-west1** | Belgium |
| **europe-west2** | London, UK |
| **europe-west3** | Frankfurt, Germany |
| **europe-west4** | Eemshaven, Netherlands |
| **europe-west6** | Zürich, Switzerland |
| **europe-west8** | Hamina, Finland |
| **europe-west9** | London, UK |
| **europe-southwest1** | Milan, Italy |
| **asia-east1** | Changhua County, Taiwan |
| **asia-east2** | Hong Kong |
| **asia-northeast1** | Tokyo, Japan |
| **asia-northeast2** | Osaka, Japan |
| **asia-northeast3** | Seoul, South Korea |
| **asia-south1** | Mumbai, India |
| **asia-south2** | Delhi, India |
| **asia-southeast1** | Jurong West, Singapore |
| **asia-southeast2** | Jakarta, Indonesia |
| **australia-southeast1** | Sydney, Australia |
| **australia-southeast2** | Melbourne, Australia |

Your [dataset location](https://cloud.google.com/bigquery/docs/locations) is required so Retool can fetch the dataset's [metadata](https://cloud.google.com/bigquery/docs/information-schema-intro) to power query autocomplete. Defaults to `region-us` if no value is provided.

Disable converting queries to prepared statements

Whether to disable SQL injection protection that allows dynamically generated SQL using JavaScript.

Show write GUI mode only

Whether to prevent users from writing raw SQL statements and only make changes using GUI mode queries.

### Authentication

The BigQuery integration supports the following authentication methods. Depending on which authentication method you use, you may need to make changes to your BigQuery configuration.

### Cloud-hosted organizations

Google service account

Authenticate with a service account tied to a Google Cloud project. This method allows users to give Retool access to certain APIs or data with the service account's email address.

Retool recommends using service account authentication when you need to share credentials across users but limit Retool's access to a subset of data. This authentication flow restricts Retool's access to APIs or data shared with the service account email address only.

Refer to Google's [service account documentation](https://cloud.google.com/iam/docs/service-account-overview) to learn more.

Scopes

Scopes govern what permissions Retool has once you connect your account authenticates. For some integrations, Retool automatically populates a set of recommended scopes to make full use of the integration. In some cases, you may need to specify the scopes for Retool to use.

You must ensure the key is granted access to the BigQuery Data Viewer and BigQuery User [roles](https://cloud.google.com/bigquery/docs/access-control). Refer to the [Google developer documentation](https://cloud.google.com/iam/docs/service-account-overview) for details on creating a service account key.

Custom OAuth 2.0 client credentials

Authentication is performed using a custom OAuth 2.0 client app. You must create this client and then provide its credentials. Once configured, your users are redirected to to sign in and authorize Retool to access data.

OAuth apps typically require the following values during creation:

-   **OAuth callback URL**: The URL to which users are redirected once they have successfully signed in.
-   **Scopes** : The permissions granted to Retool. Each scope defines a specific set of permissions (e.g., `messages:read` to read messages `users:write` to create new users). You must ensure that any scopes defined in your OAuth app matches the scopes you specify when configuring the resource.

Once you've created an OAuth app you can obtain its credentials, such as the **Client ID** and **Client secret**. You then provide these to configure Retool for OAuth authentication.

Refer to the documentation for detailed instructions on creating an OAuth app.

Scopes

Scopes govern what permissions Retool has once you connect your account authenticates. For some integrations, Retool automatically populates a set of recommended scopes to make full use of the integration. In some cases, you may need to specify the scopes for Retool to use.

Client ID

The client ID with which to authenticate.

Client secret

The client secret with which to authenticate.

Project ID

The project ID with which to authenticate.

### Self-hosted organizations

Google service account

Authenticate with a service account tied to a Google Cloud project. This method allows users to give Retool access to certain APIs or data with the service account's email address.

Retool recommends using service account authentication when you need to share credentials across users but limit Retool's access to a subset of data. This authentication flow restricts Retool's access to APIs or data shared with the service account email address only.

Refer to Google's [service account documentation](https://cloud.google.com/iam/docs/service-account-overview) to learn more.

Scopes

Scopes govern what permissions Retool has once you connect your account authenticates. For some integrations, Retool automatically populates a set of recommended scopes to make full use of the integration. In some cases, you may need to specify the scopes for Retool to use.

You must ensure the key is granted access to the BigQuery Data Viewer and BigQuery User [roles](https://cloud.google.com/bigquery/docs/access-control). Refer to the [Google developer documentation](https://cloud.google.com/iam/docs/service-account-overview) for details on creating a service account key.

Custom OAuth 2.0 client credentials

Authentication is performed using a custom OAuth 2.0 client app. You must create this client and then provide its credentials. Once configured, your users are redirected to BigQuery to sign in and authorize Retool to access data.

OAuth apps typically require the following values during creation:

-   **OAuth callback URL**: The URL to which users are redirected once they have successfully signed in.
-   **Scopes** : The permissions granted to Retool. Each scope defines a specific set of permissions (e.g., `messages:read` to read messages `users:write` to create new users). You must ensure that any scopes defined in your OAuth app matches the scopes you specify when configuring the resource.

Once you've created an OAuth app you can obtain its credentials, such as the **Client ID** and **Client secret**. You then provide these to configure Retool for OAuth authentication.

Refer to the [BigQuery documentation](https://docs.retool.com/data-sources/guides/authentication/google-oauth) for detailed instructions on creating an OAuth app.

Scopes

Scopes govern what permissions Retool has once you connect your account authenticates. For some integrations, Retool automatically populates a set of recommended scopes to make full use of the integration. In some cases, you may need to specify the scopes for Retool to use.

Client ID

The client ID with which to authenticate.

Client secret

The client secret with which to authenticate.

Project ID

The project ID with which to authenticate.

## Test the connection

Click **Test Connection** to verify that Retool can successfully connect to the data source. If the test fails, check the resource settings and try again.

Testing a connection only checks whether Retool can successfully connect to the resource. It cannot check whether the provided credentials have sufficient privileges or can perform every supported action.

## Save the resource

Click **Create resource** to complete the setup. You can then click either **Create app** to immediately start building a Retool app or **Back to resources** to return to the list of resources.

## Next steps

Your BigQuery resource is now ready to use. Check out related [queries and code](/queries/) documentation to learn how to interact with BigQuery data.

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