# Retool apps quickstart

Learn about the fundamental concepts of Retool apps.

This guide serves as an introduction to Retool apps. It covers many of the concepts and terminology you will come across as you build apps using the web-based IDE. After reading this page, you should have a good understanding of the fundamentals for building Retool apps.

[Demo](https://docsdemos.retool.com/embedded/public/818b0b22-0741-4565-96cb-beb14a01b7a4)

Retool officially supports the latest stable releases of the following desktop web browsers:

-   [Google Chrome](https://www.google.com/chrome/)
-   [Microsoft Edge](https://www.microsoft.com/en-us/edge)
-   [Mozilla Firefox](https://www.mozilla.org/en-US/firefox/new/)
-   [Apple Safari](https://www.apple.com/safari/)

Editing apps in alternative browsers, on mobile devices, or using beta and nightly builds is not officially supported.

## Create and edit apps with AI

Retool provides several features that use AI to help you create and edit Retool apps. The following mechanisms enable you to use AI as a development assistant:

-   [Assist](/apps/guides/assist/) (currently in Public Beta): Use AI to generate or edit whole apps from within the [App IDE](/apps/concepts/ide).
-   [Ask AI](/queries/guides/ask): Use AI to write [JavaScript, SQL, or GraphQL queries](#read-and-write-data-using-queries). You can instruct Ask AI to generate a new query, edit a query, explain a query, or fix errors.

[Learn more](/apps/concepts/ai) about the various AI-powered features that you can use in apps.

If you prefer not to use AI features, you can turn them off entirely in **Settings** > **Retool AI**.

## Assemble the interface

A Retool app's user interface is comprised of components, pages, and frames. These interface elements function as objects with internal state.

-   [Components](#components) are interface elements, such as a [text input field](/apps/reference/components/text-input) or a [table](/apps/reference/components/table), with which users interact.
-   [Pages](#pages) are separate sections that contain their own code, frames, and components. Users navigate between pages which are often used for distinct use cases. For example, a customer support app might have separate pages to retrieve order information, check inventory, and process refunds.
-   [Frames](#frames) are distinct areas of the canvas in which you add components. They provide you with flexible layout options for arranging your app's user interface. You can add frames to pages or use them globally.

Retool exposes properties, methods, and events with which you can interact. As you interact with components, their properties change. For example:

-   Entering text into a [Text Input](/apps/reference/components/text-input) component changes its `value` property value.
-   Closing a [Drawer](/apps/reference/drawer) frame sets its `hidden` property value to `true`.

You also write code that interacts with data, transforms values, or controls behavior using JavaScript methods. For example:

-   Use `setValue('Jenny Appleseed')` to set the `value` property value of a Text Input component to **Jenny Appleseed**.
-   Use `setHidden(true)` to set the `hidden` property value of a Drawer frame to `true`.

### Components

You use Retool's drag-and-drop [component library](/apps/reference/components/) in the IDE to assemble and configure an app's UI. You position components anywhere on the canvas of a selected page, and can adjust their position and size.

### Pages

Retool only evaluates a page's objects when the page is currently in view. This allows for apps to serve multiple functions without impacting performance.

The **Pages** tab contains a list of pages within the app. The default page is the one that first loads when launching the app. You can explore and manage all pages, change the default page, import pages from apps, and view more details.

![Explore pages.](https://docs.retool.comhttps://docs.retool.com/assets/images/retool-000238@2x-d3c7f7e31d9605d9fed9f7ecc9e64b33.png)

Each page has a title and URL that you configure from the Inspector. The page URL is appended to the app URL and allows for deep-linking to specific pages. For example, a page with the URL of `customers` would be available at `https://example.retool.com/app/support-dashboard/customers`. Accessing the app using this URL would then bypass the default page.

![Configure page settings.](https://docs.retool.comhttps://docs.retool.com/assets/images/retool-000243@2x-98b26ec5770063b281ecdb2558917511.png)

The [Navigation](/apps/reference/components/navigation) component, when added to an app with multiple pages, dynamically generates navigation items for each page. If you want to switch pages using another method, you can configure any event handler with the **Go to page** action, such as a button click.

The Header or Sidebar frames contain a Navigation component by default that's configured for page navigation when enabled in an app with multiple pages.

![](https://docs.retool.comhttps://docs.retool.com/assets/images/retool-000253@2x-c8a6b23e060d09f8c5fff54ad006caac.png)

![](https://docs.retool.comhttps://docs.retool.com/assets/images/retool-000252@2x-2318c651987fd818983cebce18e90205.png)

### Frames

The following demo shows an app that utilizes all types of frames:

[Demo](https://playground.docsdemos.retool.com/p/frames)

## Frame types

The following sections outline the different frame types.

### Header frame

The Header frame allows you to build a header for your app. Once enabled, it initially contains a [Navigation](/apps/reference/components/navigation) component to create a horizontal navigation menu.

![Header frame in user mode preview](https://docs.retool.comhttps://docs.retool.com/assets/images/1c478c5d-a29a-4317-9d87-eedfbdf00eb9-ddfb4e8343c6721ab240d8cc11d38d23.jpg)

This frame is [globally-scoped](#frame-scopes) and persists across all pages.

### Sidebar frame

The [Sidebar](/apps/reference/sidebar) frame is primarily for building navigation into your apps. On first use, it initially contains the following components:

-   An [Image](/apps/reference/components/image) component with a default logo.
-   A [Navigation](/apps/reference/components/navigation) component.
-   An [Avatar](/apps/reference/components/avatar) component.

You can drag any components into the Sidebar frame the same way as the Header and Main frames. As the Sidebar frame is designed to appear vertically, it has specific size and layout constraints:

-   Fixed 240px width.
-   Positioned to the left of the Main frame.
-   Rendered below the Header frame (if visible).

The Sidebar frame is also optimized for mobile. It is hidden by default when viewed on a mobile device and is accessible using a menu button that is automatically included. When pressed, the Sidebar frame slides into view.

This frame is [globally-scoped](#frame-scopes) and persists across all pages.

### Drawer frame

The [Drawer](/apps/reference/drawer) frame adds a slide-out container to the right side of your app. It's commonly used to display forms, or detailed data for a particular item, user, or product.

You can open the Drawer frame using [event handlers](/apps/guides/interaction-navigation/event-handlers) on components such as Button, Table, or List View.

### Split Pane frame

The [Split Pane](/apps/reference/split-pane) frame adds a resizable canvas adjacent to the main frame. It can be used to display a detail view relative to the main frame or split the app for multitasking.

You can open the Split Pane frame using [event handlers](/apps/guides/interaction-navigation/event-handlers) on components like Button, Table, List View, and so on.

### Modal frame

The [Modal](/apps/reference/modal) frame adds a popup window to your app. You could use this frame to display information to users before they access your app, or to complete authentication using the [Auth Login](/apps/reference/components/auth-login) component.

You can open the Modal frame using [event handlers](/apps/guides/interaction-navigation/event-handlers) on components like Button, Table, or List View.

### Global and page scopes

Apps use global and per-page scopes for components, frames, and code.

-   Globally scoped objects can be referenced across multiple pages. Retool continually evaluates globally scoped objects regardless of the page currently in view.
-   Page-scoped objects can only be referenced within the same page. Retool only evaluates page-scoped objects when the page is currently being viewed.

#### Globally scoped objects

You can create **Global** code (e.g., resource queries or variables), which all pages can reference. Each page can interact with globally scoped code to trigger queries, set variable values, etc. For example, if you were building a customer support app then you could use a single globally scoped query to retrieve customer information rather than duplicate the same query across multiple pages.

You can drag code to either the **Global** or **Page** section in the **Code** pane to change its scope. You can also move code across pages using the **Move to page** contextual menu action.

The [Header](/apps/concepts/ide#header-frame) and [Sidebar](/apps/concepts/ide#sidebar-frame) frames are also globally scoped and persist across all pages. Any components within these frames inherit this behavior and are globally scoped. All other frames (e.g., Modal and Drawer) are page-scoped and only available within the app in which they reside.

All pages and their contents can reference globally scoped objects. Globally scoped objects, however, can only reference other globally scoped objects. For instance, a globally scoped query cannot reference a property for a component in a page.

#### Page-scoped objects

All code and components within a page are page-scoped, and cannot be referenced by other pages. If a page contains code or event handlers that would run on page load, these run whenever you switch to the page.

![](https://docs.retool.comhttps://docs.retool.com/assets/images/retool-000246@2x-7b2fab62752c71f6755fb1d0b68ab467.png)

![](https://docs.retool.comhttps://docs.retool.com/assets/images/retool-000247@2x-e98a51a551019588459f7bb36fa56919.png)

## Connect interface elements together

Many page, component, and frame properties are editable. You configure them in the IDE with either static values (`string`, `number`, `boolean`, `array`, and `object`) or reference other property values using `{{ }}` , similar to the use of [template literals](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Template_literals).

You reference property values using [dot notation](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Property_accessors#dot_notation). In the following example, The **Default value** setting in the IDE references `{{table1.selectedRow.name}}`. As a result, `{{textInput1.value}}` always corresponds to the name from the selected table row.

[Demo](https://docsdemos.retool.com/embedded/public/f3e7fff4-3cb4-4f33-82d4-27d3b195eb85)

![The Text Input component references {{table1.selectedRow.name}} to display the selected user.](https://docs.retool.comhttps://docs.retool.com/assets/images/connect-components-together-dcb0cddb890d4be52ac54e3e7d1bd68e.png)

## Use JavaScript expressions for values

Retool performs [string interpolation](https://en.wikipedia.org/wiki/String_interpolation) and evaluates `{{ }}` embedded expressions as JavaScript. As a result, you can write JavaScript code—that evaluates and returns a value synchronously—almost anywhere. This enables you to dynamically set property values using transformations or conditional logic to build complex apps.

Explore some common JavaScript expressions using the examples below.

### Truthy statement

The Alert component's **Hidden** (`hidden`) property in the IDE uses a truthy statement that evaluates as `true` if the user is a member of the Sales team. Using `!` at the start of the expression inverts the returned value from `true` to `false`. As a result, the alert only appears when a Sales team member is selected.

```
{{ !table1.selectedRow.teams.includes("Sales") }}
```

[Demo](https://docsdemos.retool.com/embedded/public/b8d82158-87b9-4753-a706-8d074c354efb?view=truthy)

![The alert is hidden when the statement evaluates as true.](https://docs.retool.comhttps://docs.retool.com/assets/images/truthy-statement-3fe6ba45aa9bde4df5140dc62aade04f.png)

### Ternary operator

The Alert component's **Type** (`type`) and **Title** (`title`) properties in the IDE use conditional logic to determine what value to use. If the date range doesn't include today's date, the alert changes.

```
// Type{{ +  moment().isBetween(dateRange1.value.start, dateRange1.value.end) ? 'success' : 'error'  + }}// TitleToday is {{ +  moment.isBetween(dateRange1.value.start, dateRange1.value.end) ? null : 'not'  + }} within the date range.
```

[Demo](https://docsdemos.retool.com/embedded/public/b8d82158-87b9-4753-a706-8d074c354efb?view=ternary)

![The **Type** and **Title** values change depending on whether the date range includes the current date.](https://docs.retool.comhttps://docs.retool.com/assets/images/ternary-operator-30d8353a1419faf120786d7b9692478c.png)

### Data transformation

The Table component's **Data source** (`data`) property in the IDE uses `slice()` to retrieve an index range from the `listUsers` query. The start and end values are determined by the Range Slider component. Adjusting the range automatically runs the query and updates the table.

```
{{ +  listUsers.data.slice(rangeSlider1.value.start,rangeSlider1.value.end)  + }}
```

[Demo](https://docsdemos.retool.com/embedded/public/b8d82158-87b9-4753-a706-8d074c354efb?view=transform)

![The expression used in Data source uses slice() to only include a specified range of items from an array.](https://docs.retool.comhttps://docs.retool.com/assets/images/transform-data-304582b65bcfb8bf53c4980fad31a6ae.png)

## Connect your data using resources

A resource is a saved set of user-configured properties that determines how Retool connects to a data source, such as a [PostgreSQL](/data-sources/guides/connect/postgresql) database or [REST API](/data-sources/guides/connect/rest). You create a resource for each data source you want to use with Retool, then write queries to interact with them.

Each resource has configuration options that Retool uses when interacting with a data source. This simplifies how you query data sources while ensuring access is secure.

When a resource query is run, Retool proxies the request to the data source, server-side, using the resource's configuration settings. This means only Retool directly connects to a data source, not your users.

Loading diagram...

## Read and write data using queries

A query is a piece of code you write to interact with a resource and perform [CRUD](https://en.wikipedia.org/wiki/Create%2C_read%2C_update_and_delete) operations. As with components, queries maintain an internal state and expose properties. Queries can also perform asynchronous actions and run simultaneously with other queries.

Queries are not part of an app's user interface. You reference the query's `data` property to read and display data in components for which users can interact. Queries can also reference component input values and write them back to the data source.

### Read data

The Table component's **Data source** (`data`) property in the IDE is set to **query1**. Running the query retrieves the specified data in the query statement, which is then displayed in the table.

[Demo](https://docsdemos.retool.com/embedded/public/87d9d13a-6a41-4a33-8795-c7832a4006cf?view=sql)

![A resource query to retrieve data from a table.](https://docs.retool.comhttps://docs.retool.com/assets/images/queries1-4d32d792a208dd94417aa459f5ae37cb.png)

![The Table component's Data source is set to reference the resource query.](https://docs.retool.comhttps://docs.retool.com/assets/images/table-data-source-c296dff69baef5fa24963932ea906db8.png)

### Write data

**query2** is set to update or create a record into the **sample\_users** table. It uses a specified `id` to determine which record to update. Running the query updates or creates a record using the input values available in `{{form1.data}}`.

[Demo](https://docsdemos.retool.com/embedded/public/87d9d13a-6a41-4a33-8795-c7832a4006cf?view=gui)

![A GUI mode query to update or create a record.](https://docs.retool.comhttps://docs.retool.com/assets/images/queries2-dd252f0578f947508cd1a515ed7491be.png)

## Connect the interface and code together

Retool maintains a [dependency graph](https://en.wikipedia.org/wiki/Dependency_graph) for each app. This represents all property values and where they're referenced. Whenever a property changes, all downstream references using embedded expressions automatically update. This is similar to how spreadsheet formulas work when referencing cell values; if a referenced value changes then the formula instantly updates its result.

The **Component tree** and **Code** panels contain the **Graph** pane. This visualizes the dependency graph for a selected component or query. You can use the graph to view the relationship between the selected component or query and its immediate dependents.

Hover the cursor over the connecting points to display a tooltip with a list of dependencies and dependents.

You can chain embedded expressions together by referencing values that also use embedded expressions. Any input value changes automatically propagate through the entire app. This makes it possible to build powerful applications with very few lines of code.

The dependency graph enables Retool to prevent you from creating _circular dependencies_, where two or more properties rely on each other to function. If you attempt to reference values that rely on one another, the IDE displays a warning.

![A circular dependency warning.](https://docs.retool.comhttps://docs.retool.com/assets/images/circular-dependency-188b4e1d242b7eaaea09c8b31eb14f9e.png)

The following example demonstrates how the dependency graph connects components and queries together within an app. The resource query references `{{textInput1.value}}` and runs automatically whenever this value changes. The table references `{{query1.data}}` and displays updated results in real-time.

[Demo](https://docsdemos.retool.com/embedded/public/4abad1f3-a826-4c7e-998a-fd3be625280b)

![The resource query references {{textInput1.value}} and runs whenever it changes.](https://docs.retool.comhttps://docs.retool.com/assets/images/sql-query-ccad3ea3e99bdc88d3d699a264ad06f8.png)

## Control and run queries with event handlers

You configure event handlers to perform actions whenever a specific event occurs, such as a button click or query error. There are numerous actions available, such as setting component values and triggering queries.

The following example uses an event handler to display a notification whenever a Saturday or Sunday is selected in the date input field.

[Demo](https://docsdemos.retool.com/embedded/public/d1c74f38-405d-433f-a533-9c5bef772f0b)

![The event handler shows an error notification when a date is selected, but only runs if the specified day is a weekend.](https://docs.retool.comhttps://docs.retool.com/assets/images/change-event-handler-7b2d13e8cb7f165d3f199fbd1c64d9ea.png)

## Transform data using JavaScript transformers

While you can use JavaScript within `{{ }}` embedded expressions, you may need to manipulate data and implement complex logic to produce values, such as filtering or joining data sets.

A [JavaScript transformer](/queries/guides/transformers) is a reusable block of JavaScript. You reference property values using embedded expressions and the results of the transformation are output on the transformer's `value` property using a `return` statement.

The following example uses a JavaScript transformer to split a list of names into first and last names. The Listbox component references `{{transformer1.value}}`, which provides an array of last names.

[Demo](https://docsdemos.retool.com/embedded/public/681cd43c-41c8-4c37-a1ce-f8ed5f4e110e)

![The resource query runs whenever the limit is changed.](https://docs.retool.comhttps://docs.retool.com/assets/images/transformer-sql-query-15c3e43536c8e702e6d91b4be161a22e.png)

![The transformer references {{query1.data.name}}, splits the full name, and returns the last name. It updates whenever the query data changes.](https://docs.retool.comhttps://docs.retool.com/assets/images/transformer-4b3d76d566a490340bf749fff628f6df.png)

Transformers are maintained by the dependency graph and continually output a transformed value. If you make changes to any values in the dependency chain, the transformer automatically updates.

If you only need to transform query data, you can include transformation code directly in the query. The transformed data is then made available in the query's `data` property.

## Script apps with JavaScript

You can write JavaScript code to control app behavior, set property values, and more. Components and queries are globally scoped and include built-in methods to control their state. These methods can accept supported parameters, such as string or index values. In either case, you only need to use standard JavaScript notation, not `{{ }}` embedded expressions.

JavaScript queries can output data using a `return` statement.

The following example adjusts the selected date by a specified number of days, then sets this as the value for the calendar.

[Demo](https://docsdemos.retool.com/embedded/public/35d9f854-b543-44e5-b232-fe580263136c)

![The JavaScript code adjusts the selected date by the specified number of days, then uses setValue() to set the value of calendarInput.](https://docs.retool.comhttps://docs.retool.com/assets/images/js-query-1df553dab33730b3620195d9d1a823dd.png)

## Embed content and build custom components

Retool's component library contains over 100 UI components, from input fields to image grids. For complex use cases that require UI components not currently provided, you can embed custom content or build a custom component. These components also have state and you can use `{{ }}` embedded expressions.

-   [HTML](/apps/reference/components/html): A container for custom HTML and CSS code.
-   [IFrame](/apps/reference/components/iframe): An embedded web page that supports permissions to allow or deny downloads, form submissions, microphone and camera access, and popups.
-   [Custom Component Libraries](/apps/guides/custom/custom-component-libraries/): A library of custom-built, embedded components using React and TypeScript. Build once and then deploy into any app.

The following example demonstrates the HTML component.

[Demo](https://docsdemos.retool.com/embedded/public/24a8fa3a-73cb-4767-a4c9-b89860a63e39)

![HTML component example.](https://docs.retool.comhttps://docs.retool.com/assets/images/html-cd121f7333ef9c0f24e4b37336d14e16.png)

## Wrap up

Using these fundamental concepts, you can build complex web apps that:

-   Contain polished user interfaces that can adapt to your needs.
-   Dynamically reference values anywhere using dependency chains.
-   Connect with almost any API and database to interact with your data.
-   Perform actions using conditional logic in response to user events or script apps to control behavior.

The following example combines these concepts to create a user subscription dashboard that can filter, search, and edit users. Selecting a user in the table opens the Drawer frame with input fields prefilled with the selected row data.

[Demo](https://docsdemos.retool.com/embedded/public/5e6625bc-3c21-4c8c-a1bf-bff413219fe6)