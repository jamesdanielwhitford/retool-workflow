# Integrate Intercom Messenger for end-users

Learn how to bring your own Intercom Messenger client to provide support directly to end-users in your apps.

You can bring your own Intercom Messenger to Retool to provide support to end-users. End-users are shown a help bubble when viewing apps, and when clicked, your own Intercom Messenger is displayed.

## Requirements

To provide Intercom Messenger support to your end-users, your organization must be on the Business or Enterprise plan. You must also be an admin of your organization to configure Intercom-related settings.

Retool requires that you use Intercom’s [Identity Verification](https://www.intercom.com/help/en/articles/7946878-what-is-identity-verification) feature. Intercom strongly recommend using this feature because it prevents user impersonation and ensures conversations are private.

## Set up Intercom Messenger support

1.  Navigate to **Settings > Branding** in Retool.
2.  Select **Configure** on the **Intercom Messenger Support** section.
3.  Enter your **Intercom App ID**. See [Intercom’s documentation](https://www.intercom.com/help/en/articles/8771110-getting-started-faqs#h_8ebc4ba345) to find this value.
4.  Enter your **Intercom Identity Verification Key**. This can be found in your [Intercom security settings](https://www.intercom.com/help/en/articles/183-set-up-identity-verification-for-web-and-mobile).
5.  Click **Close** to save your changes.
6.  Test the Intercom messenger client by navigating to a Retool app as a view-only user. Click the help bubble to reveal your Intercom messenger client.

## Sending user data to Intercom

Intercom allows organizations to track information about end-users through the use of both standard and custom data attributes. A user’s Intercom experience, including their Messenger client language, can also be customized using Intercom's data attributes.

By default, Retool sends only the following information about a user to Intercom:

-   Email
-   User SID

To send additional information about a user to Intercom, you must use Retool's [User Attributes](/org-users/guides/user-management/user-attributes).

1.  Navigate to **Settings > Branding** in Retool.
2.  Select **Configure** in the **Intercom Messenger Support** section.
3.  Under **User Attributes**, select **Add attribute** and select from one of your organization’s user attributes.
4.  Specify the name that the user attribute should be mapped to when it is sent to Intercom.
5.  Click **Save**.
6.  When an end-user next opens an app, the selected user attributes is sent to Intercom and can be seen under the **Details** section of the Intercom user.