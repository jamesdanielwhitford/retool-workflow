# Salesforce query tutorial

Learn how to read and write data to Salesforce.

After setting up a [Salesforce integration](/data-sources/guides/connect/salesforce) with Retool, your Salesforce resource is available to use in the query editor. You can then configure a query using the Salesforce Object Query Language (SOQL) or other query types to retrieve and modify data from Salesforce.

## Query types

Under **Query types**, choose the method to use to query Salesforce. **SOQL queries** are often used to read data, and **CRUD action** and **Bulk load** are often used to write data.

### SOQL queries

Select **SOQL query** to construct queries using [Salesforce Object Query Language (SOQL) syntax](https://developer.salesforce.com/docs/atlas.en-us.soql_sosl.meta/soql_sosl/sforce_api_calls_soql.htm).

For example, the following query retrieves opportunities marked "Closed Won" within the last month.

```
SELECT Id, NameFROM OpportunityWHERE StageName = 'Closed Won' and CloseDate >= {{ moment().format('YYYY-MM-01') }}
```

### CRUD action

The **CRUD Action** query type supports **Retrieve**, **Create**, **Update**, **Delete**, and **Upsert** operations. It accepts a **Resource type** and **Resource ID**. See the [Salesforce Object Reference](https://developer.salesforce.com/docs/atlas.en-us.object_reference.meta/object_reference/sforce_api_objects_list.htm) for a list of standard objects.

### Bulk load

Using the **Bulk load** query type, Retool supports Bulk Insert, Bulk Update, Bulk Upsert, and Bulk Delete operations.

For example, the following query inserts Account objects.

![Example query using bulk inserts](https://docs.retool.comhttps://docs.retool.com/assets/images/7230ba57b9da186c3d1c8130a92f49c1-1800-2fb37b21c27bec67d6513abbe586c66b.jpg)

The following query updates Account objects. The `extIdField` option specifies the external ID field name.

![Example query using bulk updates](https://docs.retool.comhttps://docs.retool.com/assets/images/45a1af04a8f16435543600a8f9b06d98-1800-471312a4e71de9268074a5165eb2e43b.jpg)

## Troubleshoot access tokens

If you see an `expired access/refresh token` error when running Salesforce queries, you may need to change a setting in Salesforce to allow Retool to generate valid access and refresh tokens.

-   If you have **Enforce IP restrictions** set in your **IP Relaxation** settings, consider editing your policy to **Refresh token is valid until revoked**.
-   Ensure you only enable the **Connect to a sandbox organization** resource setting if you are connecting to a developer sandbox organization.
-   Ensure the **Timeout value** in your [organization-wide settings](https://help.salesforce.com/s/articleView?id=sf.connected_app_manage_session_policies.htm&type=5) is not too low.