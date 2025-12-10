# Use Retool Database with multiple environments

Learn how to use Retool Database with multiple environments.

| Multiple Environments Availability |
| --- |
| Cloud | Generally Available | 
-   team
-   business
-   enterprise

 |
| Self-hosted Edge | Generally Available | 

-   team
-   business
-   enterprise

 |
| Self-hosted Stable | Generally Available | 

-   team
-   business
-   enterprise

 |

You can use Retool Database with [multiple environments](/org-users/guides/configuration/environments#configure-environment-resources) to develop apps and workflows using nonproduction data. You can then use schema migrations to sync table schema changes between environments.

The Retool Database resource is automatically configured for any additional environments in use by your organization. Each environment contains an isolated set of tables—modifications in one environment does not impact other environments.

## Select the environment

The Retool Database editor uses table data for the currently selected environment, which is _production_ by default. Use the **Environment** menu in the lower-left to select which environment data to use.

![Switch environments in the Retool Database editor.](https://docs.retool.comhttps://docs.retool.com/assets/images/LlEDdKR3-7889150250729f55ed013ecf18761830.png)

## Migrate table schema between environments

The **Retool Database** resource is automatically configured for all environments your organization uses. Using _schema migrations_, you can update Retool Database table schemas in one environment and copy these changes to another environment. This allows you to iterate on your database schema in testing environments and deploy updates to users on production apps only when changes are ready.

### Schema migration

You can create a schema migration after creating, updating, or removing any tables or fields in any environment. Click the **Environment** menu in the lower-left and select **Schema migration**.

The **History** view shows past migrations, including the executed SQL and whether the migration completed successfully. Click **New migration** to start creating a migration.

On the new migration modal, you can choose the source and destination environments using the dropdowns and view the schema differences between the two environments. For example, the following shows the addition of two fields: an integer field named `age` and a text field named `avatar_url`. Each are present in the staging environment and not in production.

![Schema migration with age and URL fields.](https://docs.retool.comhttps://docs.retool.com/assets/images/913874c6-776c-4114-850c-b9ef34df17ce-72fc915158ea2bc666ccd3be51e9069e.png)

You can click the checkboxes next to the modified tables or fields to exclude changes from the migration.

#### Preview and edit SQL

In the GUI view, the SQL a migration executes is generated automatically. To preview this SQL, click the **SQL** tab. You can edit this SQL to execute custom migrations, but you cannot return to the GUI view after making changes to the SQL. To return to the GUI view, click the **Undo SQL edits** button to reset the SQL changes.

![Schema migration SQL editor](https://docs.retool.comhttps://docs.retool.com/assets/images/3711031f-4f52-4a5e-9964-c359b36a7fad-a681927185cee0fa9c5797d4c293479e.png)

### Execute migrations

To run schema migrations, select the confirmation checkbox and click **Migrate**. On the **History** modal, your migration will display as **Running** and marked as **Completed** when it's finished. You can then navigate back to your destination environment to see the changes reflected on that database.

### Failed migrations

Migrations with errors show as **Failed** in the **History** modal. When a migration fails, none of its changes apply to your database, so after fixing any errors you can run a migration containing the same changes. The detail view for these failed migrations contains the related PostgreSQL error message.

![Failed migration example](https://docs.retool.comhttps://docs.retool.com/assets/images/8e6c7959-8880-4a44-a1cd-60a9db8ce72a-d1d40ab6318b4bd2461d55deb3daae4a.png)