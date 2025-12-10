# Define option lists

Use the option list editor to configure options manually or map data to generate them dynamically.

## Select option mode

For components that support multiple options, you can either manually configure each option or dynamically map them from an array of data, such as query results or transformer values. Select either the **Manual** or **Mapped** mode to use the respective method.

### Manual

Select **Manual** mode in the **Content** settings of the Inspector to configure options using a reorderable list. This mode is suited for lists that contain:

-   A small, maintainable number of options.
-   Options that are static (e.g., not from an API or database).
-   Options used by only one component.

Click **+** to add an option and configure the available settings, or click an existing option to edit. You can duplicate or delete an option by clicking the **•••** icon.

The `value` (or `key` for some components) must be unique for each option. If duplicate values are found, only the first option is rendered.

### Mapped

Select **Mapped** mode in the **Content** settings of the Inspector to generate options from a data source. This is similar to using a `.map` method on an array: each item in your data source is mapped to each option. This mode is best suited for lists that contain:

-   A large number of options.
-   Options with a dynamic data source (e.g., from an API or database).
-   Options used by multiple components.

### Specify a data source

Specify the data to evaluate in the **Data source** setting. Select from your queries or transformers, or switch to JavaScript mode (`fx`) to provide an array of values or an object of arrays by key. You can also reference data from anywhere in your app.

Selecting **Use JavaScript** or **Use an array** switches the field to an input. Click **𝘧𝑥** to switch back to a dropdown menu.

### Configure mapped options

The **Mapped options** section contains settings that are evaluated for each item in your data source.

Use `item` to reference the current data source item being evaluated and `i` to reference the current index. For example, if the items in your data source have an `id` (`[{ id: 1 }, { id: 2 }]`), reference this using `{{ + item.id + }}` in any setting.

You can test out mapped options by generating sample data from Retool's [REST API Generator](https://retool.com/api-generator/) app.

| Column title | Data type | Description |
| --- | --- | --- |
| `name` | **Numbers/Product ID** | Product SKU |
| `quantity` | **Numbers/Random** | Item quantity |
| `unit_price_cents` | **Numbers/Random** | Item price in cents |
| `created_at` | **Dates** | Date created |

[Demo](https://samples.tryretool.com/embedded/public/4f6e4c49-a4b1-47ed-a8b0-455c11e5be7d?column_names=[%22name%22,%22quantity%22,%22unit_price_cents%22,%22created_at%22]&column_data=[[%22Numbers%22,%22Product%20ID%22],[%22Numbers%22,%22Random%22],[%22Numbers%22,%22Random%22],[%22Dates%22]])

Click **Generate API** to generate a test API and save its URL. You can now use this sample data to map options from a query.

First, create a query:

1.  In the query editor, choose **RESTQuery (restapi)**.
2.  Select **GET** as the Action Type.
3.  In the URL field, enter the endpoint URL you created.
4.  Click `Run`. You should see results from the sample API data.

Next, add and configure a Select component:

1.  Drag a Select component to the canvas.
2.  Select **Mapped** mode.
3.  Set **Data source** to the query you created.

You can now map option settings using `item`.

| **Mapped option setting** | **Evaluated item data** |
| --- | --- |
| **Value** | `{{ + item.id + }}` |
| **Label** | `{{ + item.name + }}` |
| **Caption** | `{{ + '$' + (item.unit_price_cents / 100 ).toFixed(2) + }}` |
| **Tooltip** | `{{ + moment(item.created_at).format("MMM Do YY") + }}` |
| **Disabled** | `{{ + item.quantity == 0 + }}` |

![Options mapped from query, updated with JavaScript logic](https://docs.retool.comhttps://docs.retool.com/assets/images/10d6ebf0a01bfaf1a6224bc407da0202-1800-84c696de23ee58b61f483600ad524014.jpg)

You can use JavaScript almost anywhere in Retool and create logic that provides greater flexibility. In this example, `item.unit_price_cents` and `item.created_at` are displayed in a more readable format, and options for products with `quantity: 0` are disabled.

If you want to use mapped values outside the component (e.g., in a query or another component), you can use properties like `data` and `selectedItem`. For example:

-   `{{ + listbox1.data['4'].name + }}` evaluates to the name of the fifth item.
-   `{{ + listbox1.selectedItem.name + }}` evaluates to the name of currently selected item.

## Use options to trigger events

Certain components, such as [Navigation](/apps/reference/components/navigation), support options with [event handlers](/apps/guides/interaction-navigation/event-handlers). Manually defined options include an additional **Event handlers** setting that you can configure.

You can also reference a selected option when configuring a component-level event handler with `item` or the item's current index using `i`. For example, you can configure an event handler for [Dropdown Button](/apps/reference/components/dropdown-button) to display the selected option's label in a notification with `{{ + item.label + }}`.