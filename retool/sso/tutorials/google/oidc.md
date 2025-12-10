# Configure Google OIDC SSO

Learn how to set up Google SSO with OpenID Connect (OIDC).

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

Follow this guide to configure Google SSO using OpenID Connect (OIDC). Refer to the [Sign in with Google](/sso/tutorials/google/google-sign-in) to configure SSO using Sign in with Google.

## Requirements

To configure Google OIDC SSO, you must:

-   Have admin permissions on Retool Cloud or permissions to add environment variables on self-hosted Retool instances.
-   Have permissions to create a Google OAuth Client.

## 1\. Create a Google OAuth Client ID

Go to your [Google Developer Console](https://developers.google.com/identity/gsi/web/guides/get-google-api-clientid) and create an **OAuth client ID**.

If you are asked to configure an OAuth consent screen, select **Internal**. Configure the app as a **Web application** and enter `https://retool.your-company.com/oauth2sso/callback` under **Authorized redirect URIs > URIs**.

Save your **Client ID** and **Client secret**.

## 2\. Configure settings in Retool

Google requires the URL parameters `access_type=offline` and `prompt=consent` to obtain refresh tokens, so you should include these in your Auth URL variable.

Configure SSO settings in Retool.

When possible, use the Settings UI to configure SSO for a more streamlined setup. Existing environment variables pre-populate in the Settings UI, which you can override or preserve. Some settings are only available as environment variables.

### SSO settings

On Retool Cloud and self-hosted Retool versions 3.16 and later, enter settings on **Settings > Single Sign-On (SSO)**.

| Setting | Example |
| --- | --- |
| Client ID | 22222222222-dq62o6pidgmgrem34fb07klc8qa1308t.apps.googleusercontent.com |
| Client secret | xxxxxxxxxxxxxxxxxxxxxxxxxxxx |
| Scopes | openid email profile [https://www.googleapis.com/auth/userinfo.profile](https://www.googleapis.com/auth/userinfo.profile) |
| Auth URL | `https://accounts.google.com/o/oauth2/v2/auth?access_type=offline&prompt=consent` |
| Token URL | `https://oauth2.googleapis.com/token` |
| Email key | idToken.email |
| First name key | idToken.given\_name |
| Last name key | idToken.family\_name |

### Environment variables

On self-hosted Retool versions earlier than 3.16, configure the following [environment variables](/self-hosted/reference/environment-variables/#authentication).

| Environment variable | Example |
| --- | --- |
| `CUSTOM_OAUTH2_SSO_CLIENT_ID` | `22222222222-dq62o6pidgmgrem34fb07klc8qa1308t.apps.googleusercontent.com` |
| `CUSTOM_OAUTH2_SSO_CLIENT_SECRET` | `xxxxxxxxxxxxxxxxxxxxxxxxxxxx` |
| `CUSTOM_OAUTH2_SSO_SCOPES` | `openid email profile https://www.googleapis.com/auth/userinfo.profile` |
| `CUSTOM_OAUTH2_SSO_AUTH_URL` | `https://accounts.google.com/o/oauth2/v2/auth?access_type=offline&prompt=consent` |
| `CUSTOM_OAUTH2_SSO_TOKEN_URL` | `https://oauth2.googleapis.com/token` |
| `CUSTOM_OAUTH2_SSO_JWT_EMAIL_KEY` | `idToken.email` |
| `CUSTOM_OAUTH2_SSO_JWT_FIRST_NAME_KEY` | `idToken.given_name` |
| `CUSTOM_OAUTH2_SSO_JWT_LAST_NAME_KEY` | `idToken.family_name` |

You can also configure an access token refresh time. Google's tokens expire after one hour. By default, Retool's integration refreshes tokens older than two hours. This means it's recommended to set `CUSTOM_OAUTH2_SSO_ACCESS_TOKEN_LIFESPAN_MINUTES` to refresh the tokens more frequently.

```
CUSTOM_OAUTH2_SSO_ACCESS_TOKEN_LIFESPAN_MINUTES=45
```