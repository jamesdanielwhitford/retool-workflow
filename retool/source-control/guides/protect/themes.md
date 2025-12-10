# Protect themes with Source Control

Learn how to protect and sync themes using Source Control.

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

Using protected themes in Source Control, you can safely replicate [organization-level theme configurations](/apps/guides/presentation-styling/themes) across multiple instances of Retool. You can use protected themes with any of Retool's supported source control management (SCM) providers:

-   [GitHub](/source-control/tutorials/github)
-   [GitLab](/source-control/tutorials/gitlab)
-   [AWS CodeCommit](/source-control/tutorials/aws-codecommit)
-   [Bitbucket](/source-control/tutorials/bitbucket)
-   [Azure Repos](/source-control/tutorials/azure-repos)

Protected themes work similarly to protected apps or resources, with a few key differences. Keep in mind the following considerations:

-   _Themes cannot be deleted or renamed._ Protected themes cannot be renamed or deleted. You must unprotect themes before making deletions or name changes.
-   _Changes are branchless._ Unlike with Retool apps, you do not create a branch from which to make changes. Instead, you create a pull request from the theme IDE after you make changes.

## Prerequisites

Before you configure protected themes, you must set up your [Source Control](/source-control/) provider.

## Protect themes

To protect a theme and start tracking its changes, you need to merge an initial commit for the theme to your remote repository. Complete the following steps.

1.  Navigate to an organization-level theme and select **Protect theme** from the menu `•••`.
2.  Confirm by clicking the **Protect theme** button. At this point Retool creates a new branch on your SCM provider.
3.  Click the **Open pull request** button. You'll be redirected to your SCM provider to create an initial commit for the theme. This commit contains a JSON file with configuration details for your theme. Themes are not protected until your repository contains the JSON file from your initial commit.
4.  Create the pull request and merge the commit. After you merge this commit, the theme syncs to all other instances.

The following example shows this process using GitHub as the SCM.

## Edit protected themes

When you edit a protected theme, you must click **Save** and click the **Open PR** button next to the theme to commit your changes. Follow your source control workflow to merge the pull request. After it’s merged, you’ll see the theme in all your instances, with the theme updated as necessary.

While protected themes are managed using source control, you do not create a separate branch on which to make changes.

## Unprotect themes

Use the same process to unprotect a theme as you did to [protect it](#protect-themes).

A theme must be unprotected before you can delete it or rename it.