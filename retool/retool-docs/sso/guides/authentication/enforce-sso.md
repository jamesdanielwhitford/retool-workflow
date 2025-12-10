# Enforce SSO

Learn how to disable Retool's standard authentication and require SSO authentication.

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

You can disable Retool's built-in authentication method (email address and password) and require that all users log in using SSO credentials.

### Cloud-hosted organizations

Cloud-hosted Retool organizations must configure and test SSO before enabling this setting. Disabling Retool's standard authentication can lock all users out of your organization.

Navigate to your organization's [Single Sign On (SSO)](https://login.retool.com/auth/login?source=docs&redirectOnLogin=settings/custom-sso) settings and toggle **Disable Login with Email and Password**.

![Disable standard authentication and enforce SSO.](https://docs.retool.comhttps://docs.retool.com/assets/images/configure-sso-49b345758c731cc7beb5c3f130e76b20.png)

### Self-hosted organizations

Set the `DISABLE_USER_PASS_LOGIN` [environment variable](/self-hosted/reference/environment-variables/#disable_user_pass_login) and restart your deployment.