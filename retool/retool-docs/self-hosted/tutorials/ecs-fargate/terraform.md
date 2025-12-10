# Deploy Self-hosted Retool on AWS Fargate and ECS with Terraform

Learn how to deploy Retool on AWS Fargate and ECS with Terraform.

The following instructions assume you're deploying the most recent stable release of self-hosted Retool, [3.300.0\-stable](/releases/stable?channel=stable&latest=3.300.0).

You can deploy Self-hosted Retool on ECS Fargate and EC2 with a Terraform module.

## Requirements

To deploy Self-hosted Retool on AWS Fargate and ECS, you need:

-   A Retool license key, which you can obtain from the [Retool Self-hosted Portal](https://my.retool.com/) or your Retool account manager.
-   An [AWS account](https://aws.amazon.com/marketplace/management/signin).
-   An [ECS cluster](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/create-cluster-console-v2.html) with the Fargate launch type.

Retool recommends using the Retool-provided [Terraform module](https://github.com/tryretool/terraform-retool-modules/tree/main/modules/aws_ecs) for ECS deployments.

### Temporal

[Temporal](https://temporal.io/) is a distributed system used to schedule and run asynchronous tasks for [Retool Workflows](/workflows/). A Self-hosted Retool instance uses a Temporal _cluster_ to facilitate the execution of each workflow amongst a pool of self-hosted workers that make queries and execute code in your VPC. Temporal manages the queueing, scheduling, and orchestration of workflows to guarantee that each workflow [block](/workflows/quickstart) executes in the correct order of the [control flow](/workflows/quickstart). It does not store any block results by default.

You can use a Retool-managed cluster on [Temporal Cloud](https://temporal.io/cloud), which is recommended for most use cases. You can also use an existing self-managed cluster that is hosted on Temporal Cloud or in your own infrastructure. Alternatively, you can spin up a new self-hosted cluster alongside your Self-hosted Retool instance.

### Retool-managed cluster

Recommended

You should use a Retool-managed cluster if:

-   You are on a version greater than [3.6.14](/releases/stable/).
-   Your organization is committed (under contract) on a [Business or Enterprise plan](https://retool.com/pricing).
-   You don't have an existing cluster which you prefer to use.
-   Your cluster only needs to be used for a Self-hosted Retool deployment.
-   You don't want to manage the cluster directly.
-   You have a single or [multi-instance Retool deployment](/self-hosted/concepts/multi-instance-deployment), where each instance requires its own namespace.

Retool admins can enable Retool-managed Temporal. To get started, navigate to the Retool Workflows page and click **Enroll now**. Once you update your configuration, return to the page and click **Complete setup**.

It can take a few minutes to initialize a namespace in Retool-managed Temporal.

Retool-managed Temporal clusters are hosted on Temporal Cloud. Your Self-hosted Retool deployment communicates with the cluster when building, deploying, and executing Retool Workflows. All orchestration data to Temporal is fully encrypted and uses the private [encryption key](/self-hosted/reference/environment-variables/#encryption_key) set for your deployment.

### Self-managed cluster

If you want to create a new, self-hosted cluster on Temporal Cloud, [sign up](https://pages.temporal.io/get-started-with-cloud) first. Once your account is provisioned, you can then deploy Self-hosted Retool.

Temporal Cloud supports 10+ AWS regions from which to select, 99.99% availability, and 99.99% guarantee against service errors.

You should use an existing self-managed cluster, hosted on Temporal Cloud or in your own infrastructure, if:

-   You cannot use a Retool-managed cluster.
-   You are on a version earlier than [3.6.14](/releases/stable/).
-   Your organization is self-serve, or on the [Free, Team, or Business plan](https://retool.com/pricing).
-   You have an existing cluster and would prefer to use another namespace within it.
-   You need a cluster for uses other than a Self-hosted Retool deployment.
-   You want to manage the cluster directly.
-   You have a [multi-instance Retool deployment](/self-hosted/concepts/multi-instance-deployment), where each instance would have its own namespace in a shared Self-hosted Temporal cluster.

Self-managed cluster considerations

Retool recommends using a separate datastore for the Workflows Queue in production. Consider using [AWS Aurora Serverless V2](https://aws.amazon.com/rds/aurora/serverless/?nc2=h_ql_prod_db_aav2) configured to an ACU (cpu) provision ranging from 0.5 to 8 ACU. 1 ACU can provide around 10 QPS. The Workflows Queue is write-heavy (around 100:1 write to read operations) and Aurora Serverless can scale to accommodate spikes in traffic without any extra configuration.

### Environments

For test environments, Retool recommends using the same database for the Retool Database and Workflows Queue. Without any extra configuration, Retool Workflows can process approximately 5-10 QPS (roughly, 5-10 concurrent blocks executed per second).

### Workflows at scale

You can scale Self-hosted Retool Workflow-related services to perform a high rate of concurrent blocks per second. If your deployment needs to process more than 10 workflows per second, you can use:

-   A Retool-managed cluster.
-   A self-managed cluster on Temporal Cloud.
-   Apache Cassandra as the Temporal datastore.

If you anticipate running workflows at a higher scale, please [reach out to us](mailto:support@retool.com) to work through a deployment strategy that is best for your use case.

### Local cluster

You should spin up a new cluster alongside your Self-hosted Retool instance if:

-   You cannot use a Retool-managed cluster.
-   You are on a version greater than [3.6.14](/releases/stable/).
-   Your organization is on the [Free, Team, or Business plan](https://retool.com/pricing).
-   You don't have an existing cluster to use.
-   You don't need a cluster for uses other than a Self-hosted Retool deployment.
-   You want to test a Self-hosted Retool deployment with a local cluster first.
-   You have a [multi-instance Retool deployment](/self-hosted/concepts/multi-instance-deployment), but each instance is in its own VPC and requires its own Self-hosted Temporal cluster.

Local cluster considerations

Retool recommends using a separate datastore for the Workflows Queue in production. Consider using [AWS Aurora Serverless V2](https://aws.amazon.com/rds/aurora/serverless/?nc2=h_ql_prod_db_aav2) configured to an ACU (cpu) provision ranging from 0.5 to 8 ACU. 1 ACU can provide around 10 QPS. The Workflows Queue is write-heavy (around 100:1 write to read operations) and Aurora Serverless can scale to accommodate spikes in traffic without any extra configuration.

### Environments

For test environments, Retool recommends using the same database for the Retool Database and Workflows Queue. Without any extra configuration, Retool Workflows can process approximately 5-10 QPS (roughly, 5-10 concurrent blocks executed per second).

### Workflows at scale

You can scale Self-hosted Retool Workflow-related services to perform a high rate of concurrent blocks per second. If your deployment needs to process more than 10 workflows per second, you can use:

-   A Retool-managed cluster.
-   A self-managed cluster on Temporal Cloud.
-   Apache Cassandra as the Temporal datastore.

If you anticipate running workflows at a higher scale, please [reach out to us](mailto:support@retool.com) to work through a deployment strategy that is best for your use case.

## 1\. Update Terraform configuration

A [Retool-managed Temporal cluster](/self-hosted/concepts/temporal#compare-options) requires v3.6.15 or later.

First, update your Terraform configuration to directly use the module. Next, set `ecs_retool_image` to the [Docker tag](https://hub.docker.com/r/tryretool/backend/tags) for the version of Retool to install, such as `tryretool/backend:3.300.0-stable`.

Specify the exact version to use, such as `3.300.0-stable`. This ensures you know exactly which version will be deployed.

If you are not using Fargate, set `launch_type` to `EC2`. Retool recommends `t3.xlarge` instances for EC2-backed ECS as this avoids Elastic Network Interface (ENI) limits since each ECS Service requires an ENI.

Ensure that `workflows_enabled=true`.

Terraform configuration

```
module "retool" {  source = "git@github.com:tryretool/terraform-retool-modules.git//modules/aws_ecs"  aws_region = "<your-aws-region>"  vpc_id = "<your-vpc-id>"  subnet_ids = [      "<your-subnet-1>",      "<your-subnet-2>"  ]  ssh_key_name = "<your-key-pair>"  retool_license_key = "<your-retool-license-key>"  ecs_retool_image = "<desired-retool-version>"  launch_type = "FARGATE" | "EC2"  workflows_enabled = true  ...}
```

### Retool-managed cluster

#### Allow your deployment to connect to Temporal

Open up egress to the public internet on ports `443` and `7233` to allow outbound-only connections to Temporal Cloud from your deployment. This is so services can enqueue work to, and poll work out, of Temporal.

Temporal Cloud does not have a static IP range to allow list. If more specificity is required, egress is required on ports on the following domains:

| Port | Domains |
| --- | --- |
| 443 | `*.retool.com, *.tryretool.com, *.temporal.io` |
| 7233 | `*.tmprl.cloud` |

### Self-managed cluster

Follow the steps for configuring either a Temporal Cloud cluster or a self-hosted cluster in your VPC.

Temporal Cloud

#### Allow your deployment to connect to Temporal

Open up egress to the public internet on ports `443` and `7233` to allow outbound-only connections to Temporal Cloud from your deployment. This is so services can enqueue work to, and poll work out, of Temporal.

Temporal Cloud does not have a static IP range to allow list. If more specificity is required, egress is required on ports on the following domains:

| Port | Domains |
| --- | --- |
| 443 | `*.retool.com, *.tryretool.com, *.temporal.io` |
| 7233 | `*.tmprl.cloud` |

#### Configure environment variables for Temporal cluster

Set the following environment variables for the `MAIN_BACKEND`, `WORKFLOW_BACKEND`, and `WORKFLOW_TEMPORAL_WORKER` services in the configuration file.

[Temporal Cloud requires security certificates](https://docs.temporal.io/cloud/certificates) for secure access.

| Variable | Description |
| --- | --- |
| `WORKFLOW_TEMPORAL_CLUSTER_NAMESPACE` | The namespace in your Temporal cluster for each Retool deployment you have (e.g., `retool-prod`). Default is `workflows`. |
| `WORKFLOW_TEMPORAL_CLUSTER_FRONTEND_HOST` | The frontend host of the cluster. |
| `WORKFLOW_TEMPORAL_CLUSTER_FRONTEND_PORT` | The port with which to connect. Default is `7233`. |
| `WORKFLOW_TEMPORAL_TLS_ENABLED` | Whether to enable mTLS. Set to `true`. |
| `WORKFLOW_TEMPORAL_TLS_CRT` | The base64-encoded mTLS certificate. |
| `WORKFLOW_TEMPORAL_TLS_KEY` | The base64-encoded mTLS key. |

Self-hosted

If you use a PostgreSQL database as a persistence store, the PostgreSQL user must have permissions to `CREATE DATABASE`. If this is not possible, you can manually create the required databases in your PostgreSQL cluster: `temporal` and `temporal_visibility`.

#### Configure environment variables for Temporal cluster

Set the following environment variables for `MAIN_BACKEND` and `WORKFLOW_TEMPORAL_WORKER` services, if not already configured.

| Variable | Description |
| --- | --- |
| `WORKFLOW_TEMPORAL_CLUSTER_NAMESPACE` | The namespace in your Temporal cluster for each Retool deployment you have (e.g., `retool-prod`). Default is `workflows`. |
| `WORKFLOW_TEMPORAL_CLUSTER_FRONTEND_HOST` | The frontend host of the Temporal cluster. |
| `WORKFLOW_TEMPORAL_CLUSTER_FRONTEND_PORT` | The port with which to connect to the Temporal cluster. Defaults to `7233`. |
| `WORKFLOW_TEMPORAL_TLS_ENABLED` | (Optional) Whether to enable mTLS. |
| `WORKFLOW_TEMPORAL_TLS_CRT` | (Optional) The base64-encoded mTLS certificate. |
| `WORKFLOW_TEMPORAL_TLS_KEY` | (Optional) The base64-encoded mTLS key. |

### Local cluster

Use the default values in the configuration.

### Configure Terraform for Temporal

Update your Terraform configuration to configure Temporal:

### Retool-managed cluster

```
module "retool" {  ...  workflows_enabled = true  use_existing_temporal_cluster = true  // temporal_cluster_config = <config-for-your-own-temporal>  ...}
```

### Self-managed cluster

```
module "retool" {  ...  workflows_enabled = true  use_existing_temporal_cluster = true  temporal_cluster_config = <config-for-your-own-temporal>  ...}
```

### Local cluster

Use the default values when configuring an existing Temporal cluster.

```
module "retool" {    ...    workflows_enabled = false    use_existing_temporal_cluster = false    // temporal_cluster_config = <config-for-your-own-temporal>    ...}
```

### Set encryption key

Self-hosted Retool deployments use an encryption key to encrypt:

-   Private keys in the PostgreSQL database of the Self-hosted Retool instance.
-   All data stored in Temporal when deploying Self-hosted Retool.

Set the [ENCRYPTION\_KEY](/self-hosted/reference/environment-variables/#encryption_key) environment variable for your deployment.

## 2\. Install module requirements

Run `terraform init` to install all requirements for the module.

## 3\. Verify security settings additional input variables

Ensure that the default security settings in `security.tf` matches your specifications. If you need to restrict access further, you can configure ingress and egress rules into `container_egress_rules`, `container_ingress_rules`, `alb_egress_rules`, and `alb_ingress_rules`.

Check `variables.tf` for any other input variables that may be required.

## 4\. Review and apply changes

Run `terraform plan` to view all planned changes to your account. Once complete, run `terraform apply` to apply the changes and deploy Self-hosted Retool.

A load balancer is then associated with the deployment and available in the AWS EC2 Console. The instance address should now be running Self-hosted Retool.