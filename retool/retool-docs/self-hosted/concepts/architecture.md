# System architecture of self-hosted Retool deployments

Learn about Retool's self-hosted architecture.

Organizations that have on-premise requirements can deploy the Retool platform on their own infrastructure. Each deployment instance uses a distributed set of containers with services for different functions. These work together to securely run the platform within your VPN or VPC.

## Containers and services

A standard deployment instance uses the following containers and services that interact with each other. The `SERVICE_TYPE` [environment variable](/self-hosted/reference/environment-variables/#service_type) values determine what services a container runs.

| Container | Image | Repository | Services |
| --- | --- | --- | --- |
| [api](#api) | `backend` | [tryretool/backend](https://hub.docker.com/r/tryretool/backend) | `MAIN_BACKEND`  
`DB_CONNECTOR`  
`DB_SSH_CONNECTOR` |
| [jobs-runner](#jobs-runner) | `backend` | [tryretool/backend](https://hub.docker.com/r/tryretool/backend) | `JOBS_RUNNER` |
| [workflows-worker](#workflows-worker) | `backend` | [tryretool/backend](https://hub.docker.com/r/tryretool/backend) | `WORKFLOW_TEMPORAL_WORKER` (for workflows) |
| [workflows-backend](#workflows-backend) | `backend` | [tryretool/backend](https://hub.docker.com/r/tryretool/backend) | `WORKFLOW_BACKEND`  
`DB_CONNECTOR`  
`DB_SSH_CONNECTOR` |
| [agent-worker](#agent-worker) | `backend` | [tryretool/backend](https://hub.docker.com/r/tryretool/backend) | `WORKFLOW_TEMPORAL_WORKER` (for agents) |
| [agent-eval-worker](#agent-eval-worker) | `backend` | [tryretool/backend](https://hub.docker.com/r/tryretool/backend) | `AGENT_EVAL_TEMPORAL_WORKER` |
| [code-executor](#code-executor) | `code-executor-service` | [tryretool/code-executor-service](https://hub.docker.com/r/tryretool/code-executor-service) | No service type. |

Loading diagram...

### api

The **api** container manages the core functionality for a Retool deployment instance, such as:

-   Frontend interactions (e.g., building apps and workflows).
-   Hosting apps and workflows.
-   Managing users and permissions.

**api** runs the following services:

MAIN\_BACKEND

The core service for a Retool deployment instance. It handles most logic for frontend interactions.

DB\_CONNECTOR

Handles query requests to resources (databases, APIs, etc.).

DB\_SSH\_CONNECTOR

Manages connections for `DB_CONNECTOR`.

#### Network ingress and egress

**api** requires ingress from client interactions, such as loading an app in a browser. These are typically handled by a load balancer (e.g., nginx) which proxies the requests.

The following table displays ingress and egress requirements for **api**.

| Container | Network ingress | Network egress |
| --- | --- | --- |
| **code-executor** |  |  |
| **postgres** |  |  |
| **retooldb-postgres** |  |  |
| **Temporal** |  |  |
| **Resources** |  |  |

#### Replicas

You can replicate **api** as you scale to manage higher volumes of workflow traffic.

Resource query trace

The following diagram illustrates a typical resource query trace as it processes through a self-hosted deployment.

Loading diagram...

### jobs-runner

The **jobs-runner** container manages background tasks, runs database migrations for Retool version upgrades, and [Source Control](/source-control/). It runs the following service:

JOBS\_RUNNER

Performs database migrations and manages [Source Control](/source-control/).

#### Network ingress and egress

The following table displays ingress and egress requirements for **jobs-runner**.

| Container | Network ingress | Network egress |
| --- | --- | --- |
| **postgres** |  |  |

#### Replicas

You must not replicate **jobs-runner**. It performs tasks and migrations that must be performed as a single container.

### workflows-worker

The **workflows-worker** container continuously polls the Temporal cluster for tasks required to either start or execute blocks within a workflow. It makes requests to **code-executor** to execute blocks and process results, then reports back to Temporal to continue or complete workflow execution.

**workflows-worker** runs the following service.

WORKFLOW\_TEMPORAL\_WORKER

Polls the Temporal cluster for tasks required to start or execute workflow blocks.

#### Network ingress and egress

The following table displays ingress and egress requirements for **workflows-worker**.

| Container | Network ingress | Network egress |
| --- | --- | --- |
| **code-executor** |  |  |
| **postgres** |  |  |
| **retooldb-postgres** |  |  |
| **Temporal** |  |  |
| **Resources** |  |  |

#### Replicas

You can replicate **workflows-worker** as you scale to manage higher volumes of workflow traffic.

### workflows-backend

The **workflows-backend** container receives and processes requests from **code-executor** to process workflows. It also handles the upload of workflows logs, block results, and run status updates.

WORKFLOW\_BACKEND

Handles query, retry, and asynchronous logic.

DB\_CONNECTOR

Handles query requests to resources (databases, APIs, etc.).

DB\_SSH\_CONNECTOR

Manages connections for `DB_CONNECTOR`.

#### Network ingress and egress

The following table displays ingress and egress requirements for **workflows-backend**.

| Container | Network ingress | Network egress |
| --- | --- | --- |
| **code-executor** |  |  |
| **postgres** |  |  |
| **retooldb-postgres** |  |  |
| **Temporal** |  |  |
| **Resources** |  |  |

#### Replicas

You can replicate **workflows-backend** as you scale to manage higher volumes of workflow traffic.

### agent-worker

The **agent-worker** container continuously polls the Temporal cluster for pending agent runs to execute. It makes requests to [code-executor](#code-executor) to execute the agent logic, call tools and process results, and then it reports back to Temporal to continue or complete agent execution.

#### Network ingress and egress

The following table displays ingress and egress requirements for **agent-worker**.

| Container | Network ingress | Network egress |
| --- | --- | --- |
| **code-executor** |  |  |
| **postgres** |  |  |
| **retooldb-postgres** |  |  |
| **Temporal** |  |  |
| **Resources** |  |  |

#### Replicas

You can replicate **agent-worker** as you scale to manage higher volumes of workflow traffic.

### agent-eval-worker

The **agent-eval-worker** continuously polls the Temporal cluster for pending agent eval runs. When an eval is running, the **agent-eval-worker** makes calls from Postgres to the LLM provider configured in the [test case](/agents/concepts/evals#datasets-and-test-cases), and compares the output to the expected value.

#### Network ingress and egress

The following table displays ingress and egress requirements for **agent-eval-worker**.

| Container | Network ingress | Network egress |
| --- | --- | --- |
| **postgres** |  |  |
| **Temporal** |  |  |
| **Resources** |  |  |

#### Replicas

You can replicate **agent-eval-worker** as you scale to manage higher volumes of workflow traffic.

### code-executor

The **code-executor** container executes single block runs from the Workflows IDE, multiple blocks as part of a Workflow execution, and any arbitrary user code written in a Workflow. It executes JavaScript and Python code directly, or makes requests to **workflows-backend** to run resource queries against databases, APIs, etc.

By default, the **code-executor** uses [nsjail](https://github.com/google/nsjail) to sandbox code execution. [nsjail](https://github.com/google/nsjail) requires [privileged](https://docs.docker.com/reference/cli/docker/container/run/#privileged) container access. If your deployment does not support privileged access, you can [run the code executor in unprivileged mode](/self-hosted/guides/code-executor-security-privileges#run-code-executor-in-unprivileged-mode). However, Retool strongly recommends running NsJail with privileged mode, as it provides sandboxing and remains the most secure option.

#### Network ingress and egress

The following table displays ingress and egress requirements for **code-executor**.

| Container | Network ingress | Network egress |
| --- | --- | --- |
| **api** |  |  |
| **workflows-backend** |  |  |
| **workflows-worker** |  |  |

#### Replicas

You can replicate **code-executor** as you scale to manage higher volumes of workflow traffic.

### postgres

**postgres** manages the internal PostgreSQL database in which an instance stores its apps, resources, users, permissions, and internal data. All deployment instances contain a default `postgres` container for testing purposes. You must [externalize this database](/self-hosted/guides/storage-database) before using the deployment instance in production.

### retooldb-postgres

You can optionally [configure your deployment to use Retool Database](/self-hosted/guides/retool-database) with a separate PostgreSQL database. You can use `retooldb-postgres` to get started but Retool recommends you migrate to an externally hosted database for use in production.

## Other dependencies

Self-hosted deployment instances have additional dependencies.

### Resources

Each data source you use with Retool is represented by a resource, such as APIs and external databases. Your deployment instance must have access to any of its resources to interact with data.

### Temporal

[Temporal](https://temporal.io/) is a distributed system used to schedule and run asynchronous tasks for [Retool Workflows](/workflows/). A Self-hosted Retool instance uses a Temporal _cluster_ to facilitate the execution of each workflow amongst a pool of self-hosted workers that make queries and execute code in your VPC. Temporal manages the queueing, scheduling, and orchestration of workflows to guarantee that each workflow [block](/workflows/quickstart) executes in the correct order of the [control flow](/workflows/quickstart). It does not store any block results by default.

You can use a Retool-managed cluster on [Temporal Cloud](https://temporal.io/cloud), which is recommended for most use cases. You can also use an existing self-managed cluster that is hosted on Temporal Cloud or in your own infrastructure. Alternatively, you can spin up a new self-hosted cluster alongside your Self-hosted Retool instance.

## Docker images

Retool uses Docker images that configure the containers and their respective services. Each container runs one or more services to distribute functionality. This approach allows for efficient scaling of a Retool deployment instance as needs grow.

Retool maintains two image repositories on [Docker Hub](https://hub.docker.com/u/tryretool):

-   The [backend](https://hub.docker.com/r/tryretool/backend) image is used for most containers and services.
-   The [code-executor-service](https://hub.docker.com/r/tryretool/code-executor-service) image is used to execute blocks of code in Retool Workflows.

Each Docker Hub repository tag corresponds to a particular version of Retool. You specify the version to use when deploying or upgrading a release. For instance:

-   `  tryretool/backend:  3.300.0-stable`
-   `  tryretool/code-executor-service:  3.300.0-stable`

For information about hardened variants of these images, including `arm64` support and security changes, see [Hardened images (beta)](/self-hosted/concepts/hardened-images).