# Retool RPC quickstart

Learn about the fundamentals of Retool RPC.

Retool RPC (Remote Procedure Call) is a fast, secure solution for connecting your own codebase to Retool. You define functions in your backend and then call them from Retool apps using a Retool RPC resource.

## Features

With Retool RPC, you can:

-   [Register functions from your codebase](/data-sources/tutorials/retool-rpc#2-define-server-side-functions) and use them in Retool apps.
-   [Configure function permissions](/data-sources/tutorials/retool-rpc#4-configure-function-permissions) to control access to exposed functions within your organization.
-   [Use schema versioning](/data-sources/tutorials/retool-rpc#5-schema-versioning) to ensure your exposed functions are always up-to-date.
-   [Ensure customer safety](#architecture-and-security) with its outbound-only architecture.

## Architecture and security

Retool RPC is an _outbound-only_ architecture, which means the registered server only makes outbound requests to Retool and never receives inbound requests.

On every start up, the RPC server registers itself and the functions it exposes to Retool. After that completes, the RPC server continuously polls for new requests from Retool in the following flow:

![RPC Architecture](https://docs.retool.comhttps://docs.retool.com/assets/images/5c3950242f14f4b37c7c3bf3990c4e2e-1800-5f1d44dec113ab8677fb51f2b6573371.jpg)

Retool stores query requests and responses in a messaging queue. The direction of the arrows represents the direction of the request.

-   The blue arrows represent _Pop Query_ requests, which poll for _Run Query_ requests.
-   The black arrows are _Run Query_ requests, which are made by calling functions in the Retool UI.

When a _Pop Query_ request detects a _Run Query_ request, it interacts with your codebase and then initiates the red flow. This sends a _Post Query Response_ to respond to the original _Run Query_ request.

Only making outbound requests ensures your codebase is never exposed to the internet, and that your data is secure.

Other security measures include:

-   Retool requires a valid access token and resource access for all RPC-related requests.
-   Each resource is given a different queue to ensure isolation between resources.