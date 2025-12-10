# Configure Source Control with Bitbucket

Learn how to set up Source Control with Bitbucket.

| Source Control Availability |
| --- |
| Cloud | Generally Available | 
-   enterprise

 |
| Self-hosted Edge 3.33 or later | Generally Available | 

-   enterprise

 |
| Self-hosted Stable 3.33 or later | Generally Available | 

-   enterprise

 |

You can use Source Control with [Bitbucket Cloud](https://bitbucket.org) to manage changes with pull requests.

Source Control does not currently support self-hosted [Bitbucket Data Center](https://www.atlassian.com/software/bitbucket/enterprise/data-center) instances.

## Setup instructions

-   In your `docker.env` file, set `DISABLE_GIT_SYNCING=true` and `VERSION_CONTROL_LOCKED=false`.
-   In the **Settings** > **Advanced** tab in Retool, remove the repository URL and branch name from your Git Syncing configuration.

### Prerequisites

This guide requires access to a Bitbucket account with permissions to create workspaces and repositories.

### 1\. Create a new Bitbucket workspace and repository

1.  [Create a Bitbucket workspace](https://support.atlassian.com/bitbucket-cloud/docs/create-your-workspace/) for your Retool repository.
2.  [Create a Git repository in Bitbucket](https://support.atlassian.com/bitbucket-cloud/docs/create-a-git-repository/) for your Retool apps.

![Create a new Bitbucket repository](https://docs.retool.comhttps://docs.retool.com/assets/images/81225353-96ab-49de-b450-9d7ecdc14383-54eaec1c4c7ceeb45022707d765ffed8.png)

### 2\. Create an access token for the repository

1.  [Create a Bitbucket access token for the repository](https://support.atlassian.com/bitbucket-cloud/docs/create-a-repository-access-token/).
2.  Under **Scopes** > **Repositories**, select **Read**, **Write**, **Admin**, and **Delete**. This gives the access token the ability to access and modify the repository containing your Retool apps.

### 3\. Configure Bitbucket repository settings

### Retool Cloud and Self-hosted Retool v3.18 and later

Go to the [Source Control settings](https://login.retool.com/auth/login?source=docs&redirectOnLogin=settings/source-control), and select **Set up Bitbucket**. Enter the following settings.

| **Setting** | **Description** | **Example** |
| --- | --- | --- |
| Bitbucket Workspace | The name of the workspace you created for the Retool repository. This variable is case-sensitive. | `retool-workspace` |
| Bitbucket Repository | The repo name in step 2. | `retool-apps` |
| Bitbucket Branch | Retool automatically tracks changes to this branch | `main` |
| Bitbucket URL | The domain used to access your self-hosted Bitbucket instance. | `https://bitbucket.org/` |
| Bitbucket Enterprise API URL | The REST API route for your self-hosted Bitbucket instance. Defaults to `https://api.bitbucket.org/2.0`. | `https://api.bitbucket.org/2.0` |
| Bitbucket Access Token | The access token you created. | `loDJlwRetoolTYXOFbO` |

![Configure Bitbucket settings on Retool](https://docs.retool.comhttps://docs.retool.com/assets/images/bitbucket-configuration-225bb3e6cc0c395ab4d0c708f012c44e.png)

### Self-hosted Retool v.2.105 and later

Set the following [environment variables](/self-hosted/reference/environment-variables/#source-control) on your Retool instance on the `api` and `jobs-runner` containers.

| **Variable** | **Description** | **Example** |
| --- | --- | --- |
| `BITBUCKET_TOKEN` | The access token you generated in [step 2](#2-create-an-access-token-for-the-repository). | loDJlwRetoolTYXOFbO |
| `BITBUCKET_WORKSPACE` | The workspace name in step 2. This variable is case-sensitive. | retool-space |
| `BITBUCKET_REPO` | The repo name in step 2 | retool-apps |
| `BITBUCKET_MAIN_BRANCH` | Retool automatically tracks changes to this branch | main |

If you use your own [SSL certificates](/self-hosted/guides/certificates), set the `SSL_CERT_FILE` and `NODE_EXTRA_CA_CERTS` environment variables on the `jobs-runner` and `api` containers to the path to your SSL certificate.

### 4\. Test your configuration

After you set up your environment variables, if you’re an admin on your Retool instance, you can visit **Settings** > **Source Control**.

If your Bitbucket environment is correctly configured, the page will show your Bitbucket commits in the **Deployment Dashboard** section. You can also click the **Test connection** button, which sends a request to test the connection.

![Deployment dashboard and test connection example](https://docs.retool.comhttps://docs.retool.com/assets/images/ad2f1be9-27c1-495c-91ca-db2d0da642c1-5d85f94c41148374881e7d5bcab650bc.png)

If you don't see the **Deployment Dashboard** and your Bitbucket commits on **Settings** > **Source Control**, check that your environment variables are correctly configured.

## What's next?

You are now ready to use source control. Learn how to create branches, pull requests, merging changes, and use other source control features in the [getting started guide](/source-control/).