# Self-hosted Retool quickstart

Learn about the fundamental concepts of a self-managed, self-hosted Retool deployment.

This guide serves as an introduction to [self-hosted Retool](https://retool.com/self-hosted). It covers many of the concepts and terminology you would come across when deploying and operating a self-hosted instance of Retool. After reading this page, you should have a good understanding of self-hosted Retool.

You can deploy a [self-hosted](https://retool.com/self-hosted/) Retool instance in your virtual private cloud (VPC) or behind your virtual private network (VPN). Businesses in the healthcare and finance industries often deploy Retool to remain compliant by running on-premise deployments.

Each deployment instance uses a distributed set of containers with services for different functions. These work together to securely run the platform within your VPN or VPC.

Read the [system architecture](/self-hosted/concepts/architecture) guide to learn more about the containers, services, and dependencies for self-hosted deployment instances.

## Requirements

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

### Network

Deployments must be allowed access to Retool's IP addresses or domains. If you make use of outbound firewall rules, include the following IP addresses or domains in its allowlist. These allow your deployment to connect to Retool's license check, user authentication, and usage reporting services.

IP addresses

CIDR IP addresses

```
35.92.202.168/2944.211.178.248/29
```

Individual IP addresses

```
35.92.202.16835.92.202.16935.92.202.17035.92.202.17135.92.202.17235.92.202.17335.92.202.17435.92.202.17544.211.178.24844.211.178.24944.211.178.25044.211.178.25144.211.178.25244.211.178.25344.211.178.25444.211.178.255
```

Domains

Domains

```
licensing.tryretool.cominvites.tryretool.comemail-service.retool.comp.tryretool.comspecs.tryretool.compypi.org
```

Each data source you use with Retool is represented by a resource, such as APIs and external databases. Your deployment instance must have access to any of its resources to interact with data.

Refer to the [requirements](/self-hosted/reference/requirements) documentation for more details on network requirements.

## Architecture

Each deployment instance uses a distributed set of containers with services for different functions. These work together to securely run the platform within your VPN or VPC.

Loading diagram...

### Containers and services

A standard deployment instance uses the following containers and services that interact with each other. The `SERVICE_TYPE` [environment variable](/self-hosted/reference/environment-variables/#service_type) values determine what services a container runs.

| Container | Image | Repository | Services |
| --- | --- | --- | --- |
| [api](#api) | `backend` | [tryretool/backend](https://hub.docker.com/r/tryretool/backend) | `MAIN_BACKEND`  
`DB_CONNECTOR`  
`DB_SSH_CONNECTOR` |
| [jobs-runner](#jobs-runner) | `backend` | [tryretool/backend](https://hub.docker.com/r/tryretool/backend) | `JOBS_RUNNER` |
| [workflows-worker](#workflows-worker) | `backend` | [tryretool/backend](https://hub.docker.com/r/tryretool/backend) | `WORKFLOW_TEMPORAL_WORKER` |
| [workflows-backend](#workflows-backend) | `backend` | [tryretool/backend](https://hub.docker.com/r/tryretool/backend) | `WORKFLOW_BACKEND`  
`DB_CONNECTOR`  
`DB_SSH_CONNECTOR` |
| [code-executor](#code-executor) | `code-executor-service` | [tryretool/code-executor-service](https://hub.docker.com/r/tryretool/code-executor-service) | No service type. |

#### api

The **api** container manages the core functionality for a Retool deployment instance, such as:

-   Frontend interactions (e.g., building apps and workflows).
-   Hosting apps and workflows.
-   Managing users and permissions.

### Services

MAIN\_BACKEND

The core service for a Retool deployment instance. It handles most logic for frontend interactions.

DB\_CONNECTOR

Handles query requests to resources (databases, APIs, etc.).

DB\_SSH\_CONNECTOR

Manages connections for `DB_CONNECTOR`.

### Network ingress and egress

**api** requires ingress from client interactions, such as loading an app in a browser. These are typically handled by a load balancer (e.g., nginx) which proxies the requests.

| Container | Network ingress | Network egress |
| --- | --- | --- |
| **code-executor** |  |  |
| **Externalized Storage DB** |  |  |
| **retooldb-postgres** |  |  |
| **Temporal** |  |  |
| **Resources** |  |  |

### Replicas

You can replicate **api** as you scale to manage higher volumes of workflow traffic.

#### jobs-runner

The **jobs-runner** container manages background tasks, runs database migrations for Retool version upgrades, and [Source Control](/source-control/).

### Services

JOBS\_RUNNER

Performs database migrations and manages [Source Control](/source-control/).

### Network ingress and egress

| Container | Network ingress | Network egress |
| --- | --- | --- |
| **Externalized Storage DB** |  |  |

### Replicas

You must not replicate **jobs-runner**. It performs tasks and migrations that must be performed as a single container.

#### workflows-worker

The **workflows-worker** container continuously polls the Temporal cluster for tasks required to either start or execute blocks within a workflow. It makes requests to **code-executor** to execute blocks and process results, then reports back to Temporal to continue or complete workflow execution.

### Services

WORKFLOW\_TEMPORAL\_WORKER

Polls the Temporal cluster for tasks required to start or execute workflow blocks.

### Network ingress and egress

| Container | Network ingress | Network egress |
| --- | --- | --- |
| **code-executor** |  |  |
| **Externalized Storage DB** |  |  |
| **retooldb-postgres** |  |  |
| **Temporal** |  |  |
| **Resources** |  |  |

### Replicas

You can replicate **workflows-worker** as you scale to manage higher volumes of workflow traffic.

#### workflows-backend

The **workflows-backend** container receives and processes requests from **code-executor** to process workflows. It also handles the upload of workflows logs, block results, and run status updates.

### Services

WORKFLOW\_BACKEND

Handles query, retry, and asynchronous logic.

DB\_CONNECTOR

Handles query requests to resources (databases, APIs, etc.).

DB\_SSH\_CONNECTOR

Manages connections for `DB_CONNECTOR`.

### Network ingress and egress

| Container | Network ingress | Network egress |
| --- | --- | --- |
| **code-executor** |  |  |
| **Externalized Storage DB** |  |  |
| **retooldb-postgres** |  |  |
| **Temporal** |  |  |
| **Resources** |  |  |

### Replicas

You can replicate **workflows-backend** as you scale to manage higher volumes of workflow traffic.

#### code-executor

The **code-executor** container executes single block runs from the Workflows IDE, multiple blocks as part of a workflow execution, and any arbitrary user code written in a workflow. It executes JavaScript and Python code directly, or makes requests to **workflows-backend** to run resource queries against databases, APIs, etc.

### Services

By default, the **code-executor** uses [nsjail](https://github.com/google/nsjail) to sandbox code execution. [nsjail](https://github.com/google/nsjail) requires [privileged](https://docs.docker.com/reference/cli/docker/container/run/#privileged) container access. If your deployment does not support privileged access, the code executor automatically detects this and runs code without sandboxing.

### Network ingress and egress

| Container | Network ingress | Network egress |
| --- | --- | --- |
| **api** |  |  |
| **workflows-backend** |  |  |
| **workflows-worker** |  |  |

### Replicas

You can replicate **code-executor** as you scale to manage higher volumes of workflow traffic.

#### retooldb-postgres

You can optionally [configure your deployment to use Retool Database](/self-hosted/guides/retool-database) with a separate PostgreSQL database. You can use `retooldb-postgres` to get started but Retool recommends you migrate to an externally hosted database for use in production.

### Other dependencies

Self-hosted deployment instances have additional dependencies.

#### Externalized storage database

Your deployment must be able to connect to the externalized PostgreSQL database and have access to it.

#### Resources

Each data source you use with Retool is represented by a resource, such as APIs and external databases. Your deployment instance must have access to any of its resources to interact with data.

### Temporal

[Temporal](https://temporal.io/) is a distributed system used to schedule and run asynchronous tasks for [Retool Workflows](/workflows/). A Self-hosted Retool instance uses a Temporal _cluster_ to facilitate the execution of each workflow amongst a pool of self-hosted workers that make queries and execute code in your VPC. Temporal manages the queueing, scheduling, and orchestration of workflows to guarantee that each workflow [block](/workflows/quickstart) executes in the correct order of the [control flow](/workflows/quickstart). It does not store any block results by default.

You can use a Retool-managed cluster on [Temporal Cloud](https://temporal.io/cloud), which is recommended for most use cases. You can also use an existing self-managed cluster that is hosted on Temporal Cloud or in your own infrastructure. Alternatively, you can spin up a new self-hosted cluster alongside your Self-hosted Retool instance.

In general, Retool recommends using a Retool-managed Temporal cluster. You can also use either:

-   A self-managed external cluster: Either Temporal Cloud or self-hosted within your infrastructure.
-   A local cluster: A self-hosted cluster within your Self-hosted Retool instance.

|  | Retool-managed | Self-managed external | Local |
| --- | --- | --- | --- |
| **Hosting** | Externally on Temporal Cloud | Either externally on Temporal Cloud or self-hosted internally within your own VPC | Locally as part of the Self-hosted Retool instance |
| **Availability** | All Self-hosted Retool instances (3.6.14+) on an [Enterprise plan](https://retool.com/pricing/) | All Self-hosted Retool instances and for purposes outside of Retool. | Only to the Self-hosted Retool instance |
| **Management** | Managed by Retool | Self-managed on Temporal Cloud, self-managed and self-hosted if within your own VPC | Self-managed and self-hosted |
| **Scale and performance** | At least 4 AWS regions are available to choose from | If using Temporal Cloud, at least 10 AWS regions are available to choose from; if self-hosted, low latency due to hosting within your infrastructure | Low latency due to local deployment alongside self-hosted Retool |
| **Uptime** | 99.99% uptime | 99.99% uptime | Dependent on DevOps |
| **Configuration** | Minimal | Moderate | High |
| **Cost** | No minimum contract | See [Temporal Cloud pricing](https://docs.temporal.io/cloud/pricing) | No contract |
| **Security** | Resource-isolated namespace in a Temporal Cloud cluster, in which only orchestration data (workflow IDs and block names) is stored; all data encrypted with private key | Only orchestration data (internal Workflow IDs, and encrypted Workflow block names, user IDs, Workflow name, host name, and base domain), is stored in Temporal Cloud. All other data remains internal on VPC for self-hosted. | All data remains local to the Self-hosted Retool instance |

### Docker images

Retool uses Docker images that configure the containers and their respective services. Each container runs one or more services to distribute functionality. This approach allows for efficient scaling of a Retool deployment instance as needs grow.

Retool maintains two image repositories on [Docker Hub](https://hub.docker.com/u/tryretool):

-   The [backend](https://hub.docker.com/r/tryretool/backend) image is used for most containers and services.
-   The [code-executor-service](https://hub.docker.com/r/tryretool/code-executor-service) image is used to execute blocks of code in Retool Workflows.

Each Docker Hub repository tag corresponds to a particular version of Retool. You specify the version to use when deploying or upgrading a release. For instance:

-   `  tryretool/backend:  3.300.0-stable`
-   `  tryretool/code-executor-service:  3.300.0-stable`

## Releases

Retool maintains two release channels for self-hosted Retool: [Stable](/releases/stable/) and [Edge](/releases/edge/).

### Stable

Retool releases a version on the [Stable](/releases/stable/) channel every 13 weeks (quarterly). A Stable release is generally four versions behind the cloud-hosted version at the time.

Preparation and testing of a Stable version occurs approximately four weeks prior to its release. Stable releases are rigorously tested before they are published. As the release cycle is less frequent, administrators can more easily maintain and upgrade deployments.

Retool supports each Stable release for six months. During this time, Retool will release patch updates that contain bug fixes or security updates. Patch updates do not contain functionality changes and can be applied more quickly than performing a full version upgrade.

Retool provides versioned product documentation for supported Stable releases. When browsing Retool Docs, use the version dropdown menu in the navbar to switch to a relevant version.

After six months, a Stable release is considered deprecated. You can continue using a deprecated release but it will no longer receive updates. At this time, you should upgrade to the latest Stable release.

### Edge

Releases on the [Edge](/releases/edge/) channel occur weekly. Each release occurs one week after the equivalent release for cloud-hosted Retool.

Edge releases are available for organizations that want the latest features or to use private beta functionality. Retool recommends most organizations use [Stable](/releases/stable/) releases unless you have a specific need for Edge releases and can keep your deployment up-to-date.

Retool supports only the most recent release on the Edge channel. As Edge releases are weekly, bug fixes and improvements are included in the next release. All previous releases are then considered deprecated.