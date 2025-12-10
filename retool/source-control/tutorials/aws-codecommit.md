# Configure Source Control with AWS CodeCommit

Learn how to set up Source Control with AWS CodeCommit.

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

## Setup instructions

### Disable git syncing

If you've enabled [Git Syncing](/source-control/), disable it:

-   In your `docker.env` file, set `DISABLE_GIT_SYNCING=true` and `VERSION_CONTROL_LOCKED=false`.
-   In the **Settings** > **Advanced** tab in Retool, remove the repository URL and branch name from your Git Syncing configuration.

### 1\. Create a new IAM Role in your AWS account

Enter a name for the user and check the **Access key - Programmatic access** setting.

![Create AWS IAM Role](https://docs.retool.comhttps://docs.retool.com/assets/images/7a014d9e-23a9-45f5-a103-c51a6e401411-35cabc70d95bd7e3c81f2125a0e76209.png)

Next, select **Attach existing policies directly**, search for "codecommit", and select the **AWSCodeCommitFullAccess** policy name. This is the only permission required for this new user.

![IAM Role - Access Key](https://docs.retool.comhttps://docs.retool.com/assets/images/44984993-f171-4407-86ef-111bd2524c3c-364d3a3a2e009f8516a48ed873c7e6f4.png)

Save the **Access key ID** and **Secret access key** in a secure location locally. You'll use these as environment variables in step 3.

![Save access key ID and secret access key](https://docs.retool.comhttps://docs.retool.com/assets/images/7ae1bbf8-859d-4de3-9580-8fdf7c12574e-5be0e7a8c3804d8015e2ffb7aa43cbb2.png)

Go to the newly created user on your IAM console. Select the **Security credentials** tab, scroll to **HTTPS Git Credentials for AWS CodeCommit**, and click **Generate Credentials**. Download and save these credentials in a secure location. You'll use these HTTPS credentials as environment variables in step 3.

![Generate HTTPS Git credentials](https://docs.retool.comhttps://docs.retool.com/assets/images/71b25b90-217c-4381-ada8-902c364b880d-90c453d59d60d9549cdba5bc2ebe2783.png)

### 2\. Create a new CodeCommit repository

Go to CodeCommit on your AWS console and create a new repository for Retool syncing. You can select any region of your preference.

Add a `README.md` file to this repository. The repository needs to contain at least one file to sync.

### 3\. Configure AWS CodeCommit repository settings

### Retool Cloud and Self-hosted Retool v3.18 and later

Go to the [Source Control settings](https://login.retool.com/auth/login?source=docs&redirectOnLogin=settings/source-control), and select **Set up AWS CodeCommit**. Enter the following settings.

| **Setting** | **Description** | **Example** |
| --- | --- | --- |
| AWS CodeCommit Repository | The name of the CodeCommit repository. | retool-apps |
| AWS CodeCommit Branch | The default branch for your CodeCommit repository. | main |
| AWS Region | The region of the CodeCommit repository. | us-east-1 |
| Access Key Id | The **Access key ID** you generated in step 1. | AKIAWS3BACWHP6QW6VB2 |
| Secret Access Key | The **Secret access key** you generated in step 1. | loDJlwRetoolTYXOFbO |
| HTTPS Username | The HTTPS username you generated in step 1. | retool-https-username |
| HTTPS Password | The HTTPS password you generated in step 1. | retool-https-password |

![Configure AWS CodeCommit settings on Retool](https://docs.retool.comhttps://docs.retool.com/assets/images/0fad44633471a303de1d319e77bcb587-1800-f0ad823e7a5dd7f7ab84f00f830d61c8.jpg)

### Self-hosted Retool v.2.102 and later

Set the following [environment variables](/self-hosted/reference/environment-variables/#source-control) on your Retool instance on the `api` and `jobs-runner` containers.

| **Variable name** | **Description** | **Example value** |
| --- | --- | --- |
| CODE\_COMMIT\_AWS\_ACCESS\_KEY\_ID | The **Access key ID** you generated in step 1. | AKIAWS3BACWHP6QW6VB2 |
| CODE\_COMMIT\_AWS\_SECRET\_ACCESS\_KEY | The **Secret access key** you generated in step 1. | loDJlwRetoolTYXOFbO |
| CODE\_COMMIT\_AWS\_DEFAULT\_REGION | The region of the CodeCommit repository. | us-east-1 |
| CODE\_COMMIT\_REPOSITORY\_NAME | The name of the CodeCommit repository. | retool-apps |
| CODE\_COMMIT\_MAIN\_BRANCH | The default branch for your CodeCommit repository. | main |
| CODE\_COMMIT\_HTTPS\_USERNAME | The HTTPS username you generated in step 1. | retool-https-username |
| CODE\_COMMIT\_HTTPS\_PASSWORD | The HTTPS password you generated in step 1. | retool-https-password |

If you use your own [SSL certificates](/self-hosted/guides/certificates), set the `SSL_CERT_FILE` and `NODE_EXTRA_CA_CERTS` environment variables on the `jobs-runner` and `api` containers to the path to your SSL certificate.

### 4\. Verify your settings

After you set up your environment variables, visit the **Settings** > **Source Control** on your Retool instance.

If your environment is correctly configured, the page will show a **Deployment Dashboard**. Click **Test connection** under the **AWS CodeCommit** section to test your connection and confirm the sync works as expected.

![Deployment Dashboard](https://docs.retool.comhttps://docs.retool.com/assets/images/bda325f3-8f07-4947-94ff-688372286ef1-38d85ba833bd8fcd06034690119c55ad.png)

If you don't see the Deployment Dashboard and your AWS CodeCommit commits, go back to step 3 and confirm your environment variables are correctly set.

You are now ready to use source control with AWS CodeCommit. Read the [source control getting started guide](/source-control/) to learn more about source control workflows.