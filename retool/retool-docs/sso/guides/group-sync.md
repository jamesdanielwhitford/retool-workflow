# Configure group syncing and role mapping

Learn how to configure group syncing and role mapping for SSO.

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

Group sync and role mapping modify group memberships on subsequent logins. During initial configuration, test group sync and role mapping on a non-admin user or verify that a separate admin can log in with an alternate authentication method to avoid losing admin access.

Retool can sync groups from your SSO provider for authorization. The approach you use depends on your configured SSO provider.

| Provider | Supported group sync methods |
| --- | --- |
| [Sign in with Google](/sso/tutorials/google/google-sign-in) | [LDAP Google Group sync](/sso/guides/group-sync/google-groups) |
| [Google OIDC](/sso/tutorials/google/oidc) |  |
| [Okta OIDC](/sso/tutorials/okta/oidc) | [Role mapping](/sso/tutorials/okta/oidc#role-mapping-with-okta-group-claims) |
| [OneLogin OIDC](/sso/tutorials/onelogin) | [Role mapping](/sso/tutorials/custom/oidc#role-mapping) |
| [Auth0 OIDC](/sso/tutorials/auth0) | [Role mapping](/sso/tutorials/custom/oidc#role-mapping) |
| [Microsoft Entra ID OIDC](/sso/tutorials/microsoft-entra-id/oidc) | [Role mapping](/sso/tutorials/microsoft-entra-id/oidc#optional-settings) |
| [Generic OIDC](/sso/tutorials/custom/oidc) | [Role mapping](/sso/tutorials/custom/oidc#role-mapping) |
| [Okta SAML](/sso/tutorials/okta/saml) | [SAML group sync and role mapping](/sso/guides/group-sync/saml-group-sync), [SCIM provisioning](/sso/guides/scim-user-provisioning) |
| [OneLogin SAML](/sso/tutorials/custom/saml) | [SAML group sync and role mapping](/sso/guides/group-sync/saml-group-sync) |
| [Microsoft Entra ID SAML](/sso/tutorials/microsoft-entra-id/saml) | [SAML group sync and role mapping](/sso/guides/group-sync/saml-group-sync) |
| [Active Directory Federation Services SAML](/sso/tutorials/adfs) | [SAML group sync and role mapping](/sso/guides/group-sync/saml-group-sync) |
| [Generic SAML](/sso/tutorials/custom/saml) | [SAML group sync and role mapping](/sso/guides/group-sync/saml-group-sync), [SCIM provisioning](/sso/guides/scim-user-provisioning) |

## Group sync

If your groups are named the same in your IdP and Retool, group syncing happens automatically when users log in. For example, if you have an OIDC group claim of **Engineers** and a Retool group named **Engineers**, the users in the OIDC group are automatically added to the Retool group on login.

Group syncing occurs when users log in, so if you change groups in your IdP, users need to log out and in again for changes to be reflected. OIDC groups are created in Retool automatically. You assign group membership in your IdP. Manual edits to group memberships are overwritten with IdP groups on subsequent logins, so manual editing is not recommended.

## Role mapping

To map the groups from your IDP to differently named groups in Retool, use role mapping. For example, if your LDAP/SAML group claim is **Admins** and in Retool the corresponding group is **RetoolAdmins**, you can map groups so members of the **Admins** group are added to the **RetoolAdmins** group on login.

Role mapping occurs when users log in, so if you change groups in your IdP, users need to log out and in again for changes to be reflected. OIDC groups are created in Retool automatically. Editing Retool group membership in Retool is disabled. You assign group membership in your IdP.

With [SCIM provisioning](/sso/guides/scim-user-provisioning), groups are pushed automatically from your IdP to Retool using API requests. This means you can push group membership on an automated schedule or manually from your IdP.

SCIM calls specific API endpoints to add users to groups, remove users from groups, and create groups.

SCIM matches groups by name, so user groups in your IdP and Retool need to have the same name. You can map a group name to one of Retool's 4 default groups (**Admin**, **Viewer**, **Editor**, **All Users**).

SCIM requires your Retool instance is open to API requests from your IdP. You should add your IdP's IP addresses to your instance’s allowlist.

### Role mapping and Spaces

If you use [Retool Spaces](/org-users/tutorials/spaces), you may want to namespace your IdP groups by Space if they're in the same IdP instance. For example, if you have distinct engineering teams building apps in different spaces, Retool recommends splitting "Engineering" into "Engineering - Treasury" and "Engineering - Issuing" IdP groups for your Treasury and Issuing Spaces.