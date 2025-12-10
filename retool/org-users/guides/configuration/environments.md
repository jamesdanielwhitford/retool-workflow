# Configure resource environments

Learn how to create environments with different resource configurations for production and testing.

| Multiple Environments Availability |
| --- |
| Cloud | Generally Available | 
-   team
-   business
-   enterprise

 |
| Self-hosted Edge | Generally Available | 

-   team
-   business
-   enterprise

 |
| Self-hosted Stable | Generally Available | 

-   team
-   business
-   enterprise

 |

All Retool organizations on paid plans have _production_ and _staging_ environments:

-   Production is the default environment for Retool apps and cannot be removed or renamed.
-   Staging allows you to test apps without impacting production.

Administrators of Retool Cloud or self-hosted Retool organizations can create any number of separate environments to build, run, and test apps and workflows. All [administrators and editors](/permissions/guides#configure-access-rules-for-a-permission-group) can access and use these environments.

When you [configure a resource](#configure-environment-resources), you set the environments that resource is accessible in. This allows you to test apps with staging data and restrict access to production data. Environments differ from [versioning apps](/apps/guides/app-management/releases-history): apps function across environments. When you query a resource in an app, the resource's environments determine the data the app uses.

## Create an environment

Administrators create and manage environments for a Retool organization from the [Environments](https://login.retool.com/auth/login?source=docs&redirectOnLogin=settings/environments) settings. Click **Create new** to create an environment. All environment must have a unique name and display color.

![Creating a new environment](https://docs.retool.comhttps://docs.retool.com/assets/images/c93f20e-Screen_Shot_2022-03-29_at_10.24.21_AM-717e6614df33ea6491decf1a42c45c03.png)

## Configure environment resources

Multiple environments allow you to display and test against nonsensitive (non-production) data. You can set up connections to your data sources (e.g., database or API) and add environment-specific credentials within the same resource.

Each resource must be configured for your organization's default environment. New resources are configured for the default environment automatically.

To configure a resource for a specific environment:

1.  Select the **Resources** tab and click **Edit**.
2.  Add the appropriate resource credentials for each defined environment.

You don't need to configure a resource for every environment. Keep in mind that you cannot switch to an environment while editing an app if it hasn't been configured with a resource that is referenced by the app.

![Configuring environment resources](https://docs.retool.comhttps://docs.retool.com/assets/images/10c3b80-Screen_Shot_2022-03-29_at_10.27.26_AM-47df660f96660ef9c2d0226e34f16bbc.png)

### Configure permissions

Admins for organizations on the Business or Enterprise plan can configure different access levels to environment resources from **Settings > Permissions**. Learn more in the [permission groups documentation](/permissions/guides/configure-permission-groups).

## Switch environments

You can switch between environments configured with resources directly from the App IDE. Users with edit or admin access can also switch environments in preview mode. You cannot switch to an environment that is not configured with a required resource.

You can access resource settings and configure them for other environments by clicking **Edit** in the **Resource** field of a query.

Switching environments automatically reloads the app to use the appropriate resources and credentials. If your resource requires authentication, users must re-authenticate the first time they switch to a different environment. Retool then stores separate access tokens for each environment.

### Viewer environments

| End-User Environments Availability |
| --- |
| Cloud | Public beta | 
-   Available on all plans

 |
| Self-hosted Edge 3.36 or later | Public beta | 

-   team
-   business
-   enterprise

 |
| Self-hosted Stable 3.33 or later | Public beta | 

-   team
-   business
-   enterprise

 |

Users that have **Use** access to an app can switch between multiple environments from the Retool contextual menu in the lower-left corner.

This feature is not supported on Retool Mobile.

## Use specific environments across apps

Retool saves your most recently selected environment to your browser cache and automatically uses it the next time you open an app. For example, if you switch to a staging environment in one app, the next app you open automatically uses the same staging environment.

You can link directly to a Retool app and include the `_environment` [URL query parameter](/apps/guides/app-management/customize-app-urls) to automatically open it with a specified environment.

The default environment for Public Apps is production.

## Reference the selected environment

The `retoolContext` object contains the `environment` property that corresponds to the name of the environment currently in use. Use `{{ retoolContext.environment }}` to reference this anywhere you need to surface the environment in your app.