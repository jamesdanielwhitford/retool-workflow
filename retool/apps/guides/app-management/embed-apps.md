# Embed web apps

Learn how to embed Retool web apps with optional authentication.

You can embed your Retool web apps within your existing web-based applications, such as an internal metrics dashboard or customer support tool. Retool provides React and JavaScript SDKs to make the process seamless, and lets you authenticate users in a variety of ways to make sure access to data is secure.

By default, users of embedded apps are billed as standard users. If [external apps](/apps/guides/app-management/external-apps/) are enabled in your organization, users of embedded apps are billed as external users if their email falls outside of the internal domain list. [Learn more about external users.](/org-users/concepts/external-users)

## Prerequisites

Follow these recommendations to ensure a seamless experience.

### Use the same domain

Use the same top-level domain for your Retool organization as the parent app in which you want to embed. For example, `retool.example.com` and `app.example.com`.

-   Retool Cloud: Refer to the [custom domain](/org-users/guides/cloud/custom-domains) guide for instructions on configuring DNS settings.
-   Self-hosted Retool: Refer to your cloud provider for instructions on configuring your domain, if necessary.

### Use HTTPS for embed URLs

If you intend to use [custom authentication with Retool API](#custom-authentication-with-retool-api), ensure that all URLs use HTTPS.

## Install an SDK

You can embed apps using Retool's [React](https://www.npmjs.com/package/react-retool) or [JavaScript](https://npmjs.com/package/@tryretool/retool-embed) SDKs.

### React

The following example demonstrates embedding an app using the React SDK. It includes some additional data that is passed to the embedded app.

```
import React from 'react';import Retool from "react-retool";const sampleData = { name: 'Sample data' }const url = 'your_app_url'const App = () => {  return  <>    <Retool      url={url}      data={sampleData}      onData={(data) => mockFunction(data)}    />  <>}
```

See the [react-retool](https://www.npmjs.com/package/react-retool) documentation for more information.

### JavaScript

After including the JavaScript SDK library, you initialize an instance of your Retool app and embed it at the specified location using the `createRetoolEmbed()` function.

```
const container = document.createElement('div')app.appendChild(container)const sampleData = { name: 'Sample data' }const url = '<your_app_url>'embeddedRetool = createRetoolEmbed({  src: url,  data: sampleData,  onData: (data) => {      mockFunction(data)  }});container.appendChild(embeddedRetool)
```

## Pass data between embedded and parent apps

Embedded Retool apps can use the `data` property and **Parent Window** queries to read values from the parent application. They can also use [JavaScript queries](/queries/guides/javascript/) to pass data back to the parent app using the browser's `postMessage` API.

### Pass data to an embedded app

Data you pass using the `data` property is made available to the embedded app using **Parent Window** queries. You add this query to your embedded app and reference the data key in the **Selector** field. If you aren't using either the React or JavaScript SDK, the selector can be a CSS property.

### Pass data to the parent app

To pass data to the parent app, add a JavaScript query and use the `postMessage` API to send the data. For example, a query that sends the email address of the `current_user` to the parent app might look like this.

![Posting a message to the parent application.](https://docs.retool.comhttps://docs.retool.com/assets/images/8f22d04-Screen_Shot_2021-08-06_at_12.38.52_PM-0f7165616a6a24b88ab603bc1f10ad11.png)

On the parent application side, write a JavaScript statement to listen and handle these messages. The following example uses `window.addEventListener()` to log the received message to the console.

```
window.addEventListener(  "message",  function (e) {    console.log("Parent window received: ", e.data);  },  false,);
```

The code to handle `postMessage` requests depends on your specific implementation.

## Authenticate users in embedded apps

Users within your Retool organization sign in to an embedded app as they would when accessing the app normally. If you currently use Retool authentication (i.e., you manage users directly in Retool), this can result in users needing to sign in to both the parent app and then Retool.

To avoid this double-authentication flow, you can implement SSO using a supported identity provider or a custom authentication flow using Retool API.

### SSO

If your parent application uses [SSO](/sso/) with an identity provider (idP) that Retool supports, configuring your Retool organization to use the same idP will allow users to seamlessly authenticate with embedded apps. Since authentication is handled by the idP, both the parent application and Retool organization share the same authentication state.

You can also map groups and roles from your idP into Retool to centralize user management. An added benefit of this approach is that all of your users can also sign into the Retool organization on the web using SSO.

Certain Identity Providers like Okta prevent embedding of third-party applications. You may need to add the domain on which you're hosting Retool as a [trusted origin](https://help.okta.com/en-us/content/topics/api/trusted-origins-iframe.htm).

#### Automatically sign in users

You can configure Retool to automatically sign users in without showing the login screen. This occurs whenever a user has an existing, authenticated session on the IdP.

To configure this, navigate to your organization's **Single Sign-On** settings and enable **Trigger Login Automatically**. Self-hosted organizations can also configure this by setting one of the following [environment variables](/self-hosted/reference/environment-variables/#authentication) to `true` in the `docker.env` file.

-   **SAML**: `TRIGGER_SAML_LOGIN_AUTOMATICALLY`
-   **OIDC**: `TRIGGER_OAUTH_2_SSO_LOGIN_AUTOMATICALLY`

### Custom authentication with Retool API

Available on Business and Enterprise plans only.

If your parent application uses a different authentication method, such as username and password, you can integrate custom authentication using the Retool API. When a user successfully authenticates, your backend makes an API request to Retool that generates a secure, single-use URL. Opening this URL then authenticates the user without the need for them to sign in again.

To perform custom authentication with Retool API, you need to:

1.  [Generate an access token](#1-generate-an-access-token) so you can create sessions for embedding apps.
2.  [Create permission groups for your users](#2-create-permission-groups-for-your-users) so you can give them access to apps.
3.  [Create an embed URL](#3-create-an-embed-url) to use when embedding Retool apps into your parent app.
4.  [Use the embed URL to display the app](#4-use-the-embed-url-to-display-the-app).

The process to generate the URL happens between your web app's and Retool's backend.

#### Authentication flow

When your web application authenticates a user, using your preferred authentication method, your backend must make a request to Retool to generate an embed URL. This embed URL is a secure, single-use link that can be used anywhere in your product. To generate and use the embed URL to securely embed Retool apps inside your web app, you need to make some small updates to the frontend and backend parts of your codebase. The following diagram illustrates the authentication flow.

Loading diagram...

See the [GitHub repository](https://github.com/tryretool/retool_external_template/tree/main) for a live demo.

#### 1\. Generate an access token

To embed apps, you need to create an access token with the **Embed** scope. This token allows you to create sessions for embedding Retool apps.

You can create API tokens with the **Embed** scope in the **API** settings for your organization.

1.  Go to **Settings > API** and click **Create new** to generate an access token.
2.  Enter a name and description, then select the required scopes.
3.  Copy and save your token, as you can only access it once.

![Creating a token with the Embed scope](https://docs.retool.comhttps://docs.retool.com/assets/images/5e9f74a7-f1e1-4e46-8d8e-4396ff45e999-d3ea67bdba6610435f0c15c1d74456d0.png)

#### 2\. Create permission groups for your users

Permission groups determine the apps users can access. Depending on your use case, you might need to create more than one permission group.

To create a permission group:

1.  Navigate to the Permission Groups page at `/settings/permissions`.
2.  Click **Create new** in the top right and complete the form to create a group.
3.  Optionally add internal users on the **Members** tab by clicking **\+ Add new members**. External users are added later, in the [POST request to your embed URL](#3-create-an-embed-url).
4.  On the **Apps** tab, enable **Use** access to the apps you want users to have access to.

![Giving users access to apps](https://docs.retool.comhttps://docs.retool.com/assets/images/62e338dc-39f0-4145-850d-de6868b48621-dfc98ee794614df47e668fe1acc9a5b7.png)

Make sure to note down the group IDs you want to give access to. You can find a group's ID by hovering over the group, clicking the **•••** menu, and then selecting **Copy group ID**.

![Copying the group ID](https://docs.retool.com/assets/images/accab16f-e7b1-4683-92fc-0cc12425674c-472983d1df7d70b4214fafa0c82cce86.gif)

#### 3\. Create an embed URL

The embed URL is a single-use link to a Retool app for an authenticated user. Your backend sends a POST request to `/api/embed-url/external-user` with a few parameters, and Retool returns the URL. This URL is then used by your frontend to display the app.

The table below outlines the parameters you can send, and whether they're required.

| Parameter | Required | Description |
| --- | --- | --- |
| `landingPageUuid` | Yes | A string to specify the page in the Retool app to render. You can find the `landingPageUuid` by opening the app and using the [Command Palette](/apps/concepts/command-palette) (opened with ctrl k) to select **Copy app UUID**. |
| `groupIds` | Yes | An array of integers specifying the Retool group IDs to allow. |
| `sessionDurationMinutes` | No | The session token's duration, in minutes. If unset, defaults to 1440 (1 day). Values from 10 to 43200 (30 days) are accepted. |
| `externalIdentifier` | Yes | A string or integer unique identifier for the external user. |
| `userInfo` | No | User profile information. Can contain string fields for `email`, `firstName`, and `lastName`. |
| `metadata` | No | An object with additional metadata. Can be at most 1KB of JSON. |
| `environment` | No | A string to specify an [environment](/org-users/guides/configuration/environments) for the app to run in. |
| `branch` | No | A string to specify a [branch](/source-control/guides/manage-branches) to be displayed. You can't display both `releaseVersion` and `branch`. |
| `releaseVersion` | No | A string to specify a [release](/apps/guides/app-management/releases-history#releases) to be displayed. Defaults to `latest` but you can pass version numbers too (e.g.,`1.0.0`). You can't display both `releaseVersion` and `branch`. |

##### POST request examples

Below are a few example POST requests. Because frameworks vary, only cURL and Python examples are provided.

You need to replace `APP_UUID`, `GROUP_IDs`, and `UUID` in the cURL example for it to work. See the [request parameters](#post-request-parameters) section for more information.

### cURL

```
// Replace APP_UUID, GROUP_IDs, UUID withcurl -X POST "https://retool.example.com/api/embed-url/external-user" \  -H "Authorization: Bearer retool_01hn417x8zsaqfye58r995re18" \  -H "Content-Type: application/json" \  -d  '{ "landingPageUuid": APP_UUID, "groupIds": GROUP_IDs, "externalIdentifier": UUID}'
```

### Python

This example accepts a request from the client, builds and sends a POST request to `/api/embed-url/external-user`, receives the embed URL, and returns the URL to the client.

```
@app.route('/embedUrl', methods=['POST'])def embed_url():  data = request.get_json()  app_uuid = app_name_to_uuid[data['retoolAppName']]  # userJwt is an example variable that the frontend could pass to your backend and is not required  token, first_name, last_name, email = jwt.decode(data['userJwt'], secret_key)  headers = {    // The RETOOL_API_KEY is the token generated in the first step    'Authorization': f"Bearer {os.environ['RETOOL_API_KEY']}",    'Content-type': 'application/json',  }  body = {    'landingPageUuid': app_uuid,    'groupIds': [12, 13],    'externalIdentifier': token,    'userInfo': {      'firstName': first_name,      'lastName': last_name,      'email': email,    },    'metadata': {      'storeId': 5    }  }  options = {    'method': 'POST',    'headers': headers,    'body': json.dumps(body),  }  resp = requests.post(f"https://{os.environ['RETOOL_URL']}/api/embed-url/external-user", **options)  if resp.ok:    return resp.json()  else:    # Handle error    pass
```

### JavaScript

```
router.post('/embedUrl', async (req, res) => {  const data = req.body;  const app_uuid = app_name_to_uuid[data.retoolAppName];  // userJwt is an example variable that the frontend could pass to your backend and is not required  const secret_key = process.env.SECRET_KEY;  const decoded = jwt.decode(data.userJwt, secret_key);  const { token, firstName, lastName, email } = decoded;  const headers = {    'Authorization': `Bearer ${process.env.RETOOL_API_KEY}`,    'Content-type': 'application/json',  };  const body = {    'landingPageUuid': app_uuid,    'groupIds': [12, 13],    'externalIdentifier': token,    'userInfo': {      'firstName': firstName,      'lastName': lastName,      'email': email,    },    'metadata': {      'storeId': 5    }  };  try {    const response = await fetch(`https://${process.env.RETOOL_URL}/api/embed-url/external-user`, {      method: 'POST',      headers: headers,      body: JSON.stringify(body),    });    if (!response.ok) throw new Error('Response not OK');    const jsonResponse = await response.json();    res.json(jsonResponse);  } catch (error) {    res.status(500).json({ error: error.message });  }});
```

If you need to make sure users can only see data specific to them, see the [Control access and app behavior with metadata](#control-access-and-app-behavior-with-metadata) section.

#### 4\. Use the embed URL to display the app

On your frontend, use the [Retool React component](https://www.npmjs.com/package/react-retool) or the [Retool Embed SDK](https://www.npmjs.com/package/@tryretool/retool-embed) to render the embed URL. Below is a sample request your frontend would make to your backend.

### React

```
const RetoolWrapper = ({ retoolAppName, userJwt }) => {  const [retoolEmbedUrl, setRetoolEmbedUrl] = useState("");  useEffect(() => {    const options = {      method: "POST",      headers: { "Content-Type": "application/json" },      body: JSON.stringify({ userJwt, retoolAppName }),    };    fetch("/api/embedUrl", options)      .then((res) => res.json())      .then((data) => {        setRetoolEmbedUrl(data.embedUrl);      });  }, [retoolAppName]);  return (    retoolEmbedUrl && (      <Container maxWidth={false} disableGutters>        <Retool url={retoolEmbedUrl} />      </Container>    )  );};
```

### JavaScript

```
const container = document.createElement('div')app.appendChild(container)const getEmbedUrl = async () => {...}getEmbedUrl().then((retoolEmbedUrl) => {    embeddedRetool = createRetoolEmbed({        src: retoolEmbedUrl,        style: "border: 1px solid blue; height: 100%; width: 100%;",        data: {dataValue: false},        onData: (data) => {            mockFunction(data)        }    });    container.appendChild(embeddedRetool)});
```

#### 6\. Control data access with metadata

You can pass information in the `metadata` object to dynamically control the data users see and behavior within an application. These variables are added to the `current_user.metadata` object when the embed URL is generated.

Because [Prevent Query Spoofing](/queries/quickstart#query-variable-spoofing-prevention) is turned on, the metadata associated with the current user cannot be spoofed. Retool will reject any requests if a bad actor alters any metadata values passed in via the POST request above.

#### 7\. Testing

When generating the embed URL, Retool may create an additional user depending on the data that is passed into your POST request.

To avoid creating an extra user while testing, pass in the email associated with your Retool account in the `email` property of the `userInfo` object, as well as the IDs of the permission groups you’re in.

If an email is specified and it matches that of an existing Retool user, Retool will update the user, its metadata, and permission groups. Otherwise it will create a new user if this email does not exist.

If no email is specified, Retool updates the user if the `externalIdentifier` matches, or creates a new user if the `externalIdentifier` does not exist.

## Embed apps as an IFRAME

If you cannot use an SDK to embed apps, you can still embed an app as an IFRAME. You can do this with an embed code, or with a public link.

### Embed code

This method lacks some of the features available in the SDK but can allow users to authenticate by signing in.

1.  Make sure that your app is published, and not in your **Drafts** folder.
2.  Open your app, and click **Share**.
3.  Click **Copy embed code**.

### Public link

If you don't need to add authentication because your apps do not surface user-specific data, you can [enable public links](/apps/guides/app-management/share#generate-a-public-link). You can share this link directly with users or embed the app in other web apps. These apps can be accessed by anyone on the internet and always reflect the production environment of the app.

If your instance is self-hosted, reach out to your account manager or the [support team](/support) and request access to public links.

To generate a public link, complete the following steps:

1.  Make sure that your app is published, and not in your **Drafts** folder.
2.  Open your app, and click **Share**.
3.  Click **Copy link**.

To turn off public links, click **Public** in the **Manage access** section, and change access to your organization only.