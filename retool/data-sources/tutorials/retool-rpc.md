# Retool RPC tutorial

A built-in solution to connect your codebase and call server-side functions in Retool apps.

Retool currently supports [JavaScript](https://github.com/tryretool/retoolrpc/blob/main/javascript/README.md) and [Python](https://github.com/tryretool/retoolrpc/blob/main/python/README.md) SDKs.

Reach out to your Retool account manager to access Retool RPC on self-hosted Retool 3.38 Edge versions and earlier.

Retool RPC (Remote Procedure Call) is a fast, secure solution for connecting your own codebase to Retool. You define functions in your backend and then call them from Retool apps using a Retool RPC resource.

## Prerequisites

The prerequisites for Retool RPC depend on whether your organization is cloud-hosted or uses a self-hosted deployment.

### Cloud-hosted organizations

### Self-hosted organizations

You must set up a Redis server and connect it to your self-hosted instance before you can set up Retool RPC. The Redis server functions as the messaging queue for handling requests and responses between the instance and agent.

### Redis server requirements

Your Redis server must:

-   Be accessible by hostname and password.
-   Have at least 10GiB memory.
-   Be reachable from your Retool instance.

Run `redis-cli` on your Retool instance to verify it can connect to the Redis server.

### Configure eviction policy

Use `redis-cli` and the following command to set the eviction policy to `noeviction`.

```
CONFIG SET maxmemory-policy noeviction
```

Retool automatically clears data after a short period of time.

### Configure environment variables

You must restart your Retool instance whenever you modify environment variables.

Edit `docker.env` on your Retool instance and update the following environment variables so it can connect to the Redis server.

| Variable | Description |
| --- | --- |
| `RETOOL_RPC_REDIS_HOST` | The Redis server hostname or IP address (e.g., `retool.example.com`). |
| `RETOOL_RPC_REDIS_PORT` | The Redis server port (e.g., `6379`). |
| `RETOOL_RPC_REDIS_PASSWORD` | The password with which to authenticate. |
| `RETOOL_RPC_REDIS_DB` | The database number (e.g., `0`). |
| `RETOOL_RPC_REDIS_TLS` | Whether TLS should be used (e.g., `false`). |

To start using Retool RPC, you need to:

1.  Create an RPC resource on Retool so Retool apps can communicate with your server.
2.  Generate an access token to authorize your server so it can communicate with Retool.
3.  Register a server with Retool's SDK to expose server-side functions to Retool and to handle function calls.

![RPC Architecture](https://docs.retool.comhttps://docs.retool.com/assets/images/60b139cb4c8aae00f3052da899b2495c-1800-682de77707f34b02d82edd5d15bdbb02.jpg)

## 1\. Set up Retool RPC

You can register a server with the [Retool CLI](#set-up-retool-rpc-with-retool-cli) or [set it up yourself](#set-up-retool-rpc-in-an-existing-project) with an existing project and the Retool SDK. The CLI option is recommended for initial testing.

### Retool CLI

[Node.js](https://nodejs.org/en/download) is required to use the CLI.

The CLI is the easiest way to get started with Retool RPC. It automatically generates a resource and RPC server for you. You can use it to quickly test out Retool RPC and then migrate to a more permanent solution.

To setup Retool RPC with the CLI, run the following commands in your terminal.

```
# Log into your Retool organizationnpx retool-cli login# Follow the step by step instructions to create a resource and register a servernpx retool-cli rpc
```

### Existing project

If you already have a project, you can register a server with Retool's SDK. This is the recommended way to set up Retool RPC for production.

### Create an RPC resource

Sign in to your Retool organization and [create a Retool RPC resource](https://login.retool.com/auth/login?source=docs&redirectOnLogin=resources/new/retoolSdk).

After creating the resource, Retool provides instructions and a code snippet. In the code snippet, `resourceId` is already populated for you.

![Retool RPC resource configuration](https://docs.retool.comhttps://docs.retool.com/assets/images/199b34c4-e56b-4b7a-a512-21563ec81125-8f65491b6e0fb8f6706429851fcdde54.png)

### Generate an access token

Create an access token with the RPC scope by navigating to your [access tokens page](https://login.retool.com/auth/login?source=docs&redirectOnLogin=settings/api). Save this token somewhere safe since you'll need it to register your server.

![Retool RPC Access Token](https://docs.retool.comhttps://docs.retool.com/assets/images/62be8b11052053c34c435fd964daa9ef-1800-333eccb7558343563a795027f9e54394.jpg)

### Register a server

Copy the code snippet from the resource form instructions into a file that can access your codebase. Be sure to populate all fields (e.g., replace the `apiToken` with the token you generated in the previous step) and install relevant dependencies.

If you're a cloud customer and your server is running in a private network, you may need to allow outbound traffic to [Retool IP addresses](https://docs.retool.com/data-sources/quickstarts/resources).

Run the file to register your server with Retool. This file serves as the entry point to your codebase and must be running for Retool to communicate with your code.

## 2\. Define server-side functions

After registering your server with Retool, you can interact with your codebase. You need to define functions through your registered server, fill in the implementation, and then call the function from Retool apps.

Be sure to restart your server to pick up any changes to your registered functions.

Retool RPC allows you to customize functions with any number of arguments. Currently supported argument types are: `string`, `number`, `boolean`, `json`, and `array`. You can also specify whether an argument is required or optional.

```
// server.jsrpc.register({  name: "randomFunction",  arguments: {    stringInput: {      type: "string",      description: "A required string input",      required: true,    },    numberInput: {      type: "number",      description: "A required number input",      required: true,    },    booleanInput: { type: "boolean", description: "An optional boolean input" },    jsonInput: { type: "json", description: "An optional json input" },    stringArrayInput: {      type: "string",      array: true,      description: "An optional string array input",    },    jsonArrayInput: {      type: "json",      array: true,      description: "An optional json array input",    },  },  implementation: async (args, context) => {    console.log(args.stringInput);    console.log(context.userEmail);    // Use parts of your codebase here  },});
```

The `args` parameter contains the arguments passed in from Retool, and the `context` parameter contains information about the user that called the function. Fill in the implementation of the function. Since this server connects to your codebase, you can use your existing infrastructure (ORM frameworks, helper functions, logging, testing, CI/CD, etc.) to enhance the developer experience.

## 3\. Call server-side functions from Retool

After registering server-side functions, you can call them from Retool apps like [any other resource](https://docs.retool.com/data-sources/quickstarts/resources). Search for the RPC resource you created and select the function you want to call. Retool automatically generates a form for you to fill in the arguments.

![RPC Query](https://docs.retool.comhttps://docs.retool.com/assets/images/17e8e56ef08026ae765db273aa1b64a8-1800-6673fddf3f2dd2b123e31326c3768962.jpg)

Enter the arguments and click **Run** to execute the function. Retool automatically checks the argument passed and displays an error if the types don't match or required fields are missing.

## 4\. Configure function permissions

You can configure permissions to control access to exposed functions within your organization. Unlike private APIs that require you to build your own authentication middleware, Retool RPC makes it easy to enforce user or [group-level](https://docs.retool.com/permissions/tutorial) access to functions.

```
rpc.register({  name: "randomFunctionWithPermissions",  arguments: {    stringInput: { type: "string", description: "A string input" },  },  permissions: {    userEmails: ["hello@world.com"],    groupNames: ["Hello world group"],  },  implementation: async (args, context) => {    return "Hello world!";  },});
```

By default, all functions are accessible to all users. If a `userEmails` or `groupNames` field is specified, only users with the specified email or in the specified group can call the function. If both are provided, users only need to satisfy one condition.

![RPC Permissions Error](https://docs.retool.comhttps://docs.retool.com/assets/images/690508ef05a144c53b3f56b6822549c2-1800-afd570f72e3e78c72ee0388948974689.jpg)

## 5\. Configure schema versioning

Retool RPC supports schema versioning to ensure exposed functions are always up-to-date. If you check `Require explicit version` on the resource form, you must increment the version on every server change. This is to ensure non-conflicting changes if multiple people are testing different schemas with the same resource.

![Retool RPC Enable Explicit Versioning](https://docs.retool.comhttps://docs.retool.com/assets/images/bc1ad08802f61319ed11befbc1a94495-1800-e3a773ac6a97582f374cc4bf104e35ab.jpg)

```
const rpc = new RetoolRPC({  apiToken: 'API_TOKEN',  host: 'HOST',  resourceId: 'RESOURCE_ID',  version: '0.0.1', // Increment this on every server change e.g., 0.0.1 -> 0.0.2 -> 0.0.3})
```

If left unchecked, Retool uses the last registered server's schema. This is useful for early development where you want to quickly iterate on your functions.

Retool prompts users to refresh their schema if they are running queries against an outdated schema. This can be done by clicking the refresh button on the **Schema** tab or by refreshing the page.

![Retool RPC Refresh Schema](https://docs.retool.comhttps://docs.retool.com/assets/images/e54c1ae1af17ce913dec73f310c1c0eb-1800-57b416b8d4d4c61a8e2425d692067c75.jpg)