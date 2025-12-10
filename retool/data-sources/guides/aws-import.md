# Import resources from AWS

Learn how to import resources using your AWS IAM credentials.

You can import AWS resources into Retool to autogenerate their configurations. This includes:

-   Amazon S3
-   PostgreSQL
-   MySQL
-   Microsoft SQL

After importing, you complete the configuration form and create the resource in Retool.

## Requirements

To import resources from AWS, you need:

-   IAM credentials (an AWS IAM access key and secret) that support listing S3 buckets and Amazon Relational Database Service (RDS) resources.
-   An IAM policy that's attached to a user or group within AWS with proper access.

See [Creating IAM policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_create.html) and [Add or remove identity permissions](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage-attach-detach.html#add-policies-console) for details on obtaining this information.

When you create the IAM policy, make sure it includes the `rds:DescribeDBInstances` and `s3:ListAllMyBuckets` actions.

```
{  "Version": "2012-10-17",  "Statement": [    {      "Sid": "VisualEditor0",      "Effect": "Allow",      "Action": ["rds:DescribeDBInstances", "s3:ListAllMyBuckets"],      "Resource": "*"    }  ]}
```

## 1\. Add IAM credentials

The first time you import an AWS resource, you're prompted for AWS credentials. After adding your credentials, you don't need to enter them again to import other resources.

1.  Navigate to the [Resources page](https://login.retool.com/auth/login?source=docs&redirectOnLogin=resources).
2.  Click **Create new** > **From AWS**.
3.  Enter your AWS IAM access key and your AWS IAM secret.
4.  Click **Set up**.

## 2\. Select the resource to import

After adding your AWS credentials, select the resource to import.

1.  Select the resource type.
2.  Select the **AWS Region** and the **S3 Bucket** or **Database** to import.
3.  Click **Import**.

![Selecting import details](https://docs.retool.comhttps://docs.retool.com/assets/images/9aea9e1b12ad204e00aaa863b0a74fe5-1800-d80eb1f303bee4d313b19a67547c8e6c.jpg)

## 3\. Create the resource

After importing the settings, Retool opens the resource configuration page with values populated by the import. Retool has resource-specific [connection guides](/data-sources/) if you need guidance on completing the configuration. After verifying the settings are correct, click **Create resource**. You can now query this resource from your apps.

## Use autofill to update resources

There is an **Autofill using** > **AWS** feature on resource configuration pages you can use to update the **AWS Region**, **S3 Bucket**, and **Database** fields. You can also use this option when creating a resource if you know the resource type you want to use ahead of time.

## Manage IAM credentials

You can manage IAM credentials on the [Settings](https://login.retool.com/auth/login?source=docs&redirectOnLogin=settings) page. Select **IAM credentials** in the sidebar, and then update or delete credentials as needed.