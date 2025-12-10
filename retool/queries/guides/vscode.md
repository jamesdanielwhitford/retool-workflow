# Edit queries in VS Code

Connect your local Visual Studio Code development environment to Retool.

VS Code Integration is in beta and available on all Retool versions 3.24.0+. Navigate to the [Beta](https://login.retool.com/auth/login?source=docs&redirectOnLogin=settings/beta) settings to enable.

The Retool VS Code extension allows you to author complex code in the comfort of your own development environment. Enjoy custom keybindings, flexible window management, third-party extensions, and integration with your existing code repositories.

Retool's VS Code extension is currently available for editing queries within apps, including those protected with [Source Control](/source-control/). Editing Query Library and workflows queries is not yet supported.

## Setup

1.  Ensure your Retool admin has enabled **VS Code Editing Enabled** in the **Settings** > **Beta** section on your Retool instance.
2.  Download the Retool VS Code [extension](https://marketplace.visualstudio.com/items?itemName=Retool.retool-vscode-extension) from the VS Code marketplace. If you are not running the latest version of Retool, use the changelog to choose the right extension version for your Retool instance.

## Usage

You can start building with the Retool VS Code extension by following a deep link from the Retool web editor, or invoking a `Retool:*` command directly from VS Code.

### Start from browser

1.  Complete the setup steps above.
    
2.  In VS Code, checkout the branch of your repository that you want to work in.
    
3.  In the browser, while editing a Retool app that contains queries, open the [Code tab](/apps/concepts/ide#code-tab) and then click the **VS Code** icon.
    
4.  The browser displays an authorization page for you to grant VS Code permission. You can also save your consent to skip this step in the future. After you click **Authorize**, your browser launches the VS Code app.
    
5.  VS Code automatically downloads and displays the queries from the app you were editing. You can edit and save the query files as you would edit other code on your machine.
    

### Start from VS Code

1.  Complete the setup steps above.
    
2.  Invoke the `Retool: Sign In...` command using the VS Code [Command Palette](https://code.visualstudio.com/docs/getstarted/userinterface#_command-palette).
    
3.  Follow the instructions to open the authorization page on your Retool instance. After you click **Authorize**, your browser redirects back to your local VS Code application.
    
4.  You can now invoke the **Retool: Open App** command from the [Command Palette](https://code.visualstudio.com/docs/getstarted/userinterface#_command-palette) to open the queries from any app you have access in VS Code. You can then edit and save the query files like regular code on your machine.
    

## Features

Some query types (e.g. REST queries) and code blocks do not appear in VS Code. See the [Known limitations](#gui-and-non-code-queries) section for more information.

### Hot reloading

Hot reloading is not currently available if multiplayer is enabled on your app.

When you save query files in VS Code, the query content automatically syncs back to your Retool instance. Any open query editors in your browser tab automatically refresh when you refocus your mouse on the Retool editor. You can then click “run” to test your new code.

### Merge conflict resolution

If someone else saves a new version of a query you are editing, you will see a merge conflict resolution prompt in VS Code the next time you attempt to save. Once the merge conflict is resolved, the query body will sync over to Retool as normal.

### JS type completion

JavaScript query bodies benefit from type auto-completions in VS Code. Completion options should trigger for any variable available in the Retool browser context, including:

-   Global objects (e.g. `window`, `Math`, `localStorage`)
-   Built-in libraries (e.g. `lodash`)
-   Widget names (e.g. `text1`, `input1`)
-   Retool utility functions (e.g. `utils.confetti`, `formatDataAsArray`)

These types are auto-refreshed every 60 seconds based on your latest app save. To refresh types manually, you can invoke the **Retool: Refresh from Retool** quick command.

Type completions are also available within Retool expressions for JavaScript queries. Completions are not available for Retool expressions within other languages, such as SQL queries.

![Code editor type completion example](https://docs.retool.comhttps://docs.retool.com/assets/images/0e2c3b2f-e9e5-4df1-bbc7-f68573aebdec-f87c8309813f232ab200bfdab5ed9578.png)

### Integration with extensions

Since query files are written to your local file system the same as any other code, the Retool VS Code extension is compatible with other third-party extensions. For example, you can integrate query writing with [GitHub Copilot](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot), [Vim](https://marketplace.visualstudio.com/items?itemName=vscodevim.vim), and [Code Spell Checker](https://marketplace.visualstudio.com/items?itemName=streetsidesoftware.code-spell-checker). Note that Retool is not responsible for the behavior of third-party plugins.

### VS Code commands

The Retool VS Code extension adds several convenience commands that can be invoked from the [Command Palette](https://code.visualstudio.com/docs/getstarted/userinterface#_command-palette) to interact with your Retool instance. The following table lists the available commands.

| Name | Description |
| --- | --- |
| Retool: Sign in... | Initiate authentication flow with your Retool instance |
| Retool: Sign out... | Sign out of any currently active sessions and revoke all cached authentication tokens |
| Retool: Who Am I | Display the currently logged-in user, if any |
| Retool: Open App | Open queries from a Retool app in the workspace. You must be logged in to run this command. |
| Retool: Refresh from Retool | Fetch latest changes from your Retool instance for the currently open app. Your active tab must be a Retool query. |
| Retool: Open in Retool | Open up a browser tab to the Retool app currently being edited. Your active tab must be a Retool query. |

## Known limitations

### Auto-formatting and linting

Linters like Prettier and ESLint may treat Retool expressions as JavaScript blocks and destroy them on format. For this reason, it's recommended to enable a linter to receive auto-suggestions, but disable the **Format on save** option in VS Code.

### Multiple Retool instances

Editing queries from multiple instances simultaneously is not supported at the moment; your workspace can only contain queries from a single Retool instance. If you open a deep link from a Retool instance and already have queries open from another instance, your existing VS Code folders will be closed automatically.

### GUI and non-code queries

Currently, only code-based queries can be edited in VS Code. Queries that are configured primarily via a graphical interface (e.g. GUI-mode SQL, REST, OpenAPI) will not appear in VS Code. In addition, aside from transformers, secondary code blocks such as event handlers are not editable in VS Code either. File a ticket on the [Retool VS Code extension GitHub repository](https://github.com/tryretool/vscode-extension/issues) to surface feature requests.

### Creating, renaming, and deleting queries

Creating, renaming, and deleting queries is not supported from VS Code. To perform a CRD operation, save any pending changes in VS Code first, perform the operation from your Retool browser tab, and then use the **Retool: Refresh from Retool** quick command in VS Code to resync.

## Telemetry

Retool takes customer privacy and data transparency seriously. The Retool VS Code extension only communicates with your Retool instance. You can monitor outbound network traffic in VS Code by enabling the **Help** > **Toggle Developer Tools** option.

The following usage statistics are collected by default:

-   `Retool:*` VS Code command invocations
-   Session duration
-   Number of editing sessions over time
-   Number of unique apps edited

If you run an air-gapped on-premise instance, these usage stats are not reported anywhere. Otherwise, the stats are reported to a central Retool analytics server.

The content of customer code opened in VS Code is never used for analytics and is never transmitted to any centralized Retool servers. In addition, Retool never collects data on non-Retool folders opened in VS Code.

## Feedback

To provide feedback, file an issue on the Retool VS Code extension [GitHub repository](https://github.com/tryretool/vscode-extension/issues).