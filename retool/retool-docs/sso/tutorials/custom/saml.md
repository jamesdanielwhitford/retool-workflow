# Configure SSO with SAML authentication

Learn how to configure SSO with providers using SAML.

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

Retool Cloud and Self-hosted Retool deployments support [Okta](/sso/tutorials/okta/saml), [Microsoft Entra ID](/sso/tutorials/microsoft-entra-id/saml), [Active Directory Federation Services](/sso/tutorials/adfs), and other SAML SSO providers.

If you don't use Okta or Active Directory, use the following steps to configure your SAML identity provider service.

## 1\. Set your Entity ID in Retool

### Retool Cloud

By default, Retool uses the Entity ID `https://tryretool.com`.

### Self-hosted Retool

Add the following [environment variable](/self-hosted/reference/environment-variables/#domains) to your `docker.env` file, replacing `retool.yourcompany.com` with your domain. Note: adding a new environment variable requires restarting the container for it to take effect.

```
DOMAINS=retool.yourcompany.com
```

## 2\. Configure your Identity Provider

You should reference the provided documentation from your identity provider to complete its setup. However, you will likely be asked to supply values for the **Sign on URL** and **Reply URL** fields. Use the following pattern, replacing `example.retool.com` with the **Entity ID** you supplied in step 1:

### Retool Cloud

-   Sign on URL: `https://example.retool.com/api/saml/login`
-   Reply URL: `https://example.retool.com/api/saml/login`

### Self-hosted Retool

-   Sign on URL: `https://example.retool.com/saml/login`
-   Reply URL: `https://example.retool.com/saml/login`

## 3\. Match user attributes and claims

Retool requires exactly the following attributes to be asserted for each user on login:

-   `email`: The identifier for a user
-   `firstName`: The user's first name
-   `lastName`: The user's last name

## 4\. Assign users access to Retool

Use your identity provider to assign users to have access to login to Retool.

## 5\. Configure Retool with the Identity Provider Metadata

Export the metadata to an XML file from your identity provider and copy it. There's usually a button to trigger a download from your IdP dashboard. Additionally, you can often find this data by navigating to `https://your.identityprovider.com/federationmetadata/2007-06/federationmetadata.xml`.

You can configure Retool with the IdP metadata in the dashboard for Retool Cloud, or with the [SAML IDP METADATA](https://docs.retool.com/sso/reference/environment-variables.mdx#saml_idp_metadata) environment variable on self-hosted deployments. To use the dashboard, log in to Retool as an admin user.

On Retool Cloud, go to **Settings > Single Sign-On (SSO)**, select **SAML SSO**, and paste the XML file contents to the **Identity Provider Metadata** field. On self-hosted deployments, this setting is on **Settings > Advanced**.

![Configuring Identity Provider Metadata in Retool](https://docs.retool.comhttps://docs.retool.com/assets/images/a29c14c-idp_metadata-57cad746e68c7035bfce11b976eae3e2.png)

## 6\. Test the connection

Once you've configured your settings, click **Save Changes**. To test the integration and its settings, click the **Test Connection** button.

This triggers a simulation of the SSO flow that ensures that the proper groups are mapped, the right user metadata is sent from your identity provider, and the integration works seamlessly. Clicking the **Test Connection** button does not change the current user's permission groups, and you won't be locked out if SSO is misconfigured.

After Retool tests the connection, a new tab opens and displays the **Connection Status**, **Issues Detected**, and **Connection Details**. If there are any issues, this page displays warnings and recommendations to resolve them. You can see the full response from the SSO provider in the **Connection Details** section.

Once you are satisfied with your configuration, log out of Retool and log back in using SSO to test the flow yourself.

If you use a self-hosted deployment and updated your environment variables, restart your Retool instance.