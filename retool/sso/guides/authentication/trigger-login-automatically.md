# Automatically trigger SSO authentication

Learn how to automatically trigger SSO authentication when a user navigates to your organization.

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

Retool can automatically prompt users to sign in with SSO and begin the OAuth 2.0 or SAML authentication flow.

### Cloud-hosted organizations

1.  Navigate to your organization's [Single Sign On (SSO)](https://login.retool.com/auth/login?source=docs&redirectOnLogin=settings/custom-sso) settings.
2.  Select your configured SSO provider.
3.  Toggle the **Trigger Login Automatically** setting.

### Self-hosted organizations

1.  Navigate to **Settings > Single Sign-on (SSO)**.
2.  Select your configured SSO provider.
3.  Toggle the **Trigger Login Automatically** setting.

You can also set one of the `TRIGGER_OAUTH_2_SSO_LOGIN_AUTOMATICALLY` or `TRIGGER_SAML_LOGIN_AUTOMATICALLY` [environment variables](/self-hosted/reference/environment-variables/#trigger_oauth_2_sso_login_automatically).

![Enable JIT user provisioning.](https://docs.retool.comhttps://docs.retool.com/assets/images/optional-7e02dfaa12832c719d8e1839b09756b8.png)