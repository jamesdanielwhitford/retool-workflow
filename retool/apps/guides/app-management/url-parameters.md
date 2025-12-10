# Configure URL parameters

Learn how to control app behavior and pass values using URL parameters.

You can include URL query strings and hash parameters when linking to an app page and reference their values, such as passing a search term or setting the current view of a container.

Retool also includes a number of [built-in URL parameters](/apps/reference/url-parameters) to control certain characteristics of an app.

## Configure URL parameters

You can include any hash or query string parameters within an app's URL. URL parameters are page-scoped and only accessible from the page specified in the URL. If no page is specified, URL parameters are available within the app's default page.

You can configure page-specific URL parameters that reference values and update the URL whenever they change. This allows users to link to an app's current state, such as a selected table row, or sync values between different pages and apps.

Open the **Pages** pane and select a page to view its settings in the Inspector. You can set each page's URL search and hash parameters to reference any globally or page-scoped value. Any changes to referenced values are then automatically reflected in the current URL and in the `url` object.

### Search query parameters

You can provide search query parameters by appending `?` to the URL and using the format `key=value`. Use the `&` symbol as a separator to provide multiple key-value pairs.

```
https://example.retool.com/app/users?role=viewer&team=workplace&q=chic
```

### Hash parameters

You can also provide hash parameters by appending `#` to the URL using the format `key=value`. Use the `&` symbol as a separator to provide multiple key-value pairs.

```
https://example.retool.com/app/users#enabled=true
```

If you need to include both types of parameters, hash parameters must be after query strings.

```
https://example.retool.com/app/customer-dashboard?q=chic&role=viewer&team=workplace#enabled=true
```

## Reference URL parameters

You can use URL parameters in the app by referencing the [url](/apps/reference/objects/url) object. Both `hashParams` and `searchParams` contain key-value pairs that represent their respective parameters within the current URL.

```
{  "hashParams": {    "enabled": true  },  "searchParams: {    "role": "viewer",    "q": "chic",    "team": "workplace"  }}
```

For example, you would reference these parameters using `{{ url.hashParams.enabled }}` and `{{ url.searchParams.q }}`. You can use these almost anywhere within the app, such as populating an input component or query parameter.

[Demo](https://docsdemos.retool.com/p/url-parameters?q=chic&role=viewer&team=workplace#enabled=true)

You can also include URL query parameters when configuring the **Open page** or **Open app** [event handlers](/apps/guides/interaction-navigation/event-handlers).

![Configure URL parameters when linking to other pages or apps.](https://docs.retool.comhttps://docs.retool.com/assets/images/retool-000411@2x-15ec4bdbe1dd1c44c1a2699232d2bef8.png)

## Persist URL parameters

You can chose whether all "Go to page" event handers should have the **Persist URL Params** setting enabled by default. When enabled, [search query parameters](#search-query-parameters) and [hash parameters](#hash-parameters) persist during page navigation and when switching pages with the “Go to Page” event handlers.

Turn on this setting by navigating to the [App Inspector](/apps/concepts/ide#app-inspector), and enable **Persist URL Parameters**.

If enabling this setting would override a specific “Go to Page” handler’s settings, a confirmation popup appears, asking the user to confirm the override.