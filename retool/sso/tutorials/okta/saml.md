# Configure Okta SAML SSO

Learn how to configure SSO using Okta SAML.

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

To configure Okta SAML SSO, you must:

-   Be in **Admin** mode in Okta.
-   Have group names that match exactly between Okta and SAML.
-   Have admin permissions in Retool.
-   For organizations on Retool Cloud, the ability to create a custom SAML application.

## Configuration

### Self-hosted deployments

1.  In your Okta admin dashboard, click **Add Application**.
2.  Search for `Retool` and follow the wizard.
3.  Navigate to the Okta application you created. Click on the **Sign On** tab, then **Actions > View IdP Metadata** in the **SAML Signing Certificates** section.
4.  Save the page as an XML file. Consult Okta's documentation to confirm how to [view the IdP metadata](https://support.okta.com/help/s/article/Location-to-download-Okta-IDP-XML-metadata-for-a-SAML-app-in-the-new-Admin-User-Interface?language=en_US).
5.  Copy the contents of the XML file and log in to your Retool instance. Go to the **Single-Sign On (SSO) > Custom SSO** settings, select **SAML SSO**, and paste the XML file contents to the **Identity Provider Metadata** field.
6.  If not set already, [assign your app to your user](https://help.okta.com/en-us/content/topics/provisioning/lcm/lcm-assign-app-user.htm) in Okta.

### Retool Cloud

1.  Create a [custom SAML application](https://help.okta.com/oag/en-us/Content/Topics/Access-Gateway/add-app-saml-pass-thru-add-okta.htm) in Okta. Use the following settings.

| Setting | Value |
| --- | --- |
| Single sign-on URL | `<your-org-domain>/api/saml/login` |
| Audience URI (SP Entity ID) | `your-org-domain-without-https` |
| `firstName` attribute | `user.firstName` |
| `lastName` attribute | `user.lastName` |
| `email` attribute | `user.email` |

2.  In the **Feedback** tab, check **I'm a software vendor. I'd like to integrate my app with Okta**.
3.  In your app's settings, go to the **Sign On** tab. Under **SAML Signing Certificates** > **SHA-2**, click **Actions** > **View IdP metadata**.
4.  Copy the contents of the XML file and log in to Retool. Go to the [Single-Sign On (SSO) settings](https://login.retool.com/auth/login?source=docs&redirectOnLogin=settings/custom-sso), select **SAML SSO**, and paste the XML file contents to the **Identity Provider Metadata** field.
5.  On the same page, enter `firstName` and `lastName` in the **Attributes** section.
6.  In your Okta app under **Assignments**, assign users or groups to your app.

![IdP Metadata XML field in Settings](https://docs.retool.comhttps://docs.retool.com/assets/images/1e7952b118f1cef2e43e65bd38222a12-1800-c934d216c8f35974f2a6e65938d6f901.jpg)

## Test the connection

Once you've configured your settings, click **Save Changes**. To test the integration and its settings, click the **Test Connection** button.

This triggers a simulation of the SSO flow that ensures that the proper groups are mapped, the right user metadata is sent from your identity provider, and the integration works seamlessly. Clicking the **Test Connection** button does not change the current user's permission groups, and you won't be locked out if SSO is misconfigured.

After Retool tests the connection, a new tab opens and displays the **Connection Status**, **Issues Detected**, and **Connection Details**. If there are any issues, this page displays warnings and recommendations to resolve them. You can see the full response from the SSO provider in the **Connection Details** section.

Once you are satisfied with your configuration, log out of Retool and log back in using SSO to test the flow yourself.

If you use a self-hosted deployment and updated your environment variables, restart your Retool instance.