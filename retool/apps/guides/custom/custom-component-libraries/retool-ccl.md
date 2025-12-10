# Use Retool custom component library

Learn how to use the Retool custom component library with your custom component.

When developing custom components, Retool recommends you use the Retool custom component library (`retool-ccl`) utility's `dev` function (dev mode). Dev mode updates your component in Retool as you make edits, which means you don't have to constantly deploy new versions and update your app in Retool.

Each developer (identified by the access key supplied at `npx retool-ccl login`) has their own `dev` revision of the component library.

## Dev mode

Run the following command to use dev mode. The first time you run this command for a library it creates your `dev` version in Retool.

```
npx retool-ccl dev
```

This command continues to run and watch for file changes. Whenever you save your component files, they're automatically reflected in your Retool app.

When you're ready to publish an app with a custom component, be sure to change your app to use a published version of the component instead of a `dev` version.

The `dev` mode branch to use is determined by the creator of the access token being used to authenticate with retool-ccl. For example, if user **[admin@yourdomain.com](mailto:admin@yourdomain.com)** uses an access token they created to sign in with retool-ccl, each time they use dev mode it will create/update the dev mode version on the **[admin@.yourdomain.com](mailto:admin@.yourdomain.com)** branch.

Multiple developers can safely use `dev` mode with the same library concurrently by using separate `dev` mode branches. Ensure that each developer has their own unique access token to work on the same library at the same time and prevent overwriting other changes.

Once you create a `dev` version, you can use it in a Retool app for testing during development of a custom component. You can also switch between any published or `dev` version from **••• App settings** > **Custom Components**. Each `dev` version is listed with the access token creator's email address.

![Custom component library versions can be changed in each app's settings. If you are using a dev mode version, all custom components are marked with a green tab that describes the branch being used.](https://docs.retool.comhttps://docs.retool.com/assets/images/custom-component-dev-branches-9b852e557c4e7d12060aa69c4cc1ff10.png)

## Update your component

To update your component, run `npx retool-ccl dev`, and then navigate to your app's **Custom Component** settings to change the version back to `dev`. When you're finished, follow the same steps to deploy your component and pin the app to the latest version.

To delete a library, sign in to your Retool organization and navigate to **Settings > Custom Component Libraries**. Removing a custom component library deletes all components in the library from your app.

## Debug your components

As you build a custom component, you may need to troubleshoot issues that arise. When using dev mode, Retool includes source maps for your components, so you can use your browser's step-by-step debugging tools to debug any issues that come up.

You can add the `-v` option to the `deploy` and `sync` commands to print more detailed errors for help with debugging.

## Expand your library

You can add multiple custom components to your library by exporting more React components from `src/index.tsx` (only components exported from this file are detected). You can also create multiple libraries by creating a separate TypeScript project and following the steps in the [Create a custom component](/apps/guides/custom/custom-component-libraries/) guide.

## Use custom component libraries across multiple instances or Spaces

If you deploy applications to [multiple instances](/self-hosted/concepts/multi-instance-deployment) or to [Retool Spaces](/org-users/tutorials/spaces), additional steps are required to use custom component libraries across them. When deploying the same custom component library to multiple instances or Spaces, choose a primary instance or Space for your components. This is the only instance or Space that you should ever [log in](/apps/guides/custom/custom-component-libraries/#3-log-in-to-retool) or [deploy](/apps/guides/custom/custom-component-libraries/#9-deploy-your-component) your components to.

To use your components on other instances or Spaces, sync them from your primary instance or Space with the following command:

```
npx retool-ccl sync
```

This command guides you through configuring a sync target, and then copies over the library and all available versions. When new versions are available in the primary instance or Space, re-run the sync command to copy them to any others. Any applications that reference these components automatically use the recently synced version.

## Send custom HTTP headers or cookies

If you have a self-hosted Retool deployment, you can use `npx retool-ccl` to send additional custom headers or cookies with each HTTP request. This can be helpful if there is an application load balancer that:

-   Is between where you develop your custom components and the deployment instance.
-   Blocks HTTP requests that are missing certain authentication headers or cookies.

To send custom HTTP headers or cookies, use the `--header 'header-name: header_value'` option when using `npx retool-ccl`.

Every command supports this option. You can also include it multiple times for each header to include.

```
npx retool-ccl login --header 'header-name: header_value' --header 'header-name-2: header_value_2'
```

When using the `sync` command, include `--target-header` to specify headers for the target instance of Retool. `--header` sends headers to the origin instance of Retool.

```
npx retool-ccl sync --header 'origin-header-name: value_1' --target-header 'target-header-name: value_2'
```

You can also send multiple cookies using a header name of `Cookie`.

```
npx retool-ccl deploy --header 'Cookie: cookie_one=cookie_value_one; cookie_two=cookie_value_two'
```

## Non-interactive mode

Some uses of `npx retool-ccl` involve asking the user for arguments, such as the access token they want to use. It is possible to instead provide these arguments in the original invocation of the command, if you want to avoid providing them interactively. For example, you can deploy a new revision by running the following command, without needing to run `npx retool-ccl login` first.

```
npx retool-ccl --url http://yourretoolinstance.com --access-token retool_01...8cp
```

Provide access tokens and URLs using the arguments `--access-token` and `--url`. For the `sync` command, you can also use `--target-access-token` and `--target-url` for the target Retool instance.

All arguments can also be provided as environment variables, including access token and URL arguments, using the format `RETOOL_CCL_${argument_name_capitalized}`. For example:

```
RETOOL_CCL_URL=http://yourretoolinstance.com RETOOL_CCL_ACCESS_TOKEN=retool_01...8cp npx retool-ccl deploy
```