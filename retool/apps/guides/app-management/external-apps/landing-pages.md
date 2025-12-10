# Build a landing page

Learn how to use landing pages to automatically route end users to pre-specified Retool apps.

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

Admins can configure _landing pages_ for specific [permission groups](/permissions/guides). Users without **Edit** access who are members of a group with an associated landing page are automatically routed to a specific Retool app when they log in. For example, you can route all Customer Support representatives automatically to a Customer Support Retool app that contains links to all the apps they might need to use.

## Create a landing page

First, create a new app and place it in the **External apps** folder. This folder was automatically created when you [enabled external apps](/apps/guides/app-management/external-apps/#enable-external-apps).

An example app might look like this:

![PharmaCo landing page.](https://docs.retool.comhttps://docs.retool.com/assets/images/c964ace4-61f7-4c26-9687-cbddbd0bb7d1-29cc870daa4957b676b8836e2260de02.png)

This example app contains links to other Retool apps. You can filter which links are available for the user based on their permission groups using JavaScript. For example, you can use the **Hidden** property to hide certain tiles if the current user isn't in the `Pharmacist Manager` permission group:

```
!current_user.groups.includes("Pharmacist Manager")
```

## Configure a landing page

Navigate to **Settings** > **External apps**. Find the **Create a landing page** section, and select your app from the dropdown.

## Landing page routing

Users with **Edit** access to any apps are routed to the Retool homepage when they log in, even if a landing page is set for their groups. Users who are members of multiple groups with landing pages can switch between landing pages using their profile menu in the top right hand corner of the page.

![Using multiple landing pages.](https://docs.retool.comhttps://docs.retool.com/assets/images/dropdown-menu-53bf1ce629e1722d0e84d33f213de21e.png)