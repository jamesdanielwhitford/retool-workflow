# Configure SSL connections for data sources

Learn how to connect to your resources using SSL/TLS encryption.

Retool supports SSL and TLS connections to database resources as long as the database server is configured to support it.

The following resource types have options for SSL/TLS encryption in their configuration settings:

-   [AlloyDB](/data-sources/guides/connect/alloydb)
-   [Cassandra](/data-sources/guides/connect/cassandra)
-   [CouchDB](/data-sources/guides/connect/couchdb)
-   [ElasticSearch](/data-sources/guides/connect/elasticsearch)
-   [GraphQL](/data-sources/guides/connect/graphql)
-   [gRPC](/data-sources/guides/connect/grpc)
-   [Microsoft SQL](/data-sources/guides/connect/microsoft-sql-server)
-   [MongoDB](/data-sources/guides/connect/mongodb)
-   [MySQL](/data-sources/guides/connect/mysql)
-   [Postgres](/data-sources/guides/connect/postgresql)
-   [Redshift](/data-sources/guides/connect/amazon-redshift)
-   [Redis](/data-sources/guides/connect/redis)
-   [REST API](/data-sources/guides/connect/rest)
-   [RethinkDB](/data-sources/guides/connect/rethinkdb)

## Connect using SSL/TLS

To connect with SSL, on the **Create resource** or **Edit resource** form, select the **Use SSL/TLS** checkbox. Depending on the resource, additional fields are shown once the checkbox is clicked. The standard options are **CA Certificate**, **Client Key**, **Client Certifcate**, and **Verification mode**.

![SSL/TLS Options](https://docs.retool.comhttps://docs.retool.com/assets/images/adb50e53-7211-4c1b-9b66-41841289fa60-86cd819b7a56d99ac1416bc59e29d4d3.png)

For **API Resources**, specify an **HTTPS** base URL before clicking the **Use self-signed certificates** checkbox to add TLS options.

![API resource TLS options](https://docs.retool.comhttps://docs.retool.com/assets/images/c185bb73-6bb7-4fdd-8322-bdcfae0f2cdb-24614871b35a1c3e6b080e4fc8da1ebc.png)

**CA Certificate** is a certificate signed by a trusted, third-party certificate authority (CA). The client, which is Retool in this case, uses the certificate to verify that they are talking to the correct server. **Client Key** and **Client Certificate** are additional fields that identify the client to the server.

### Verification modes

The following table lists the available **Verification mode** options:

| Verification mode | `psql` equivalent | Description |
| --- | --- | --- |
| **Full verification** | `verify-full` | Verifies the server host matches the name stored in the server certificate and checks the CA certificate. |
| **Verify CA Certificate** | `verify-ca` | Verifies the server by checking the certificate chain up to the root certificate stored on the client. |
| **Skip CA Certificate verification** | `require` | Establishes an encrypted connection without CA certificate verification. |

Retool uses Node drivers to power our resources, and occasionally, the drivers are limited in their functionality. As a result, not all resources support all modes. For example, MySQL only supports **Verify CA Certificate** and **Skip CA Certificate verification**.