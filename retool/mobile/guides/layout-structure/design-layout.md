# Customize mobile app style

Learn how to customize the design and layout of Retool Mobile apps.

You can customize the appearance and layout of mobile apps in a number of ways. Use Collections to display data using prebuilt card and list layouts, or create your own with mobile components. Configure your app's layout and tailor the design to meet your needs, and include additional UI elements to further extend functionality.

## Customize the layout with containers

Retool Mobile apps arrange [mobile components](/mobile/reference/components/) in _column_ (vertical) and _row_ (horizontal) layouts. [Container](/mobile/reference/components/layout/container) components include additional layout settings to control the layout of nested components.

### Horizontal layouts

You can arrange nested components horizontally:

1.  Click **+** in the **Components** section and add a **Container** mobile component to your mobile app.
2.  Add some mobile components to this Container, or drag existing ones into it.
3.  Configure the Container to arrange nested mobile components in a row layout by selecting a **Layout type** of **➜**.

![Horizontal row layout](https://docs.retool.comhttps://docs.retool.com/assets/images/9881a0d7-bd83-4cfc-9529-0114b7f81e09-3cdab9d0039d4c1c6c47c7b942dc2697.jpg)

### Gap and padding

You can use **Gap** and **Padding** settings to fine-tune their layout.

-   **Gap** controls the space between nested mobile components.
-   **Padding** controls the space surrounding all nested mobile components.

![Adjust gap and padding](https://docs.retool.comhttps://docs.retool.com/assets/images/bf73f571-81bd-4312-a51d-90cdfdfd063a-95033fa45df9cfa9af78e25dc00f97c7.jpg)

You may need to adjust these settings whenever you make significant changes to your app's layout.

If you use nested mobile components extensively, you can use **Gap** and **Padding** settings to fine-tune their layout.

-   **Gap** controls the space between nested mobile components.
-   **Padding** controls the space surrounding all nested mobile components.

![Adjust gap and padding](https://docs.retool.comhttps://docs.retool.com/assets/images/53e88b2e-59ea-47c3-ab6e-8c33250ff21c-e4e607d129e75cfd6692bcb840fe7fdf.jpg)

You may need to adjust these settings whenever you make significant changes to your app's layout.

### Spacing

Use the [Divider](/mobile/reference/components/layout/divider) and [Spacer](/mobile/reference/components/layout/spacer) mobile components to visually separate vertical areas of your mobile app with dividing lines or empty blocks of space.

![Spacer and Divider mobile components](https://docs.retool.comhttps://docs.retool.com/assets/images/954c36cd-7b63-4b48-bc85-28ca7a4b73f7-8eec7b3c504f349d41e81b70e14e37df.jpg)

## Use collections to present data

You can present data using Card Collection and List Collection components that [dynamically map data](/mobile/guides/forms-inputs/option-lists) and display it using prebuilt layouts. These components use **Mapped options** settings in the Inspector to configure item properties and how they appear.

You can also create your layout of mobile components with Custom Collection.

### Cards

Card Collection display items in a card layout. It combines an image or icon with text information.

![List Collection](https://docs.retool.comhttps://docs.retool.com/assets/images/02aa4012-f308-421c-96fa-da3df354ba6f-277feb9345b808c08d9e7371d4937113.jpg)

You can control the appearance of cards using the **Data Layout** settings in the Inspector. Options include:

-   **Style**: **Flat** renders cards without a background and applies rounded corners to images. **Elevated** renders cards with a distinct border, shadow, and padding.
-   **Scroll**: **Vertical** renders cards in a vertically scrolling column. **Horizontal** renders cards in a horizontally scrolling row.
-   **Size**: **Full** renders full-size cards. **Half** renders half-size cards. If **Scroll** is set to **Vertical**, cards are displayed as either a single column or two-column grid.

You can also configure the image dimension ratio, such as **1:1** or **4:3** to display images to best fit your needs.

### Lists

List Collection renders each row of data using a list layout. It combines an image or icon with text information.

![List Collection](https://docs.retool.comhttps://docs.retool.com/assets/images/b49bb85f-5022-4d38-823b-09b3a7379f5b-5fb534ad34148c34d02988e725d54a36.jpg)

You can control the appearance of list items using the **Data Layout** settings in the Inspector. Options include:

-   **Style**: **Flat** renders list items with no margin or background, and can include an optional separator between list items. **Elevated** renders list items with a distinct border, shadow, and padding.

### Custom Collection

Custom Collection allows you to build your own collection using other mobile components. This gives you control over which mobile components to include.

![Custom Collection](https://docs.retool.comhttps://docs.retool.com/assets/images/d19090f2-325d-40fc-8e15-d121a53dc509-b899e6f89b616f1f324a6662639257ed.jpg)

You add mobile components to a Custom Collection by clicking the **+** button or dragging them into the collection. You also use `item` and `i` to reference the current data source and set these as values for each mobile component.

### Select collection items

You can configure event handlers to trigger an action when a user selects a collection item, such as navigating to another screen or triggering a query. When a user selects an item, the item's data is stored in the collection's `selectedItem` property. This allows you to use details about a selected item elsewhere.

For example, each item contains a URL, `item.url`, to a web page that should open when selected. To achieve this:

1.  Select a collection and click **\+ Add** in the **Interaction** settings to add an event handler.
2.  Set the **Action** to **Open URL**
3.  Set the **URL** to `{{ self.selectedItem.url }}`

When an item is selected in a collection, the mobile app opens the web page using the `URL` of the selected item.

## Additional UI elements

Retool Mobile event handlers include actions to display supplemental UI elements with additional actions or information.

Action sheets and alerts are modals that provide additional information and event handler actions for users to select. These actions allow users to trigger queries, navigate to a screen, etc. Both Action sheets and alerts can also include a title and description, allowing you to provide more context to users.

### Display an action sheet

An _action sheet_ is an overlay modal that appears at the bottom of the screen. It contains a title and description, along with a list of actions from which a user selects.

![The action sheet](https://docs.retool.comhttps://docs.retool.com/assets/images/2efb37f0-5e12-4b16-97ad-f0bf26b5f92c-e34a59a0cce75700bc90e35bf8dee9e9.jpg)

To create an action sheet:

1.  Add a new event handler.
2.  Set the **Action** to **Action sheet**.
3.  Click **\+ New** to add a new action to the sheet.

You configure event handlers for each menu item in an action sheet.

![Configure action sheet](https://docs.retool.comhttps://docs.retool.com/assets/images/2a78a988-b645-47bc-8ff4-c31fca3812f2-a734c5a6feeb2ee3a121cbfde415f50d.jpg)

### Reload data with pull-to-refresh

Retool Mobile supports the pull-to-refresh gesture on screens by configuring the **Refresh** event handler. This allows users to trigger a specific action by performing the gesture on the specified screen.

A common use for this is to reload data in the current screen. If your screen contains components that use data from a query, you can configure the event handler to trigger the query. This reloads the query data and updates the components, refreshing the app with the latest data.

To enable pull-to-refresh on a selected screen:

1.  Click **\+ Add** to create an event handler.
2.  Select the **Refresh** event.
3.  Select the **Trigger** action and specify the query to run.

![Refresh event](https://docs.retool.comhttps://docs.retool.com/assets/images/14403cb1-e3cb-4ee8-bebc-6cb4a0a8fad5-c8ef947e0a61cac2c34bea764e57a93f.jpg)

### Display an alert modal

An _alert_ is a modal that appears at the center of the screen. It contains a title and description, along with a maximum of two actions.

![Alert modal](https://docs.retool.comhttps://docs.retool.com/assets/images/0dfad240-e0a3-4eda-9559-6560c3587595-c4b4b5e3f2638524b814ddb5e8d7684f.jpg)

To create an alert:

1.  Add a new event handler.
2.  Set the **Action** to **Alert**.
3.  Click **\+ New** to add a new action to the alert.

### Display in-app notifications

Retool Mobile notifications are in-app banners. They are not push notifications.

A _notification_ is an informational modal that appears at the bottom of the screen.

![Notification in Retool Mobile](https://docs.retool.comhttps://docs.retool.com/assets/images/dcc3af58-82de-4d42-a596-209eb737a32f-730bca6bc638a5a650dd74eef6b166ce.jpg)

To create a notification:

1.  Add a new event handler.
2.  Set the **Action** to **Notification**.
3.  Specify the **Title**, **Description**.
4.  Select the **Type** of notification

The notification's **Type** reflects the severity of the notification, changing the icon and color used. You can also control the duration that notifications remain on the screen.

## Apply custom theme styles

Retool Mobile app themes function separately from Retool web app [themes](/apps/guides/presentation-styling/themes).

You can create and manage custom styling for your mobile apps with _themes_. To customize your app's theme, click the `•••` **App actions** menu and select **App theme**.

-   **Primary**: The default accent color used by most mobile components.
-   **Header**: The background color for the title area of screens.
-   **Buttons**: The corner style for buttons.

![Mobile app theme](https://docs.retool.comhttps://docs.retool.com/assets/images/c2735fc1-5c31-4c8f-b11c-a237acce17b7-3ec6115044ff87fd3519bd623bcc5ea3.jpg)

You can create custom themes and apply them to your mobile apps.