# Usability features

Learn more about usability features.

Retool includes a number of features to enhance the usability of your apps. These options include additional context or personalization, text and data formatting, notifications, and query confirmations.

## Input components

Refer to the [Component Library](https://retool.com/components) for a complete reference of all components and the settings they support.

Most input components, such as [Text Input](https://retool.com/components/text-input), have settings that help you provide users with greater context.

-   **Placeholder**: A _placeholder_ appears within the input when it doesn't have a value.
-   **Label**: A _label_ appears next to the component. You can also include a _caption_ to provide further context.
-   **Add-ons**: You can enhance inputs with _prefix_ and _suffix_ text or icons, _tooltips_ to display further context when the mouse hovers over the input, and _helper_ text that appears when an input is in focus.

## Formatted data types

Certain components, such as [Table](https://retool.com/components/table), allow you to format the contents based on the data it contains—such as currencies or email addresses. For example, you can set a column of dates to use the **Date** format. This allows you to customize the date formatting or even adjust the date shown to match the user's local time zone.

### Personalize apps for the current user

Retool apps have access to _global_ variables, such as `current_user`, which allow you to personalize the app. For example, you can include a welcome message that displays the user's name with `**Welcome, {{current_user.firstName}}!**`.

![Markdown text with built-in user variables](https://docs.retool.comhttps://docs.retool.com/assets/images/8f83285a65cf5b0be814ede9467fec37-1800-66b296ed50dc5a892bd83907a6b1974a.jpg)

### Formatted text with Markdown and HTML

You can use Markdown or HTML across a number of surfaces to include rich text or images. Retool renders Markdown and HTML where available. Refer to Github's [Basic writing and formatting syntax](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax) guide for more information—Markdown in Retool uses the same conventions.

### Trigger notifications

You can set up notifications using [event handlers](/apps/guides/interaction-navigation/event-handlers) that trigger in response to any supported event. Add an event handler in **Interaction** section, then select **Show notification** as the action.

In addition to the title and description, you can specify the **Type** of notification by selecting from the list or dynamically with JavaScript. This represents the severity of the message and changes the color used. You can also control the duration for which notifications are shown before being dismissed.

You can also trigger notifications with JavaScript using `utils.showNotification()` .

### Query prompts

Queries that write or delete data can display a confirmation message before they run. You can enable this in the **Advanced** tab of a selected query.

![Query confirmation](https://docs.retool.comhttps://docs.retool.com/assets/images/42da2911-2242-4101-a1da-696675500788-862ec8456850556550fa5b56a5230394.jpg)