# Retool-managed deployment ownership and responsibilities

Information about the ownership and responsibilities for Retool-managed, self-hosted deployments.

Retool-managed, self-hosted deployments are available for invoiced customers. Contact your Retool account manager to learn more.

Retool-managed, self-hosted deployments operate using a shared responsibility model. This governs whether Retool, the customer, or both are responsible for implementing or maintaining each part of the deployment.

Shared responsibility covers the _infrastructure_ and _management_ of the deployment:

-   **Infrastructure**: Shared responibilities for each service of the deployment.
-   **Management**: Shared responibilities for managing and maintaining each aspect of the deployment.

## Infrastructure responsibilities

| Resource | Owner | Layer |
| --- | --- | --- |
| CloudFormation stack | Customer | [Support](/self-hosted/retool-managed/concepts/architecture#support-layer) |
| Secrets and environment variables | Customer | [Support](/self-hosted/retool-managed/concepts/architecture#support-layer) |
| DNS and private network configuration | Customer | [Support](/self-hosted/retool-managed/concepts/architecture#support-layer) |
| IAM roles and policies | Retool | [Support](/self-hosted/retool-managed/concepts/architecture#support-layer) |
| VPC | Retool | [Support](/self-hosted/retool-managed/concepts/architecture#support-layer) |
| EKS cluster and pods | Retool | [Services](/self-hosted/retool-managed/concepts/architecture#services-layer) |
| RDS PostgreSQL database (main) | Retool | [Services](/self-hosted/retool-managed/concepts/architecture#services-layer) |
| Application Load Balancer (ALB) | Retool | [Services](/self-hosted/retool-managed/concepts/architecture#services-layer) |
| Certificate renewal with AWS Certificate Manager (ACM) | Retool | [Services](/self-hosted/retool-managed/concepts/architecture#services-layer) |
| Route53 DNS zones and records | Retool | [Services](/self-hosted/retool-managed/concepts/architecture#services-layer) |
| Amazon RDS PostgreSQL database for Retool Database (optional) | Retool | [Services](/self-hosted/retool-managed/concepts/architecture#services-layer) |
| Amazon S3 bucket for Retool Storage (optional) | Retool | [Services](/self-hosted/retool-managed/concepts/architecture#services-layer) |
| ElastiCache Redis instance for Retool RPC (optional) | Retool | [Services](/self-hosted/retool-managed/concepts/architecture#services-layer) |

## Management responsibilities

| Responsibility | Owner | Description |
| --- | --- | --- |
| Deployment updates and upgrades | Retool | [Perform security updates and scheduled release upgrades](/self-hosted/retool-managed/quickstart#patch-updates-and-release-upgrades) of self-hosted Retool. |
| Deployment health | Retool | [Monitor the health](/self-hosted/retool-managed/concepts/health-monitoring) of the instance. |
| Scaling | Retool | [Scale backend resources](/self-hosted/retool-managed/concepts/health-monitoring#deployment-scaling), such as CPU, memory and storage. |
| Enable optional features | Retool | [Configure optional Retool features](/self-hosted/retool-managed/concepts/architecture#configuration-options), such as Retool Database. |
| Supported configuration changes | Both | [Configure changes](/self-hosted/retool-managed/concepts/architecture#custom-configurations) and, if necessary, create necessary data stores. |
| Migrations | Both | [Migrate an existing Retool deployment](/self-hosted/retool-managed/quickstart#migrate-from-an-existing-instance). Migration options are dependent on each situation. Contact your Retool account manager to discuss. |
| Software observability | Customer | [Monitoring, testing, and maintenance](/apps/guides/observability/) of user-built Retool software, such as apps and workflows. |
| AWS account management | Customer | Manage ownership and costs related to the [AWS account](/self-hosted/retool-managed/quickstart#1-prepare-for-the-deployment). |
| User management | Customer | [Manage Retool users](/org-users/) who use and build software. |
| Secrets and environment variable handling | Customer | Securely handle and store [secrets and environment variables](/self-hosted/retool-managed/concepts/architecture#secrets-and-environment-variables), such as encryption keys. |
| Data sources (resources) | Customer | Connect your [data sources](/data-sources/) for use in Retool software. |
| SSO | Customer | Configure [single-sign on](/sso/) to authenticate users in your organization. |
| Restrict access to VPC resources | Customer | Prevent changes being made to VPC resources, such as the Amazon EKS cluster, used for the Retool instance. |
| Custom configuration options | Customer | Configure and maintain any [custom configuration options](/self-hosted/retool-managed/concepts/architecture#configuration-options), such as VPN access or PrivateLink. |