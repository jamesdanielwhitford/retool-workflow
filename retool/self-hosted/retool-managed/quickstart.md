# Retool-managed deployment quickstart

Learn about the fundamental concepts of Retool-managed, self-hosted deployments.

Retool-managed, self-hosted deployments are available for invoiced customers. Contact your Retool account manager to learn more.

A Retool-managed, self-hosted deployment is a customer-owned VPC hosted on [Amazon Web Services](https://aws.amazon.com) (AWS) that contains a Retool-managed [self-hosted](/self-hosted/) instance. This provides your organization with a fully self-hosted deployment but without the overhead of setup and maintenance. You retain full ownership of, and control over, your data, encryption keys, access, and network infrastructure.

Retool-managed, self-hosted deployments are best suited for organizations that:

-   Are unable to use Retool Cloud (e.g., compliance restrictions)
-   Do not have the resources to maintain a self-hosted deployment (e.g., a limited DevOps team)

Retool uses an [Infrastructure as Code](https://en.wikipedia.org/wiki/Infrastructure_as_code) approach to programmatically configure Retool-managed, self-hosted deployments. This ensures your deployment is created exactly as needed and with as little intervention as possible.

## Overview

A Retool-managed, self-hosted deployment consists of two _infrastructure layers_:

-   The [support layer](#support-layer) represents the foundation of a deployment.
-   The [services layer](#services-layer) represents the resources for the self-hosted instance.

You have full ownership and control over every aspect of a deployment. Retool only has access to what's required for managing the self-hosted instance.

Loading diagram...

### Support layer

The [support layer](/self-hosted/retool-managed/concepts/architecture#support-layer) represents the core resources needed for a deployment, such as:

-   The VPC on which the instance runs.
-   Secrets used by the instance, such as encryption keys and environment variables.
-   Access management configuration that governs what Retool has access to, such as IAM policies.
-   External network configuration for users to access the instance, such as DNS and VPN networking.

This layer is configured in such a way that Retool can securely access the VPC to manage the self-hosted instance without access to the rest of your infrastructure or data.

Retool does not create or configure the support layer directly. This is by design to ensure that Retool has no access to your external infrastructure and data. Instead, Retool works with you to create this layer automatically with a 1-click CloudFormation template.

The VPC includes the Runner VM: a dedicated service that receives instructions from Retool—such as performing an update—and then executes them on the Retool-managed, self-hosted instance.

### Services layer

The [services layer](/self-hosted/retool-managed/concepts/architecture#services-layer) reresents the resources for the self-hosted instance, such as the Kubernetes cluster, databases, and internal network configuration. Retool manages most of these resources for you.

Retool can only interact with your instance via the Runner VM, which operates in the support layer.

## Deployment process

Retool works with you throughout the entire deployment process. In general, there are four steps to deploy the instance:

1.  [Prepare for the deployment](#1-prepare-for-the-deployment). Retool works with you to prepare the right configuration for the deployment.
2.  [Create the support layer](#2-create-the-support-layer). You set up the deployment's service layer on AWS using resources and guidance from Retool.
3.  [Create the services layer](#3-deploy-the-services-layer). Retool creates the services layer and configures the instance.
4.  [Enable access](#4-enable-access). You update the DNS configuration so network traffic can route to the instance, giving users access and completing the deployment.

A Retool-managed, self-hosted deployment can be completed within 24 hours if all information is provided and tasks completed as soon as they're needed.

### 1\. Prepare for the deployment

At the beginning of the process, Retool asks you about your deployment preferences, such as:

-   The AWS region in which to deploy.
-   The instance domain.
-   If you need to migrate from an existing instance.
-   Whether you need to make any [custom configuration](/self-hosted/retool-managed/concepts/architecture#configuration-options) changes.

As part of the preparation, you create a new AWS account that's solely used for the deployment.

### 2\. Create the support layer

Once preparation is complete, Retool produces a CloudFormation template for you. This is shared with your AWS admin as a 1-click install link that starts the CloudFormation stack setup on AWS.

Once your admin populates AWS Secrets Manager with encryption keys and environment variables, they use the template to perform the setup process. Once complete, the services layer can then be created.

### 3\. Deploy the services layer

The Runner VM automatically creates the resources that make up the service layer, such as the EKS cluster and PostgreSQL databases. This process is fully automated using instructions provided by Retool.

### 4\. Enable access

With the instance deployed and running, the final step is to configure the deployment's DNS records using the information provided by Retool so that it can be accessed by users. If you've requested additional network options for use with the instance, Retool can also provide guidance but cannot configure them directly.

## Patch updates and release upgrades

For deployments with multiple environments (e.g., staging), Retool may update these a few days prior to the production environment to avoid disruption.

Retool manages all updates and upgrades for your deployment. Your instance runs the latest [stable release](/releases/stable/) by default and kept up-to-date with security patches.

All services used by the instance, such as Amazon RDS for PostgreSQL, follow the officially maintained or long-term support (LTS) release cycle and are kept up-to-date. This includes updating to a newer LTS release once the current one reaches its end-of-life.

## Migrate from an existing instance

Retool can help customers migrate from an existing Retool Cloud or self-hosted instance to a Retool-managed, self-hosted deployment.

### Retool Cloud

Customers on the Enterprise plan with a Retool Cloud organization can request a migration to a Retool-managed, self-hosted deployment. To arrange a migration, contact your Retool account manager.

### Self-hosted

As self-hosted migrations involve customer data, Retool can only provide guidance and cannot export or import instance data for you.

Customers on the Enterprise plan with a self-hosted Retool instance can request a migration to a Retool-managed, self-hosted deployment. This is a three-part process:

1.  Retool works with you to deploy a new Retool-managed, self-hosted instance but not configure DNS records.
2.  You export your existing instance's storage database and restore it to the new instance.
3.  Once restored, you then configure DNS records to enable access.