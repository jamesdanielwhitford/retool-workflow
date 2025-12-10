# Connect to MongoDB

Learn how to connect your MongoDB database to Retool.

You can use the MongoDB integration to create a resource and make it available in Retool. Once complete, your users can write queries that interact with MongoDB data.

## Requirements

The MongoDB integration requirements depend on whether you have a cloud-hosted or self-hosted Retool organization. You may also need to make MongoDB configuration changes before creating the resource.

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

MongoDB settings and authentication

You must have sufficient access and familiarity with your MongoDB data source so you can provide:

-   Required connection settings (e.g., URL and server variables).
-   Authentication credentials (e.g., API keys).

In some cases, you may need to make changes to your MongoDB configuration, such as generating authentication credentials or allowing access through a firewall. Refer to the [configuration](#configuration) and authentication sections to learn more.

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

MongoDB settings and authentication

You must have sufficient access and familiarity with your MongoDB data source so you can provide:

-   Required connection settings (e.g., URL and server variables).
-   Authentication credentials (e.g., API keys).

In some cases, you may need to make changes to your MongoDB configuration, such as generating authentication credentials or allowing access through a firewall. Refer to the [configuration](#configuration) and authentication sections to learn more.

## Configure the resource

Sign in to your Retool organization and navigate to the **Resources** tab. Click **Create new > Resource**, then select **MongoDB**.

### Configuration

Specify the name, location, and description to use for your MongoDB resource. Retool displays the resource name and type in query editors to help users identify them.

Provide the following configuration settings to create the resource. Depending on how your data source is configured, you may also need to provide optional settings for Retool to connect.

You can automatically populate resource configuration fields by providing a database connection string.

### Cloud-hosted organizations

Name

The name to use for the resource.

Description

A description of the resource. If enabled, [Assist](/apps/guides/assist/) uses the **Description** to gain additional context about the resource. This setting has a max length of 600k characters.

Host

The host server address.

Connector format

Whether to use the standard connection format or a [DNS seed list](https://docs.mongodb.com/manual/reference/connection-string/#dns-seed-list-connection-format).

Port

The host server connection port.

Only required when using the **Standard** connection format.

Database name

The name of the database to use.

API version

The API version with which to perform requests.

Connection options

Key-value pairs to configure the connection.

Disable converting queries to prepared statements

Whether to disable SQL injection protection that allows dynamically generated SQL using JavaScript.

Type

Whether to restrict access to read only or allow read and write operations.

Enable SSH tunnel

Whether to enable [SSH tunneling](/data-sources/guides/connections/ssh-tunnels).

Bastion host

The Bastion host.

Bastion port

The Bastion port.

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

Host

The host server address.

Connector format

Whether to use the standard connection format or a [DNS seed list](https://docs.mongodb.com/manual/reference/connection-string/#dns-seed-list-connection-format).

Port

The host server connection port.

Only required when using the **Standard** connection format.

Database name

The name of the database to use.

API version

The API version with which to perform requests.

Connection options

Key-value pairs to configure the connection.

Disable converting queries to prepared statements

Whether to disable SQL injection protection that allows dynamically generated SQL using JavaScript.

Type

Whether to restrict access to read only or allow read and write operations.

Enable SSH tunnel

Whether to enable [SSH tunneling](/data-sources/guides/connections/ssh-tunnels).

Bastion host

The Bastion host.

Bastion port

The Bastion port.

### Authentication

The MongoDB integration supports the following authentication methods. Depending on which authentication method you use, you may need to make changes to your MongoDB configuration.

### Cloud-hosted organizations

### Self-hosted organizations

Username and password

Authentication is performed with a username and password. You must be able to obtain and provide these credentials to create the resource.

### SSL/TLS validation

Retool strongly recommends enabling SSL/TLS certificate validation whenever it's available. This ensures the connection is secure and prevents attackers from using invalid server certificates to gain access to your data.

Some resources support or require SSL/TLS validation. If needed, provide the following information to configure SSL.

CA Cert

The CA certificate to use.

Client key

The client key.

Client cert

The client certificate.

Verification mode

The mode with which Retool performs SSL/TLS verification.

| Mode | Description |
| --- | --- |
| **Full verification** | Verifies the server host matches the name stored in the server certificate and checks the CA certificate. |
| **Verify CA certificate** | This verifies the server by checking the certificate chain up to the root certificate stored on the client. |
| **Skip CA certificate verification** Caution | This establishes an encrypted connection without CA certificate verification. This mode is not recommended as your server could be vulnerable. |

## Test the connection

Click **Test Connection** to verify that Retool can successfully connect to the data source. If the test fails, check the resource settings and try again.

Testing a connection only checks whether Retool can successfully connect to the resource. It cannot check whether the provided credentials have sufficient privileges or can perform every supported action.

## Save the resource

Click **Create resource** to complete the setup. You can then click either **Create app** to immediately start building a Retool app or **Back to resources** to return to the list of resources.

## Next steps

Your MongoDB resource is now ready to use. Check out related [queries and code](/queries/) documentation to learn how to interact with MongoDB data.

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