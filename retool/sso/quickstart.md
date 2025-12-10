# SSO quickstart

Learn about the fundamental concepts of authenticating users in your Retool organization with single-sign on.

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

This guide serves as an introduction to single sign-on (SSO). It covers many of the concepts and terminology you would come across when configuring and authenticating with SSO. After reading this page, you should have a good understanding of the fundamentals for using SSO to authenticate users.

## Introduction

SSO is a user authentication tool to securely access multiple applications and services using one set of credentials. Rather than require users to create additional usernames and passwords for Retool, you can centralize logins to a single identity provider (IdP). SSO is primarily used for authentication, though Retool also supports syncing groups for authorization.

## Requirements

Retool supports OpenID Connect (OIDC) and Security Assertion Markup Language (SAML) identity providers. Organizations can map IdP roles to Retool permission groups using OIDC role mapping or SAML group sync. Retool also supports LDAP Google Group sync when using Sign in with Google.

Setup tutorials are available for the following identity providers.

| Provider | Protocol |
| --- | --- |
| [Active Directory Federation Services (AD FS)](https://learn.microsoft.com/en-us/windows-server/identity/ad-fs/ad-fs-overview) | [SAML](/sso/tutorials/adfs) |
| [Auth0](https://auth0.com/) | [OIDC](/sso/tutorials/auth0) |
| [Google](https://cloud.google.com/architecture/identity/single-sign-on) | [OIDC](/sso/tutorials/google/oidc) and [Sign In with Google](/sso/tutorials/google/google-sign-in) |
| [Microsoft Entra ID](https://learn.microsoft.com/en-us/entra/fundamentals/whatis) | [OIDC](/sso/tutorials/microsoft-entra-id/oidc) and [SAML](/sso/tutorials/microsoft-entra-id/saml) |
| [Okta](https://www.okta.com/) | [OIDC](/sso/tutorials/okta/oidc) and [SAML](/sso/tutorials/okta/saml) |
| [OneLogin](https://www.onelogin.com/) | [OIDC](/sso/tutorials/onelogin) |
| Other IdP providers | [OIDC](/sso/tutorials/custom/oidc) and [SAML](/sso/tutorials/custom/saml) |

If your organization uses [Google Workspace](https://workspace.google.com/) and all users share the same domain, users can log in automatically to the same Retool organization.

## SSO authentication flow

The following steps illustrate the authentication flow between the IdP and Retool when a user signs in.

1.  User navigates to a Retool organization URL.
2.  Retool redirects the user to the identity provider to sign in.
3.  The user signs in with their credentials.
4.  The user confirms with the IdP that they want to sign in to Retool.
5.  The user is redirected back to Retool.
6.  Retool checks with the IdP to confirm the user is authenticated.
7.  The IdP validates the authentication request.
8.  The user successfully signs in and can access Retool.

Loading diagram...

## Enforce and restrict SSO

Retool includes support for enforcing SSO and disabling Retool's built-in authentication method. Organizations can also set session durations, restrict which email address domains are allowed, and trigger SSO automatically.

Each [Retool Space](/org-users/tutorials/spaces) can only have a single authentication method, and it's not possible to set the login method to _username and password_ for some users and _SSO_ for others within a single space. Refer to [Spaces and SSO](/org-users/tutorials/spaces#spaces-and-sso) for more information.

To provide multiple authentication methods, you could utilize multiple spaces. For example, create one space for SSO authentication and another space for username and password authentication. Sync both spaces via [Source Control](/source-control/), maintaining the same apps and resources for both. Each space requires independent setup of users, permissions, and other settings.

## Group syncing and user provisioning

Loading diagram...