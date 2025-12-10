# Self-hosted Retool requirements

Learn about deploying and managing self-hosted Retool.

Deploying [Self-hosted Retool](https://retool.com/self-hosted/) on your own infrastructure lets you build applications with data in your virtual private cloud (VPC) or behind your virtual private network (VPN). Businesses in the healthcare and finance industries often deploy Retool to remain compliant.

You can deploy self-hosted Retool on almost any Linux-based VM cloud provider using [Docker Compose](/self-hosted/tutorials/docker). The available deployment methods vary in complexity and scalability, so you should choose an option that lets you get started quickly, is [provisioned appropriately](/self-hosted/reference/requirements), and sets you up for long-term success.

### VM configuration

Choose between a single VM deployment or an orchestrated container deployment method based on your background and use case.

### Single VM deployments

Use a Docker Compose-based method to deploy Retool if you and your team:

-   Are currently evaluating Retool or deploying Retool for the first time.
-   Have less experience with Docker or DevOps concepts.
-   Need a lightweight, low cost, and low maintenance deployment method.
-   Want to deploy Retool on a small-scale or single-server environment.

Retool [images](https://hub.docker.com/r/tryretool/backend) run on Linux machines using `x86` processors—`arm64` is not supported. You must ensure the VM meets the following recommended requirements:

-   Ubuntu 22.04 or later.
-   16GiB memory.
-   8x vCPUs.
-   60GiB storage.
-   `curl` and `unzip` software packages installed.

### Orchestrated VM deployments

If you're evaluating a large production use case or need any of our [Enterprise plan](https://retool.com/pricing/) features, please [book a call](https://retool.com/demo/?meeting_page_source=docs).

More complex and scalable deployment methods, such as Kubernetes or Elastic Container Service (ECS), might be appropriate if you and your team:

-   Already use the chosen deployment method.
-   Have experience with Docker or DevOps concepts.
-   Require [scalability](/self-hosted/guides/scale-retool-infra), high availability, and resilience.

When deploying Retool using container orchestration tools such as Kubernetes, your cluster should contain at least one node that matches the specifications above. Refer to deployment guides and your provider's documentation for more detail.

### PostgreSQL storage database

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

## Network requirements

[Retool Self-hosted](/self-hosted/) organizations must ensure that their deployments allow access to Retool's IP addresses or domains. If you make use of outbound firewall rules, include the following IP addresses or domains in its allowlist. These allow your deployment to connect to Retool's license check, user authentication, and usage reporting services.

CIDR IP addresses

```
35.92.202.168/2944.211.178.248/29
```

Individual IP addresses

```
35.92.202.16835.92.202.16935.92.202.17035.92.202.17135.92.202.17235.92.202.17335.92.202.17435.92.202.17544.211.178.24844.211.178.24944.211.178.25044.211.178.25144.211.178.25244.211.178.25344.211.178.25444.211.178.255
```

Domains

```
licensing.tryretool.cominvites.tryretool.comemail-service.retool.comp.tryretool.comspecs.tryretool.compypi.org
```

Egress is required when using Retool-managed Temporal. Refer to the [Egress](/self-hosted/concepts/temporal#egress) section of the [Temporal](/self-hosted/concepts/temporal) conceptual guide for more information.

### HTTP proxy connections

Retool supports connections to the internet through a HTTP proxy. Add `HTTP_PROXY=http://example.com:8080` to your deployment's `docker.env` file with the required URL and port number.

### License checks

Retool uses HTTP to connect to `licensing.tryretool.com` on port `443` to verify your license. License checks are made at least once a day.

### Inviting users

Retool connects to `invites.tryretool.com` and `email-service.retool.com` on port `443` when inviting users. Retool verifies the users are authorized under your current billing plan, and then sends an invite to their email address.

### Usage reporting

Retool sends application usage information to `p.tryretool.com` on port `443`, which is used to inform product decisions.

#### Usage categories

The categories of usage information sent to Retool includes, but is not limited to, the following:

-   Page views, along with the page URL.
-   Query saves, including the query name and type.
-   Component creation and the component type.
-   Query preview, including the query name and type.
-   Adding a resource, including the resource name and type.

Events are also sent with the hostname, public IP address, browser user-agent string, and the user's email address.

## Retool AI

Self-hosted customers can deploy and embed Retool AI within apps and workflows. When a user performs any action with Retool AI, the input is shared with the applicable third-party LLM provider, listed in our [Subprocessors](https://docs.retool.com/legal/subprocessors) page. Inputs are deleted within 30 days.

You can configure a direct connection to a [supported AI platform](/data-sources/concepts/models) by providing an API key. You also have the option to use a Retool-managed OpenAI connection. If enabled, AI requests are proxied through Retool The Retool-managed OpenAI connection is disabled by default. Contact your Retool account representative or our [support team](mailto:support@retool.com) to gain access.

For production use cases, we recommend you provide an API key and directly connect to an AI platform.

When Retool AI is used to build or configure a query, application, or workflow (e.g., prompting [Ask AI](/queries/guides/ask) to help write queries), any inputs or outputs that correspond to the categories above may continue to be used to inform product improvements. Retool does not use any inputs submitted to, or outputs generated from, Retool AI that is embedded within a deployed application or workflow (e.g., text stored in [Retool Vectors](/data-sources/quickstarts/retool-vectors)). These inputs and outputs are treated as "Customer Data" in according with the [Customer Terms of Service](https://docs.retool.com/legal/customer-terms-of-service), [Security Practices](https://docs.retool.com/legal/security), and [Data Processing Addendum](https://docs.retool.com/legal/dpa).