# Source Control quickstart

Learn about the fundamental concepts of Source Control for managing changes in Retool.

| Source Control Availability |
| --- |
| Cloud | Generally Available | 
-   enterprise

 |
| Self-hosted Edge 3.33 or later | Generally Available | 

-   enterprise

 |
| Self-hosted Stable 3.33 or later | Generally Available | 

-   enterprise

 |

This guide serves as an introduction to Source Control. It covers many of the concepts and terminology you would come across when using version control to manage apps, workflows, and more. After reading this page, you should have a good understanding of the fundamentals for using Source Control.

## Introduction

Source Control enables organizations to manage changes using remote source control management (SCM) providers, such as GitHub, GitLab, AWS CodeCommit, Bitbucket, and Azure Repos. Using this distributed approach, your users can:

-   Protect changes to apps, workflows, queries, resources, and themes.
-   Work collaboratively on apps.
-   Review changes using [Toolscript](/source-control/concepts/toolscript)—a readable, JSX-like markup language.
-   Sync changes across [multiple instances](/source-control/concepts/multi-instance-development).

## Version control and protection

Source Control provides a distributed approach to managing your organization using a remote repository. Users can check in (protect) apps, workflows, queries, resources, and themes. Once protected, all changes are made on branches. Users can create multiple branches and work collaboratively on changes.

All of this occurs within Retool. Reviewers then use the source control provider (e.g., GitHub) to review the pull request. Once merged, Retool deploys the changes automatically.

### 1\. Protect an app

### 2\. Create a branch

### 3\. Commit changes and create pull request

## Monitor deployment status

The Deployment Dashboard provides details about recent deployments triggered by Source Control. It includes details about your instance's Source Control configuration.

![Viewing deployments](https://docs.retool.comhttps://docs.retool.com/assets/images/19c731b7-5fe4-4457-b7a8-220d543f2a91-803906837fe9aee3b90c3aa81d348423.png)

As with any version control system, you can roll back changes by reverting to an earlier commit.

## Collaborate on app changes

[Collaborative branches](/source-control/guides/collaborative-branches) enables multiple users to make app changes on the same branch.

## Get started

Set up Source Control using a supported SCM provider.

[

## AWS CodeCommit

](/source-control/tutorials/aws-codecommit)

[

## Azure Repos

](/source-control/tutorials/azure-repos)

[

## BitBucket

](/source-control/tutorials/bitbucket)

[

## GitHub

](/source-control/tutorials/github)

[

## GitLab

](/source-control/tutorials/gitlab)