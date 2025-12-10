# Restrict SSO domains

Learn how to restrict SSO authentication to a list of approved domains.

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

You can restrict SSO authentication so that only users with email addresses from these domains are allowed. Separate multiple domains with commas.

On self-hosted deployments, this setting also disables username and password login. It is set using the `RESTRICTED_DOMAIN` [environment variable](/self-hosted/reference/environment-variables/#restricted_domain).

### Cloud-hosted organizations

1.  Navigate to your organization's [Single Sign On (SSO)](https://login.retool.com/auth/login?source=docs&redirectOnLogin=settings/custom-sso) settings.
2.  Select your configured SSO provider.
3.  Specify one or more domains as a comma-separated list.

### Self-hosted organizations

1.  Navigate to **Settings > Single Sign-on (SSO)**.
2.  Select your configured SSO provider.
3.  Specify one or more domains as a comma-separated list.

This setting [disables username and password login](/sso/guides/authentication/enforce-sso). It is also set using the `RESTRICTED_DOMAIN` [environment variable](/self-hosted/reference/environment-variables/#restricted_domain).

![Enable JIT user provisioning.](https://docs.retool.comhttps://docs.retool.com/assets/images/optional-7e02dfaa12832c719d8e1839b09756b8.png)