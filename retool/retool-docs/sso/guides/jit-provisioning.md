# Enable JIT user provisioning for SSO

Learn how to enable JIT user provisioning for SSO.

| Single Sign-On (SSO) Availability |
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

JIT user provisioning is optional, but recommended. When you enable this setting, Retool provisions user accounts when users sign in over SSO for the first time. This saves time for admins, who then don't need to manually invite users to Retool. The identity provider is still the source of truth and determines which users have access to Retool. Users must also still be granted access in the identity provider before an account is created in Retool.

### Cloud-hosted organizations

1.  Navigate to your organization's [Single Sign On (SSO)](https://login.retool.com/auth/login?source=docs&redirectOnLogin=settings/custom-sso) settings.
2.  Select your configured SSO provider.
3.  Toggle **Enable JIT user provisioning**.

### Self-hosted organizations

1.  Navigate to **Settings > Single Sign-on (SSO)**.
2.  Select your configured SSO provider.
3.  Toggle **Enable JIT user provisioning**.

If you're setting up SSO with Google, you also need to set the `DEFAULT_GROUP_FOR_DOMAINS` [environment variable](/self-hosted/reference/environment-variables/#default_group_for_domains).

![Enable JIT user provisioning.](https://docs.retool.comhttps://docs.retool.com/assets/images/optional-7e02dfaa12832c719d8e1839b09756b8.png)