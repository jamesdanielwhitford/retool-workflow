# Display data with Collection mobile components

Learn how to customize the design and layout of Retool Mobile apps.

You can present data using Card Collection and List Collection components that [dynamically map data](/mobile/guides/forms-inputs/option-lists) and display it using prebuilt layouts. These components use **Mapped options** settings in the Inspector to configure item properties and how they appear.

## Display cards

The Card Collection mobile component display items in a card layout. It combines an image or icon with text information.

![List Collection](https://docs.retool.comhttps://docs.retool.com/assets/images/02aa4012-f308-421c-96fa-da3df354ba6f-277feb9345b808c08d9e7371d4937113.jpg)

You can control the appearance of cards using the **Data Layout** settings in the Inspector. Options include:

-   **Style**: **Flat** renders cards without a background and applies rounded corners to images. **Elevated** renders cards with a distinct border, shadow, and padding.
-   **Scroll**: **Vertical** renders cards in a vertically scrolling column. **Horizontal** renders cards in a horizontally scrolling row.
-   **Size**: **Full** renders full-size cards. **Half** renders half-size cards. If **Scroll** is set to **Vertical**, cards are displayed as either a single column or two-column grid.

You can also configure the image dimension ratio, such as **1:1** or **4:3** to display images to best fit your needs.

## Display lists

The List Collection component renders each row of data using a list layout. It combines an image or icon with text information.

![List Collection](https://docs.retool.comhttps://docs.retool.com/assets/images/b49bb85f-5022-4d38-823b-09b3a7379f5b-5fb534ad34148c34d02988e725d54a36.jpg)

You can control the appearance of list items using the **Data Layout** settings in the Inspector. Options include:

-   **Style**: **Flat** renders list items with no margin or background, and can include an optional separator between list items. **Elevated** renders list items with a distinct border, shadow, and padding.

## Assemble a custom collection

The Custom Collection mobile component allows you to build your own collection using other mobile components. This gives you control over which mobile components to include.

![Custom Collection](https://docs.retool.comhttps://docs.retool.com/assets/images/d19090f2-325d-40fc-8e15-d121a53dc509-b899e6f89b616f1f324a6662639257ed.jpg)

You add mobile components to a Custom Collection by clicking the **+** button or dragging them into the collection. You also use `item` and `i` to reference the current data source and set these as values for each mobile component.

## Select collection items

You can configure event handlers to trigger an action when a user selects a collection item, such as navigating to another screen or triggering a query. When a user selects an item, the item's data is stored in the collection's `selectedItem` property. This allows you to use details about a selected item elsewhere.

For example, each item contains a URL, `item.url`, to a web page that should open when selected. To achieve this:

1.  Select a collection and click **\+ Add** in the **Interaction** settings to add an event handler.
2.  Set the **Action** to **Open URL**
3.  Set the **URL** to `{{ self.selectedItem.url }}`

When an item is selected in a collection, the mobile app opens the web page using the `URL` of the selected item.