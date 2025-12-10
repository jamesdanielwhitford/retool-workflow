# Deploy mobile apps

Learn how to deploy Retool Mobile apps.

The Retool Mobile app is available on the [App Store](https://apps.apple.com/us/app/retool-mobile/id1586183808) or [Google Play](https://play.google.com/store/apps/details?id=com.retool.retool). Once installed, you can log in to Retool and run mobile apps natively.

## Sign in to your Retool organization

You can share app links to users that automatically log them in using [passwordless login](#passwordless-login).

Use **Host settings** to select whether your Retool organization is on Retool Cloud or [Self-hosted](/self-hosted/) (e.g., an on-premise deployment). Both [Self-hosted Retool](/self-hosted/) and [Retool Cloud](https://retool.com/pricing/) organizations use the Retool Mobile app for iOS and Android to launch mobile apps natively.

![Retool Mobile for iOS](https://docs.retool.comhttps://docs.retool.com/assets/images/24ba6de9-eb5b-43ec-8261-0174b926922e-7eb8b39f57c62d500c6112edaa14d4dd.jpg)

Use WebView Login for devices with limited memory

| WebView Login Availability |
| --- |
| Cloud | Public beta | 
-   Available on all plans

 |
| Self-hosted Edge 3.36 or later | Public beta | 

-   Available on all plans

 |
| Self-hosted Stable 3.36 or later | Public beta | 

-   Available on all plans

 |

If your mobile devices have limited memory, you can enable the **WebView Login** option in your organization's **Beta** settings to use an embedded WebView component for web-based logins. This reduces the Retool Mobile app's total memory usage and help prevent it from being unloaded when in the background.

## Browse and launch Retool Mobile apps

Retool Mobile for iOS and Android provides access to your Retool organization's mobile apps. When launched, it runs the most recently opened mobile app.

You can browse through the list of apps or search to find a particular mobile app. You can return to this list by pressing the **Home** button in the title bar area of the mobile app. You can also access frequently used apps in the side drawer.

![Browse and launch apps](https://docs.retool.comhttps://docs.retool.com/assets/images/360a65af-aa2d-4553-af13-e0890c27a86e-7051a8bdca06ce08c48eacb156780d47.jpg)

## Switch environments

If your mobile app queries resources configured with [multiple environments](/org-users/guides/configuration/environments) (e.g., Production and Staging), you can switch between them in the sidebar of the Retool Mobile app. Environment switching is only available to users with **Edit** access to apps.

![Switch environments](https://docs.retool.comhttps://docs.retool.com/assets/images/c815c9b7-5774-41b2-9b06-788df7fbfc95-20b9fe698c416580c7e01fc075c0f3e9.jpg)

## Retool Mobile on the web

[Self-hosted Retool](/self-hosted/) organizations directly control and manage PWA versions of Retool Mobile apps.

You can launch Retool Mobile apps as progressive web apps (PWA). This enables the use of Retool Mobile apps on a wide range of devices that cannot run them natively using Retool Mobile for iOS and Android (e.g., Amazon Fire tablets).

Open an app link in a browser to launch a Retool Mobile app on the web. On a desktop device, the Retool Mobile app is displayed in a device frame and includes a QR code that links to the app. Scan the QR code from your mobile device to launch the app from the device.

![Viewer link](https://docs.retool.comhttps://docs.retool.com/assets/images/b1bdf9b0-74fe-462e-af61-871daf34ab78-f77e11ed2cfabcf4e5567eb7942694a5.jpg)

## Share apps and invite users

You can generate an **auto-join link** that allows users to sign up from the Retool Mobile app using SSO. Users who sign up using this method are added to your organization as mobile-only users. You must [configure auto-join domains](/org-users/tutorials/manage#configure-auto-join-domains) to enable this option.

You can [invite new users](/org-users/tutorials/manage#add-users) or send a link to existing users via email. Click the **Share** button in the upper-right of the App IDE to display sharing options. You can enter individual email addresses or click **Add many at once** to use a comma-separated list. You can also copy the link to an app to use elsewhere.

All Retool apps have a unique URL. Direct links open in the Retool Mobile iOS or Android app automatically. If the app is not currently installed, the user is routed to their device-specific app store listing for download.

Invited users can create an account in Retool Mobile for iOS and Android before the mobile app launches.

![Share app links](https://docs.retool.comhttps://docs.retool.com/assets/images/2467b2e0-698d-4452-90ed-0754e5053635-5c23a9adcafad6f2125c1af2b5c7fd32.jpg)

## Passwordless login

Passwordless login for Retool Mobile is only available on cloud-hosted Retool.

Retool Mobile includes a _passwordless login flow_ for existing users. Any existing user who opens a mobile app link is automatically logged into the Retool Mobile app. This enables you to distribute apps to your workforce without existing users needing to log in first, resulting in fewer steps.

You can also perform passwordless login if you first need to install the Retool Mobile iOS or Android app. Retool copies the app link to the clipboard when redirecting you to the device-specific app store listing. Once installed, the Retool Mobile app uses the clipboard link to complete passwordless login. This requires access to the clipboard contents. When prompted, click **Allow**.

The passwordless login flow for users who just installed Retool Mobile can automatically sign in using [passwordless login](#passwordless-login).

### Restrict user access

Your users can browse and launch any of your mobile apps by default. If your Retool organization is on either the [Business or Enterprise](https://retool.com/pricing/) plan, you can [configure permission controls](/permissions/guides) and restrict mobile app access only to certain users or groups.