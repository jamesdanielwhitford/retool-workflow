# Notifications

Learn more about notifications and their global settings.

There are two core notification types in Retool:

-   Notifications displayed when using apps.
-   Notifications displayed in the App IDE when editing apps.

## End user notifications

App notifications are for displaying important information to users while they interact with your app. They're displayed automatically after queries run, but you can also configure them using [event handlers](/apps/guides/interaction-navigation/event-handlers) and the [utils.showNotification](/queries/reference/libraries/utils#utilsshownotification) method. End user notifications are also displayed while editing apps so they can be configured.

## IDE notifications

IDE notifications are displayed automatically while editing apps (e.g., after deleting a component or undoing an edit). These notifications are for app editors and aren't visible to end users.

## Global notification settings

Global notification settings are accessed from the **App settings** menu.

Global settings apply to app notifications. You can override these settings at the individual [query](/queries/guides/advanced-options#configure-query-specific-notifications) or notification level. For example, you can set the duration on a notification triggered by an event handler to exceed the global value.