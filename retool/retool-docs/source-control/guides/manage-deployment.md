# Manage Source Control deployments

Learn how to manage and monitor Source Control deployments on your self-hosted Retool instance.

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

The Deployment Dashboard is available on [Self-hosted Retool](/self-hosted/) v2.97 or later. Source Control with GitHub and GitLab, including the Deployment Dashboard, is also available on Retool Cloud.

Organizations that use [Source Control](/source-control/)—a branch-based workflow for managing and deploying changes to Retool apps—can use the Deployment Dashboard to view the status and details of deployments, download logs for further information, and manually deploy the latest changes.

## View Source Control deployments

The Deployment Dashboard contains the following details about the most recent deployments (up to 100) for your self-hosted instance.

| Detail | Description |
| --- | --- |
| Status | Whether the deployment was successful or failed. |
| Commit | Specific commit SHA on the main branch of the Source Control repository that is deployed. |
| Triggered by | Whether the deployment was triggered automatically by Retool or manually by a user. |
| Started at | Date and time that the deployment started. |
| Duration | Total time for the deployment to run. |
| Logs | Downloadable log file for the deployment. |

![Viewing deployments](https://docs.retool.comhttps://docs.retool.com/assets/images/19c731b7-5fe4-4457-b7a8-220d543f2a91-803906837fe9aee3b90c3aa81d348423.png)

## Source Control status

The Deployment Dashboard also includes details about your instance's Source Control configuration. You can review the current configuration, test the connection to the source control management (SCM) provider, or edit the configuration.

## Full and Partial deployments

The **Deploy** section displays the commit SHA that is currently deployed.

Admin users can manually trigger **Full deployments** by clicking **Deploy latest**. This syncs the latest state of all protected elements in your remote repository's main branch to Retool.

![Full deployment](https://docs.retool.comhttps://docs.retool.com/assets/images/f053776d-6100-44e1-b87d-f56777cc5a7c-61a8eb1bf42526434d3c09dd82ec2e1d.png)

Retool uses the jobs runner to poll for changes in your remote repository's main branch every 10 seconds. If any changes are detected, Retool automatically kicks off a **Partial deployment** to sync updated elements to Retool.

![Partial Deployment](https://docs.retool.comhttps://docs.retool.com/assets/images/153667bd-c809-4005-842d-c5c7368126b0-2edc61f3b8e3a0cf7b2ffa28168d6c49.png)