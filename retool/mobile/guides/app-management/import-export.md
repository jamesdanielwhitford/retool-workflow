# Import and export apps

Learn how to import and export Retool apps.

You can import and export apps to share them across your organization. Importing and exporting is also useful for copying apps between cloud and self-hosted Retool instances and for bulk renaming components or queries in an app.

The export of an app contains its queries, components, and modules. It does not contain any resources. After importing an app, check the queries and their resources are correctly configured. If you intend to import an app into a different Retool organization, you must create those resources separately.

An app can be exported as either a single JSON file or a [Toolscript](/source-control/concepts/toolscript) archive of many files.

## Import apps

To import an app from an existing app, in the **App actions** menu, click **Import app from JSON/ZIP**. This replaces the current app with the imported app.

To import an app from the homepage, on the [Apps](https://login.retool.com/auth/login?source=docs&redirectOnLogin=) tab, click **Create new** > **From JSON/ZIP**. This creates a new app.

## Export apps

When you export an app, the JSON file or Toolscript archive for the app downloads to your browser.

To export an app from the App IDE, in the **App actions** menu, click **Export to JSON** or **Export to Toolscript ZIP**.

To export an app from the homepage, on the [Apps](https://login.retool.com/auth/login?source=docs&redirectOnLogin=) tab, select the `...` menu on the app and click **Export to JSON** or **Export to Toolscript ZIP**.

### Export JSON with hard-coded query results

If you are encountering issues with your app, providing the Retool support team with a copy of your app JSON with hard-coded query results can make it easier for them to help identify problematic query behavior. Standard app exports do not include any data from your data sources. If you are comfortable providing this information to Retool, use the following steps:

1.  Click **Debug** in the status bar at the bottom of the IDE open the [Debug Tools](/apps/concepts/debug-tools).
2.  At the top of the debug tools window, click to download a copy of the app JSON with hard-coded query results.

The download includes JavaScript `return` statements that represent the outputs of your queries.