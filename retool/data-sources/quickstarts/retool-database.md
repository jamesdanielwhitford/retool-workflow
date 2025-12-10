# Retool Database quickstart

Learn about the fundamentals of Retool Database.

This guide serves as an introduction to [Retool Database](https://retool.com/products/database). It covers many of the concepts and terminology you would come across when working with data in Retool Database. After reading this page, you should have a good understanding of the fundamentals for Retool Database.

## Introduction

Retool Database is a fast, secure solution for saving and editing data to use in Retool apps. It combines a PostgreSQL database with a spreadsheet-like interface to manage your data. On Retool Cloud, the underlying database is managed by Retool. On [Self-hosted deployments](/self-hosted/guides/retool-database), you host your own PostgreSQL database.

## Features

With Retool Database, you can:

-   [Store tables of data](/data-sources/guides/retool-database/manage-fields) in a securely hosted PostgreSQL database that's only available as a resource within your Retool organization.
-   [Visually interact with data](/data-sources/guides/retool-database/manage-data) using a spreadsheet-like interface to edit, search, filter, and sort records.
-   Import or [export](/data-sources/guides/retool-database/export-data) data in CSV format.
-   [Build apps and write queries](/data-sources/quickstarts/resources) to interact with Retool Database like any other resource.
-   Make use of [multiple environments](/data-sources/guides/retool-database/multiple-environments), such as staging and production.
-   [Configure resource permissions](/permissions/guides) to control access to Retool Database within your organization.
-   [Capture form submissions](/forms/) for forms created in Retool.

Retool Database is available to all cloud-hosted organizations. Self-hosted organizations can follow the [configuration guide](/self-hosted/guides/retool-database) to configure Retool Database, backed by your own PostgreSQL database. Once configured, the Retool Database editor is available to use.

Retool Database for cloud-hosted organizations are connected to the internet and can be accessed using the provided [connection string](/data-sources/guides/retool-database/external-access#connection-strings). Retool's [security guide](https://docs.retool.com/page/security) provides detailed information about data storage and security for provisioned databases hosted by Retool. Within your Retool organization, you can control who has access by configuring [user permissions](/permissions/guides).

Retool Database is designed to be a convenient way to store data to use within or outside of Retool. It is not designed to be a highly-available, scalable database service, and you should use a separate managed database provider if your use case requires these guarantees.

## Usage and limits

Cloud-hosted organizations can store the equivalent of 5GB of PostgreSQL data, with unlimited tables and rows. The amount of storage space your data uses is dependent on how many records, fields, and tables you use, and the size of values. Retool customers on Team, Business, or Enterprise plans that exceed their storage limits can reach out to Retool to request a limit increase. Retool customers on Free plans would need to upgrade to a Team, Business, or Enterprise plan prior to requesting a storage limit increase.

## Data redundancy

Retool Database uses multiple levels of redundancy, which include daily backups of all data in a PostgreSQL cluster managed by our cloud provider. Retool retains each of these backups for 7 days. Retool recommends implementing a secondary backup process that stores and retains data for a longer period of time as an additional guardrail.

If you have any questions or would like to know more, [contact Retool Support](/support).

## Staging data

Any changes you make with data in Retool Database cannot be reverted. Retool recommends using [multiple environments](/org-users/guides/configuration/environments) with staging data to avoid accidental loss of data.