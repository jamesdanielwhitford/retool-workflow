# Configure and migrate to an external database

Learn how to store and migrate user information for Self-hosted Retool deployments.

For non-production and development purposes, the default Docker Compose configuration for Self-hosted Retool includes a PostgreSQL container and does not set up SSL. This is not suitable for production use cases and you must host the Retool storage database on an external, managed PostgreSQL database. Managed databases are more maintainable, scalable, and reliable than containerized PostgreSQL instances.

If you originally deployed an instance using the default PostgreSQL container, you can migrate its data to an external PostgreSQL database before using the instance in production.

## Prerequisites

Before migrating, ensure that your architecture meets the following recommendations and requirements:

-   The minimum recommended version for the PostgreSQL database is version 13. Your PostgreSQL database must also enable the [uuid-ossp](https://www.postgresql.org/docs/current/uuid-ossp.html) module and use the Read Committed [isolation level](https://www.postgresql.org/docs/current/transaction-iso.html).
-   Retool recommends allocating at least 60GB of [storage](/self-hosted/reference/requirements) when you set up a new Retool instance. If you're migrating an existing instance, you might need more space.
-   The Retool PostgreSQL database user must have superuser privileges on the `hammerhead_production` database. This is necessary to perform essential tasks, such as installing updates.

Self-hosted Retool requires the use of an externalized PostgreSQL database (version 13 or later) to manage deployment functions and support stateless deployments. When configuring an external database, you must:

-   Enable the [uuid-ossp](https://www.postgresql.org/docs/current/uuid-ossp.html) module.
-   Use the Read Committed [isolation level](https://www.postgresql.org/docs/current/transaction-iso.html).

Retool creates a number of tables in the database, such as:

| Table | Description |
| --- | --- |
| `app_observability_provider_configs` | [Observability](/apps/guides/observability/) setup and streaming details. |
| `audit_trail_events` | Events that feed audit logs on user instances with the `/audit` endpoint. |
| `grid_managed_cluster_resources` | [Retool Database](/data-sources/quickstarts/retool-database) when linked to an external PostgreSQL database. |
| `grid_managed_clusters` | [Retool Database](/data-sources/quickstarts/retool-database) when linked to an external PostgreSQL database. |
| `organizations` | [Spaces](/org-users/tutorials/spaces) within the organization. |
| `page_saves` | Changes made to specific apps since they were created. |
| `resources` | [Resources](/data-sources/quickstarts/resources), including full setup and configuration information. |
| `users` | All enabled and disabled users. |
| `user_task_instance` | Workflows that include [user task blocks](/workflows/guides/user-tasks). |

Do not directly modify Retool table data. Doing so can damage the instance.

All storage database tables

```
access_control_list_membersaccess_control_listsaccess_levelsapi_keysapp_metadataapp_themesapproval_task_executionsapproval_task_itemsapproval_task_votesappstore_tagsasync_jobsbad_passwordsblock_savesblocksblueprints_appstore_tagsblueprintsbranchescommitscomponent_metadataconfig_var_valuesconfig_varscustom_component_collection_revision_filescustom_component_collection_revisionscustom_component_collectionscustom_domainsdg_activitydg_bulk_editdg_griddg_single_editemail_verification_tokensembedsenvironment_config_varsenvironmentsevent_workflowsexperiment_audiencesexperiment_strategiesexperimentsexternal_embed_sessionsexternal_usersfeaturesflow_input_schemasflow_queriesflow_stagesflow_task_historiesflow_task_inputsflow_tasksflowsfolder_favoritesfoldersform_fieldsformsgrid_fieldgrid_group_accessgrid_table_group_accessgrid_table_user_accessgrid_user_accessgrid_viewgroup_folder_defaultsgroup_pagesgroup_resource_folder_defaultsgroup_resourcesgroup_workflowsgroupsiam_credentialsinstrumentation_integrationslanguage_configuration_savelanguage_configurationmobile_settingsnotification_applicationsnotification_subscribed_devicesnotification_topic_subscriptionsorg_image_blobsorganization_email_domainsorganization_user_attributespage_docspage_favoritespage_onboarding_statepage_save_playground_query_savespage_user_heartbeatspagespartially_registered_userspersonal_access_tokensplan_featuresplansplayground_queriesplayground_query_savesquery_metadatarecently_visited_appsresource_foldersresource_preview_hintsretool_databasesretool_db_migrationsretool_db_provisionretool_filesretool_managed_note_commentretool_managed_noteretool_rulesretool_table_eventsretool_tablesrole_pages_membersrole_pagessecrets_manager_configsSequelizeMetasessionssource_control_deployment_settingssource_control_deploymentssource_control_protection_statussource_control_provider_configssource_control_relationshipssource_control_repo_migration_logssource_control_repo_migrationssource_control_settingssource_control_user_infosource_control_uuid_mappingsssh_keysstartup_programsstorage_blobstagstemporal_cloud_settingstemporal_cloud_tls_configsthemestracked_property_usagestranslationsuser_groupsuser_invite_groupsuser_invite_suggestionsuser_invitesuser_login_ip_addressesuser_session_statesuser_viewed_featuresvectorsvscode_sessionsvscode_typesworkflow_aggregate_usageworkflow_block_result_location_enumworkflow_block_resultsworkflow_block_runsworkflow_compression_scheme_enumworkflow_custom_url_pathworkflow_releaseworkflow_run_logsworkflow_runworkflow_saveworkflow_tracked_property_usagesworkflow_triggerworkflowworkspaces
```

## 1\. Export data from Retool's Docker container

To export data from Retool's PostgreSQL container, run the following command on the virtual machine hosting the Retool containers, in the Retool directory.

```
docker compose exec postgres \ pg_dump hammerhead_production --no-acl --no-owner --clean \ -U  retool_internal_user -f retool_db_dump.sql
```

This dumps the data into a file named `retool_db_dump.sql` in the root of the volume used by the Retool PostgreSQL container.

To export data to your host machine, run the following command.

```
docker compose exec postgres \  pg_dump hammerhead_production --no-acl --no-owner --clean \  -U  retool_internal_user > retool_db_dump.sql
```

## 2\. Migrate the data to an external hosted database

Retool recommends using [PostgreSQL 13.7](https://www.postgresql.org/docs/release/13.7/) for the external database.

To migrate the data to an external database, run the following command. Replace `$DB_CONNECTION_URI` with the PostgreSQL connection string that connects to your externally hosted database. Make sure to [correctly format the URI](https://www.postgresql.org/docs/9.3/libpq-connect.html#AEN39692).

```
docker compose exec postgres \ psql $DB_CONNECTION_URI -f retool_db_dump.sql
```

## 3\. Create a user with superuser privileges

Some databases grant superuser privileges to the first user added to the database, but you should check your database's documentation to learn more. Depending on your database, you might need to create a user. Some examples include the:

-   `rds_superuser` for Amazon RDS.
-   `cloudsqlsuperuser` for Google Cloud SQL.
-   `azure_pg_admin` Azure Database for PostgreSQL.

## 4\. Configure Retool to use the external database

The `docker.env` files defines several Retool options, including which database to connect to. The lines you need to edit follow this pattern:

```
POSTGRES_DB=hammerhead_productionPOSTGRES_USER=retool_internal_userPOSTGRES_HOST=postgresPOSTGRES_PORT=5432POSTGRES_PASSWORD={a random string}
```

Edit those variables to correspond with the database you created. For example:

```
POSTGRES_DB=retooldbPOSTGRES_USER=retool_userPOSTGRES_HOST=retool.xxxxxxxxxx.us-east-2.rds.amazonaws.comPOSTGRES_PORT=5432POSTGRES_PASSWORD=xyzabc
```

Alternatively, you can delete the five environment variables and instead specify a database connection string:

```
DATABASE_URL=postgres://retool_user:xyzabc@retool.xxxxxxxxxx.us-east-2.rds.amazonaws.com:5432/retooldb
```

## 5\. Restart the Retool server

After updating the Retool configuration, run this command from the `retool-onpremise` directory to restart the server.

```
sudo docker compose up -d
```