# Configure user actions for users

Learn how to write User Action queries that allow users to authenticate using custom product pages.

| Embedded Apps Availability |
| --- |
| Cloud | Generally Available | 
-   business
-   enterprise

 |
| Self-hosted Edge 3.36 or later | Generally Available | 

-   business
-   enterprise

 |
| Self-hosted Stable 3.33 or later | Generally Available | 

-   business
-   enterprise

 |

Use the **User Action** resource to write queries in [custom page](/apps/guides/app-management/external-apps/custom-pages) apps that enable users to authenticate. Users can also perform additional actions, such as resetting their password or claiming an invitation. The **User Action** resource can also retrieve a list of apps and folders for which the user has access.

## Create a resource query

You create user action queries in the same way as other resource queries:

1.  Click in the App IDE to open the **Code** panel.
2.  Click **+** and select **Resource query**.
3.  Select the **User Action** resource.

## Select the action to perform

The **User Action** resource supports the following actions:

-   Log in.
-   Log out.
-   Claim invitation.
-   Send password reset email.
-   Confirm reset password.
-   Get user apps and folders.

![Supported actions for the User Action resource.](https://docs.retool.comhttps://docs.retool.com/assets/images/retool-000369@2x-9aa17ca87787c51a3e96febd2dca708e.png)

The query displays additional options for you to configure when selecting an action.

### Log in

The **Log in** action authenticates the user. The **User Action** resource supports username and password credentials and any configured single sign-on (SSO) identity provider. Select the method to use for authentication.

SSO authentication is handled by your identity provider and no additional configuration is needed. If you select **Username and password**, reference input component values for these credentials.

For example, if your app has an [Email](/apps/reference/components/email) component (`usernameInput`) and a [Password](/apps/reference/components/password) component (`passwordInput`), you would reference these values using `usernameInput.value` and `passwordInput.value` respectively.

![Build queries for login User Actions](https://docs.retool.comhttps://docs.retool.com/assets/images/9aadef49-e590-419a-be2b-1e65009b3b0a-a2f8fd73783603a830b73b8243c93a31.png)

### Log out

The **Log out** action logs the current user out. The user must log in again.

### Claim invitation

The **Claim invitation** action enables invited users to create an account. The action automatically validates the invite token that is included as a URL parameter in the invite link.

The action includes a number of options the user provides to claim their invite. You must add the necessary input components and reference their values so the user can provide this information.

| Input field | Description |
| --- | --- |
| First name | The first name of the user. |
| Last name | The last name of the user. |
| Password | The password to use. |
| User attributes | Key-value pairs of additional information you can store for users. Learn more about [user attributes](/org-users/guides/user-management/user-attributes). |

![Configure the Claim invitation action.](https://docs.retool.comhttps://docs.retool.com/assets/images/retool-000370@2x-64e3a146d8f274617338ea3fb299f30c.png)

### Send password reset email

You can use the **Send reset password email** action to support password reset flows. You can use these actions within your same login app, e.g., by adding a new view to your [container](/apps/guides/layout-structure/container#multiple-views), or by creating a dedicated page for password resets and linking to it from your login page.

The **Send reset password email** user action automatically validates the password reset token and email address passed as URL parameters.

### Confirm reset password

Use the **Confirm reset password** action to allow users to change their password after requesting a password reset.

This action automatically validates the password reset token and email address that were included as URL parameters in the reset password link. Reference a Password component for the **New password** option so that the user can input their new password.

### Get user apps and folders

The **Get user apps and folders** action retrieves a list of all apps and folders for which the authenticated user has access. This is useful for providing users with a list of relevant apps to access.

The query results include two arrays of objects, `apps` and `folders`, with details about apps and folders. You can reference either of these arrays from a component that supports mapped options. For example, you could use the [Navigation](/apps/reference/components/navigation) component to automatically display a list of all accessible apps for the current user.

![A Navigation component with mapped options from available apps.](https://docs.retool.comhttps://docs.retool.com/assets/images/retool-000375-f9d32e7aeb562221d249b93ee636f31c.png)

## Configure event handlers

User action queries do not automatically run. You must configure [event handlers](/apps/guides/interaction-navigation/event-handlers) to trigger them in response to an [event](/apps/reference/event-handlers#events), such as clicking a button.