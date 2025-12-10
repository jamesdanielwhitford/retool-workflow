# Migrate from Cloud to Self-hosted

Learn how to migrate to a Self-hosted deployment from Retool Cloud.

This guide outlines the steps required to copy your apps and configuration from your Cloud to self-hosted deployment. Before you begin, review the [pricing](https://retool.com/pricing) page to confirm your self-hosted plan supports the features you need. Self-hosted plans have a different set of supported features and may have a [different billing structure](/support/billing-usage) than Cloud plans.

## Requirements

To perform this migration, you need:

-   A working Cloud instance of Retool.
-   A working Self-hosted instance of Retool. To deploy a self-hosted instance of Retool, obtain a license key from your Retool account manager, or using our [Self-hosted Portal](https://my.retool.com/). Follow the [deployment guides](/self-hosted/tutorials) for additional instructions.
-   [Admin permissions](/permissions/guides/configure-permission-groups#default-permission-groups) on both instances.

To use [Retool Workflows](/workflows/) or [Retool Database](/data-sources/quickstarts/retool-database), ensure that you configure your self-hosted deployment to support [Retool Workflows](/self-hosted/tutorials) and/or [Retool Database](/self-hosted/guides/retool-database).

Before migrating, [upgrade your self-hosted instance](/self-hosted/concepts/update-deployment) to the most recent version of Retool. Self-hosted releases are typically two weeks behind Cloud releases, so your self-hosted instance may be missing features already on your Cloud instance. Typically this does not cause any issues, but you may need to make minor modifications to your applications on the self-hosted instance.

If your plan includes Source Control, follow the instructions for migrating [with Source Control](#with-source-control). Otherwise, follow the instructions for migrating [without Source Control](#without-source-control).

## With Source Control

If you use [Source Control in Retool](/source-control/), use the following steps to synchronize apps, resources, and workflows between your Cloud and self-hosted instances. Source Control is available on the [Enterprise plan](https://retool.com/pricing). Reach out to your Retool account manager for more information.

### 1\. Configure Source Control

Ensure you have configured Source Control on your Cloud instance and that you can access its repository. Next, set up [source control](/source-control/) on your self-hosted instance. Use the same provider and repository as your Cloud instance.

### 2\. Migrate resources

If your Cloud instance uses [config vars](/org-users/guides/configuration/config-vars) to set credentials, manually copy these config vars to your self-hosted instance. Next, migrate your resources:

-   In your Cloud instance, [protect all resources](/source-control/guides/protect/resources). Make sure you merge the resources into the `main` branch.
-   In your self-hosted instance, from the [source control deployment dashboard](/source-control/guides/manage-deployment#view-source-control-deployments), [deploy the latest version](/source-control/guides/manage-deployment#full-and-partial-deployments) of the repository.

Confirm that you can see your resources in the self-hosted instance.

Self-hosted instances can use [environment variables](/self-hosted/guides/secrets/environment-variables#1-define-the-retool_exposed_db_password-variable) or secrets managers, such as [AWS Secrets Manager](/self-hosted/guides/secrets/aws) and [HashiCorp Vault](/self-hosted/guides/secrets/hashicorp-vault), to store sensitive credentials. Consider storing credentials, such as database passwords and API keys, using one of these methods.

All plans support environment variables. The Enterprise plan supports integrations with secrets managers.

### 3\. Retool Database

To migrate Retool Database from your Cloud instance to self-hosted, manually export and import your tables. You can [export a CSV](/data-sources/quickstarts/retool-database#export-data-as-a-csv) for each table on your Cloud instance, and [import each CSV](/data-sources/quickstarts/retool-database#import-csv) into your self-hosted database.

### 4\. Copy Query Library queries

Queries in the [Query Library](/queries/concepts/query-library) are not synchronized with Source Control. In your self-hosted instance, manually recreate any shared queries used in your Cloud instance.

### 5\. Migrate apps and workflows

To migrate apps and workflows:

-   In your Cloud instance, [protect all apps and workflows](/source-control/). Make sure you merge the apps and workflows into the main branch.
-   In your self-hosted instance, from the [source control deployment dashboard](/source-control/guides/manage-deployment#view-source-control-deployments), [deploy the latest version](/source-control/guides/manage-deployment#full-and-partial-deployments) of the repository.

Workflow [webhook URLs](/workflows/guides/webhooks) change during the migration, so make sure to update any webhooks you reference elsewhere in your stack.

### 6\. Test apps and workflows

On your self-hosted instance, test the most critical apps and workflows.

## Without Source Control

If you don't use Source Control, use the following steps to copy your apps and workflows to your self-hosted instance.

### 1\. Recreate resources

Cloud resources may use [config vars](/org-users/guides/configuration/config-vars) to set credentials, such as passwords or API keys. First, manually migrate config vars to the self-hosted instance.

Next, recreate all resources in your self-hosted instance. Ensure both instances use the same resource names. If your resource names differ, imported apps and workflows will not work properly.

Self-hosted instances can use [environment variables](/self-hosted/guides/secrets/environment-variables#1-define-the-retool_exposed_db_password-variable), or secrets managers such as [AWS Secrets Manager](/self-hosted/guides/secrets/aws) and [HashiCorp Vault](/self-hosted/guides/secrets/hashicorp-vault), to store sensitive credentials. Consider moving credentials such as database passwords, or API keys, to one of these methods.

All plans support environment variables. The Enterprise plan supports integrations with secrets managers.

### 2\. Retool Database

To migrate Retool Database from your Cloud instance to self-hosted, manually export and import your tables. You can [export a CSV](/data-sources/quickstarts/retool-database#export-data-as-a-csv) for each table on your Cloud instance, and [import each CSV](/data-sources/quickstarts/retool-database#import-csv) into your self-hosted database.

### 3\. Copy Query Library queries

Queries in the [Query Library](/queries/concepts/query-library) are not synchronized with Source Control. In your self-hosted instance, manually recreate any shared queries used in your Cloud instance.

### 4\. Export apps and workflows

Workflow [webhook URLs](/workflows/guides/webhooks) change during the migration, so make sure to update any webhooks you reference elsewhere in your stack.

Next, [export your apps and workflows](/apps/guides/app-management/import-export) as JSON. Exports include any queries and configuration options in use, and you create individual exports for each app and workflow. To export an app or workflow, click the **•••** button to open the contextual menu, then select **Export and download**.

Now, import these into your self-hosted organization. To import an app or workflow, click **Create new** and select **From JSON**.

### 5\. Test apps and workflows

On your self-hosted instance, test the most critical apps and workflows.

## Update your organization settings

Update the self-hosted deployment to invite users and copy over settings.

### 1\. Invite users

After migrating apps and workflows, add your users to the new instance using [single-sign on](/sso/) (SSO) or email and password authentication. Retool strongly recommends using SSO to authenticate users. SSO is more secure than email and password authentication, and using an identity provider can simplify the process of managing your users.

All plans support SSO with Google. The Enterprise plan supports SSO using any SAML or OIDC identity provider.

#### Provision users

If you authenticate using SSO, and your identity provider supports JIT user provisioning, you can automatically migrate users by configuring SSO and JIT provisioning on the new instance. When a user signs in using SSO to the new instance, Retool automatically creates a new user account.

If you use email and password authentication, manually migrate users [by sending email invitations](/org-users/tutorials/manage#invite-users). You can bulk invite users by inserting a comma-separated list of email addresses. When a user signs up using the link in the email invite, Retool creates a new user account.

#### Migrate permission groups

You can migrate permission groups with role mapping or by manually recreating permission groups.

If you use role mapping with an OIDC or SAML-based identity provider, you can set up role mapping on the new instance to migrate groups. After configuring role mapping, your permission groups automatically migrate to the new instance.

If you do not use role mapping, recreate your [permission groups](/permissions/guides/configure-permission-groups) in your new instance and add your users to them.

### 2\. Copy settings

Copy [app themes](/apps/guides/presentation-styling/themes), [custom branding](/org-users/concepts/branding), and any [org-wide JavaScript](/queries/guides/javascript/custom) from your Cloud instance to your self-hosted instance. You must manually recreate themes in your self-hosted instance. Check the [Settings page](https://login.retool.com/auth/login?source=docs&redirectOnLogin=settings) for any other settings you need to migrate to the new instance, including **Beta** feature flags.

## 3\. Usage Analytics

To set up [usage analytics](/org-users/guides/monitoring/usage-analytics) on your self-hosted instance, reach out to your Retool account manager to obtain an access token. After you have a token, [follow the instructions](/org-users/guides/monitoring/usage-analytics#enable-usage-analytics-on-self-hosted-retool) to enable usage analytics.

## Downgrade plan

When you no longer need to use your Cloud organization, downgrade it to the Free plan. Navigate to the **Billing** settings and click **Downgrade**. Ensure you have migrated all your apps, resources, workflows, and database tables before doing this.