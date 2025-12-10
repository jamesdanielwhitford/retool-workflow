# Record app user sessions with Fullstory

Learn how to capture user app behavior for use with Fullstory.

| Session Replay Integration Availability |
| --- |
| Cloud | Generally Available | 
-   enterprise

 |
| Self-hosted Edge 3.196 or later | Generally Available | 

-   enterprise

 |
| Self-hosted Stable 3.196 or later | Generally Available | 

-   enterprise

 |

Retool can record user behavior and interactions with apps using [Fullstory](https://fullstory.com/). When enabled, data about user interactions with apps are reported directly to Fullstory for you to review in detail. You can then analyze app analytics, evaluate impact, and review interactions with [session replay](https://www.fullstory.com/platform/session-replay/).

## Considerations

A [user session](https://help.fullstory.com/hc/en-us/articles/360020624614-What-defines-a-session-in-Fullstory) contains behavioral data, such as interactions, that occur with an app during a period of activity. Retool captures user session data for production apps that are accessed in user mode. This includes any [external apps](/apps/concepts/share-externally/external) your organization may have.

A new session starts whenever a user launches an app. The session ends when a user leaves the app (such as closing the browser or navigating to a different page). Sessions may also end after a period of inactivity. Refer to [Fullstory's session documentation](https://help.fullstory.com/hc/en-us/articles/360020624614-What-defines-a-session-in-Fullstory) to learn more about session activities.

Retool automatically includes the user's email address for each user session. User-sensitive data is automatically [masked by Fullstory by default](https://help.fullstory.com/hc/en-us/articles/360044349073-Fullstory-Private-by-Default). If you need to display sensitive information in plain text within apps, Retool recommends using [configuration variables](/org-users/guides/configuration/config-vars) or [secrets](/self-hosted/guides/secrets/) to prevent this information from being captured.

If required, you can also [configure data capture rules](https://help.fullstory.com/hc/en-us/articles/360020623574-How-do-I-protect-my-users-privacy-in-Fullstory#01F5DPW1AJSBTRBN12KFB54AQP) in Fullstory for specific elements using CSS selectors.

## 1\. Enable user session recording

Gather the following information from your Fullstory account:

-   A [Fullstory](https://app.fullstory.com/) organization. You can choose to create a new organization or use an existing one.
-   Your Fullstory [Org ID](https://help.fullstory.com/hc/en-us/articles/360047075853-How-do-I-find-my-Fullstory-Org-Id). Retool uses this ID when sending user sessions to Fullstory.

Then, navigate to the [observability settings](https://login.retool.com/auth/login?source=docs&redirectOnLogin=settings/observability) in your organization and set the **Fullstory orgID**. Choose how you want to handle embedded apps. Once configured, Retool automatically captures and reports user sessions to Fullstory.

### Embedded apps

You can configure how Fullstory records [Retool apps that are embedded](/apps/guides/app-management/embed-apps) in an iFrame, as well as content that is embedded inside a Retool app.

Identify how you want Retool to do so when you set up the Fullstory integration.

| Configuration Option | Setup Description | Expected Behavior |
| --- | --- | --- |
| **Record embedded apps** unchecked (default behavior) | Parent and embedded app are on the same domain. | Records embedded app within the parent session. |
| **Record embedded apps** > **Send data to app Fullstory org** | Parent and embedded app are on different domains or subdomains. | Records iFrame separately from the parent app. |
| **Record embedded apps** > **Send data to parent Fullstory org** | Parent and embedded app are on different domains or subdomains. | Records embedded app within the parent session. |

These settings apply when Retool is the parent app or the embedded app.

See [Fullstory documentation](https://help.fullstory.com/hc/en-us/articles/360020622514-Can-Fullstory-capture-content-that-is-presented-in-iframes) for additional information.

## 2\. Define session elements

Fullstory automatically tags certain Retool components to provide insights, such as elements clicked the most. You can define additional [elements](https://help.fullstory.com/hc/en-us/articles/360063014873-Naming-Elements-in-Fullstory) with Fullstory using [CSS selectors](/apps/concepts/custom-css) from Retool components.