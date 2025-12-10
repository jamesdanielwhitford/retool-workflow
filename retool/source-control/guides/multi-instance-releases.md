# Multi-instance releases

Learn how to create and manage releases across instances

| Multi-Instance Releases Availability |
| --- |
| Self-hosted Edge 3.252 or later | Public beta | 
 |
| Self-hosted Stable Q4 2025 |

Self-hosted organizations can manage the releases of [protected apps](/source-control/guides/protect/apps) across multiple deployment instances. You can specify which release version of an app is available on each deployment that's configured with [Source Control](/source-control/). This is particularly useful if you want to test a newer version of an app on a specific instance first.

You can also programmatically manage multi-instance releases and manifests using the [Retool API](/api/). Refer to the **Source Control** section of the Retool API reference for complete API documentation.

## Overview

Multi-instance releases makes use of release _artifacts_ and _manifests_ to manage app releases across instances.

-   Each app release has its own artifact. This represents a snapshot of the app at the time of release. These are stored in the `dist/apps/<app-uuid>/<release-version>.zip` directory of the Source Control repository.
-   Each instance has its own release manifest. Each manifest file contains a list of app UUIDs and the release that is made available for the instance. These are stored in the `manifests/` directory of the Source Control repository.

Example repository structure

```
.├─ .retool/│   └─ protected-apps.yaml├─ apps/│   ├─ app1|   |   ├─ 0.1.0.zip|   |   ├─ 0.2.0.zip|   |   └─ ...│   ├─ app2│   └─ ...├─ dist/│   └─ apps/│       ├─ app1-uuid│       ├─ app2-uuid│       └─ ...└─ manifests/    ├─ dev.yaml    └─ prod.yaml
```

As with protected apps, you do not directly modify files within the repository. You create and manage multi-instance releases using the Retool UI or, optionally, using the Retool API.

## Demo

Watch the following videos that demonstrate how to create and manage manifests and releases.

### Create a manifest

### Create a release

## Requirements

To use multi-instance releases:

-   You must be using Source Control to protect apps.
-   Each instance must be running self-hosted Retool 3.252 or later.
-   The Source Control configuration must be the same across all instances, such as source control provider, repository, and branch.
-   Enable **Multi-instance releases: public beta** in your organization's **Settings > Beta** page. If you want to also use the Retool API to programatically manage multi-instance releases, also enable **Multi-instance releases: public API**.

## 1\. Create a manifest

Each instance needs its own manifest file stored in the `manifests/` directory of the Source Control repository. The manifest determines the version of the app that is published on the instance. You create and manage manifests in your organization's **Source Control** settings.

To create a manifest:

1.  Navigate to your organization's **Settings > Source Control** page.
2.  Click **Create manifest** in the **Releases** pane.
3.  Enter a name to use for the manifest.
4.  Click **Create branch with release manifest**. Retool then creates a branch and commits the new manifest to it.
5.  Click **Open pull request** to start a new pull request.

## 2\. Select the manifest for an instance

A manifest determines which app releases to publish on an instance. You assign each manifest to each instance. To configure an instance to use a specific manifest:

1.  Sign in to a specific instance (e.g., `dev`).
2.  Navigate to **Settings > Source Control**.
3.  Click **Edit config** in the **Releases** pane on the right.
4.  Select the manifest to associate with the instance (e.g., `dev`).

![](https://docs.retool.comhttps://docs.retool.com/assets/images/OGp4rOIr-67ff6bd27a56bd2b70c70088305c8d25.png)

Once complete, the instance will then publish the release versions associated with the manifest. For example:

| Instance | Manifest |
| --- | --- |
| Development | `dev` |
| User testing | `uat` |
| Production | `prod` |

In the example above, apps defined in the `dev` manifest are published accordingly to the **Development** instance.

## 3\. Create a release

To create a new release, open the app for which to create a release in **View** mode—you cannot create a release whilst editing an app.

1.  Click the **Releases** button in the status bar. Note that the button displays the release version currently open. If there have not been any previous releases, the app uses `latest` (current working version).
2.  Click **Create new** to create a version for release. Retool uses [Semantic Versioning](https://semver.org/) and automatically increments the version number based on your selection of **Major**, **Minor**, or **Patch** versioning.
3.  Click **Create release PR** to create a branch and pull request for the release.
4.  Confirm that you want to create a branch and release artifact for the new release. Check that the version and description information is correct, then click **Create branch with release artifact**.
5.  Click **Open pull request** to begin opening a PR with your source control provider.

The new release is only available once the pull request has merged and its changes deployed. Click the **Releases** button in the status bar once this has been completed to view app releases to see the new release available.

![](https://docs.retool.comhttps://docs.retool.com/assets/images/frbFZ7Rb-ce4c5aff228b0580357898568baabe47.png)

## Manage releases

There are two ways with which you can manage releases:

-   View and manage the deployment of all app releases in the **Releases** tab of the **Source Control** settings page.
-   View and manage the deployment of individual app releases in the **Releases and history** modal.

### View and manage all apps

You can manage multi-instance app releases and manifests from the **Source Control** settings page. The **Releases** tab is a graphical interface for managing all release manifests. It contains a list of all protected apps, and the release version deployed to each instance. Each column corresponds to each instance that uses multi-instance releases.

![View and manage all apps.](https://docs.retool.comhttps://docs.retool.com/assets/images/Aq2GTRGi-d9fee203f221e4306d659da664bf8f2d.png)

To change the deployed release version of an app for any instance:

1.  Click on the version number in the column and select the release to use. You can make multiple changes, if required.
2.  Click **Review** to review and confirm the changes.
3.  Click **Create pull request** to start a new pull request.

![](https://docs.retool.comhttps://docs.retool.com/assets/images/e5TiDu8T-fb8569aef0b697af4a3c0c1721a981c5.png)

### View and manage an individual app and its releases

Similar to creating a new release, you can use the **Releases and history** modal to manage the release deployment across instances. To deploy a release:

1.  Click **•••** to open the contextual menu for the release you want to deploy.
2.  Select the instance in the **Publish release** sub-menu. All instances with a manifest are automatically listed.

![](https://docs.retool.comhttps://docs.retool.com/assets/images/KRW3L1yb-0aadef107d202941187dceaa4c79d936.png)

### Patch a release with a hotfix

Only one hotfix branch can be created for each `major.minor` release version at a time.

You can create a _hotfix_ to perform a patch update of an app release. This process creates a collaborative hotfix branch based on the selected release for users to make changes. A hotfix enables you to patch any `major.minor` release version without needing to unprotect it first.

Once you complete a hotfix, a patch release is created and made available.

To create a hotfix branch:

1.  Click the **Releases** button in the status bar.
2.  Find the release to patch.
3.  Click **•••** to open the contextual menu and select **Create hotfix**.

![](https://docs.retool.comhttps://docs.retool.com/assets/images/create-hotfix-f1338f7e42f2a4a58aefa4f64d23b71f.png)

After you complete the necessary changes on the hotfix branch, create a new release:

1.  Open the **Releases and History** pane in the left toolbar.
2.  Provide a description of the changes made on the hotfix branch and click **Create patch release PR**.
3.  Confirm that you want to create a release artifact for the patch release.