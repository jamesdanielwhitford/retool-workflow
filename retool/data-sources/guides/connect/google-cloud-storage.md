# Connect to Google Cloud Storage

Learn how to connect Google Cloud Storage to Retool.

You can use the Google Cloud Storage integration to create a resource and make it available in Retool. Once complete, your users can write queries that interact with Google Cloud Storage data.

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

Google Cloud Storage settings and authentication

You must have sufficient access and familiarity with your Google Cloud Storage data source so you can provide:

-   Required connection settings (e.g., URL and server variables).
-   Authentication credentials (e.g., API keys).

In some cases, you may need to make changes to your Google Cloud Storage configuration, such as generating authentication credentials or allowing access through a firewall. Refer to the [configuration](#configuration) and authentication sections to learn more.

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

Google Cloud Storage settings and authentication

You must have sufficient access and familiarity with your Google Cloud Storage data source so you can provide:

-   Required connection settings (e.g., URL and server variables).
-   Authentication credentials (e.g., API keys).

In some cases, you may need to make changes to your Google Cloud Storage configuration, such as generating authentication credentials or allowing access through a firewall. Refer to the [configuration](#configuration) and authentication sections to learn more.

Google service account

Authenticate with a service account tied to a Google Cloud project. This method allows users to give Retool access to certain APIs or data with the service account's email address.

Retool recommends using service account authentication when you need to share credentials across users but limit Retool's access to a subset of data. This authentication flow restricts Retool's access to APIs or data shared with the service account email address only.

Refer to Google's [service account documentation](https://cloud.google.com/iam/docs/service-account-overview) to learn more.

Before you create a resource, you must configure [CORS](https://en.wikipedia.org/wiki/Cross-origin_resource_sharing) to allow Retool access to write or modify data. The CORS configuration depends on your use case.

### Cloud-hosted

Example CORS configuration

```
[  {    "origin": ["https://<your-domain>.retool.com"], // FQDN of your Retool deployment.    "responseHeader": ["Content-Type", "x-goog-acl"],    "method": ["GET", "HEAD", "POST", "PUT", "DELETE"],    "maxAgeSeconds": 3600  }]
```

### Self-hosted

Example CORS configuration

```
[  {    "origin": ["https://retool.example.com"], // FQDN of your self-hosted Retool deployment.    "responseHeader": ["Content-Type", "x-goog-acl"],    "method": ["GET", "HEAD", "POST", "PUT", "DELETE"],    "maxAgeSeconds": 3600  }]
```

## Configure the resource

Sign in to your Retool organization and navigate to the **Resources** tab. Click **Create new > Resource**, then select **Google Cloud Storage**.

### Configuration

Specify the name, location, and description to use for your Google Cloud Storage resource. Retool displays the resource name and type in query editors to help users identify them.

Provide the following configuration settings to create the resource. Depending on how your data source is configured, you may also need to provide optional settings for Retool to connect.

### Cloud-hosted organizations

Name

The name to use for the resource.

Description

A description of the resource. If enabled, [Assist](/apps/guides/assist/) uses the **Description** to gain additional context about the resource. This setting has a max length of 600k characters.

Connector version

The _connector_ refers to the method with which Retool connects to and performs requests. Retool may release new connector versions to support new features and functionality in . It's recommended you use the most recent connector version unless you have a specific use case that requires an earlier version.

Where possible, new connection versions are backwards-compatible. Available connector versions and notable changes are listed below.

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

Connector version

The _connector_ refers to the method with which Retool connects to and performs requests. Retool may release new connector versions to support new features and functionality in . It's recommended you use the most recent connector version unless you have a specific use case that requires an earlier version.

Where possible, new connection versions are backwards-compatible. Available connector versions and notable changes are listed below.

Bucket name

The bucket to use for the resource.

### Authentication

The Google Cloud Storage integration supports the following authentication methods. Depending on which authentication method you use, you may need to make changes to your Google Cloud Storage configuration.

### Cloud-hosted organizations

Google service account

Authenticate with a service account tied to a Google Cloud project. This method allows users to give Retool access to certain APIs or data with the service account's email address.

Retool recommends using service account authentication when you need to share credentials across users but limit Retool's access to a subset of data. This authentication flow restricts Retool's access to APIs or data shared with the service account email address only.

Refer to Google's [service account documentation](https://cloud.google.com/iam/docs/service-account-overview) to learn more.

### Self-hosted organizations

Google service account

Authenticate with a service account tied to a Google Cloud project. This method allows users to give Retool access to certain APIs or data with the service account's email address.

Retool recommends using service account authentication when you need to share credentials across users but limit Retool's access to a subset of data. This authentication flow restricts Retool's access to APIs or data shared with the service account email address only.

Refer to Google's [service account documentation](https://cloud.google.com/iam/docs/service-account-overview) to learn more.

## Test the connection

Click **Test Connection** to verify that Retool can successfully connect to the data source. If the test fails, check the resource settings and try again.

Testing a connection only checks whether Retool can successfully connect to the resource. It cannot check whether the provided credentials have sufficient privileges or can perform every supported action.

## Save the resource

Click **Create resource** to complete the setup. You can then click either **Create app** to immediately start building a Retool app or **Back to resources** to return to the list of resources.

## Next steps

Your Google Cloud Storage resource is now ready to use. Check out related [queries and code](/queries/) documentation to learn how to interact with Google Cloud Storage data.