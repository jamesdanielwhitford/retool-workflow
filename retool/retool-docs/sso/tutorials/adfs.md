# Configure Active Directory Federation Services SAML SSO

Learn how to configure SSO with Active Directory Federation Services SAML.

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

Use the following guide to integrate Retool with Active Directory Federation Services 3.0.

## 1\. Create a relying party trust

Follow the [Relying Party Trust wizard](https://learn.microsoft.com/en-us/windows-server/identity/ad-fs/operations/create-a-relying-party-trust#to-create-a-claims-aware-relying-party-trust-manually) in Active Directory with the following settings.

1.  In **Select Data Source**, select **Enter data about the relying party manually**.
2.  In **Choose Profile**, select **AD FS profile**.
3.  In **Configure Certificate**, do not upload a certificate.
4.  In **Configure URL**, select **Enable support for SAML 2.0 WebSSO Protocol**. On Retool Cloud, enter `https://your-sso-url.retool/api/saml/login`. On self-hosted Retool, enter `https://your-sso-url.retool/saml/login`. Replace `your-sso-url` with your Retool single-sign on domain. This is often `retool.yourcompany.com`.
5.  In **Configure Identifiers**, add your single-sign on domain without the protocol as a **Relying party trust identifier**. For example, use `retool.yourcompany.com` instead of `https://retool.yourcompany.com`.
6.  Finish the wizard.

## 2\. Send LDAP attributes as claims

Follow the steps to [send LDAP attributes as claims](https://learn.microsoft.com/en-us/windows-server/identity/ad-fs/operations/create-a-rule-to-send-ldap-attributes-as-claims).

1.  On the **Choose rule type** page, select **Send LDAP Attributes as Claims**.
2.  On the **Configure claim rule** page, choose **Active Directory** as the attribute store. Fill in the following settings.

| LDAP Attribute | Outgoing Claim Type |
| --- | --- |
| Email addresses | `email` |
| Email addresses | AD FS 1.x Email address |
| Given Name | `firstName` |
| Surname | `lastName` |

3.  Select **Transform an Incoming Claim** and select the following settings.

| Setting | Value |
| --- | --- |
| Incoming claim type | AD FS 1.x Email Address |
| Outgoing claim type | Name ID |
| Outgoing claim ID format | Email |

4.  Select **Pass through all claim values** and save the settings.

## 3\. Configure Retool with IdP metadata

Export the metadata to an XML file from your IdP. There is usually a button to download this from your IdP dashboard. Additionally, you can often find this by navigating to `https://your.identityprovider.com/federationmetadata/2007-06/federationmetadata.xml`.\`

Copy the entire XML file to your clipboard and log in to Retool as an admin user.

-   **Self-hosted Retool**: Go to **Settings > Advanced**.
-   **Retool Cloud**: Go to **Settings > Single Sign-On (SSO)**, select **SAML SSO**, and paste the XML file contents to the **Identity Provider Metadata** field.

![Configure Retool with IdP metadata](https://docs.retool.comhttps://docs.retool.com/assets/images/d960f63-Screen_Shot_2021-02-19_at_7.30.03_PM-6493737f4e1da2cd4281286dfc167fa6.jpg)

## 4\. Test the connection

Once you've configured your settings, click **Save Changes**. To test the integration and its settings, click the **Test Connection** button.

This triggers a simulation of the SSO flow that ensures that the proper groups are mapped, the right user metadata is sent from your identity provider, and the integration works seamlessly. Clicking the **Test Connection** button does not change the current user's permission groups, and you won't be locked out if SSO is misconfigured.

After Retool tests the connection, a new tab opens and displays the **Connection Status**, **Issues Detected**, and **Connection Details**. If there are any issues, this page displays warnings and recommendations to resolve them. You can see the full response from the SSO provider in the **Connection Details** section.

Once you are satisfied with your configuration, log out of Retool and log back in using SSO to test the flow yourself.

If you use a self-hosted deployment and updated your environment variables, restart your Retool instance.