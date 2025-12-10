# Multiplayer for self-hosted Retool Apps

Learn how to set up multiplayer apps on a self-hosted deployment.

| Real-time Collaboration Availability |
| --- |
| Cloud | Generally Available | 
-   Available on all plans

 |
| Self-hosted Edge 3.75 or later | Public beta | 

-   Available on all plans

 |
| Self-hosted Stable 3.75 or later | Public beta | 

-   Available on all plans

 |

[Multiplayer](/apps/concepts/multiplayer) enables multiple users to make changes to the same app simultaneously. Similar to collaborative editing tools like Google Docs, users can see what others are working on and changes are reflected in real-time.

Use the instructions in this guide to set up multiplayer on a self-hosted deployment, which requires additional configuration.

## Multiplayer infrastructure

Enabling multiplayer for self-hosted Retool requires making several infrastructure changes:

1.  Deploy a new _multiplayer service_. This service manages the real-time editing state.
2.  Update your frontend proxy to route multiplayer traffic to the new multiplayer service.

Loading diagram...

The multiplayer service and the Retool editor frontend maintain a WebSocket connection. The multiplayer service also requires the ability to connect to the main Postgres database.

The following sections include more details about making this architecture change using Retool's [official retool-helm chart](/self-hosted/tutorials/kubernetes/helm) or a non-helm deployment.

## Configuring multiplayer with Kubernetes Helm

Before you get started, navigate to **Settings** > **Beta** and turn on the **Enable multiplayer editing org wide** setting.

If your organization is currently using a version of self-hosted Retool 3.253, please reach out to your account manager so that the Retool team can manually enable this feature.

Using the [official retool-helm chart](/self-hosted/tutorials/kubernetes/helm) is the easiest way to set up multiplayer.

Enable the service by setting the `multiplayer: enabled` option [in your values file](https://github.com/tryretool/retool-helm/blob/3e1759d575cfb05a18ff39ea12424658b766ddcb/values.yaml#L494).

You can also opt-in to use Retool's preconfigured [ingress rules](https://github.com/tryretool/retool-helm/blob/69a3d90cb736b1b6450684e0db74dad96d756306/charts/retool/templates/ingress.yaml#L33), or you can [configure them manually](#configure-web-proxy).

## Configuring multiplayer for non-Kubernetes Helm deployments

Before you get started, navigate to **Settings** > **Beta** and turn on the **Enable multiplayer editing org wide** setting.

If your organization is currently using a version of self-hosted Retool 3.253, please reach out to your account manager so that the Retool team can manually enable this feature.

First, provision resources to run the multiplayer service. Then, complete the steps in the following sections.

### Set environment variables

Set the following environment variables for the new container:

```
# Multiplayer-specific environment variablesSERVICE_TYPE=MULTIPLAYERMULTIPLAYER_SERVER_PORT=3009 # Configure to match your proxy settings (see Configure web proxy section).# Standard required environment variables. Their values should match the values used for the existing Retool backend service.COOKIE_INSECUREWEBSOCKET_ALLOWED_ORIGIN # Supports '*' wildcardPOSTGRES_HOSTPOSTGRES_PORTPOSTGRES_DBPOSTGRES_USERPOSTGRES_SSL_ENABLEDPOSTGRES_PASSWORDENCRYPTION_KEYJWT_SECRET
```

### Configure web proxy

Configure the web proxy to route traffic for `api/multiplayer/*` to the new multiplayer service. All other traffic should route to the regular Retool backend service.

The following code snippet is an example [nginx](https://www.f5.com/go/product/welcome-to-nginx) configuration that achieves this. Note that this example does not include SSL termination and omits unrelated settings, so your actual config may look slightly different.

```
# nginx/nginx.confhttp {  map $http_upgrade $connection_upgrade {    default upgrade;    '' close;  }  server {    listen 80;    server_name retool.app.localhost;    error_log /var/log/nginx/retool80.error_log debug;    location /api/multiplayer/ {      proxy_pass http://multiplayer:3009/api/multiplayer/;      proxy_http_version 1.1;      proxy_set_header Upgrade $http_upgrade;      proxy_set_header Connection $connection_upgrade;      proxy_set_header Host $host;    }    # Existing configuration to route traffic to Retool's API.    # This config must come after the /api/multiplayer config above since    # it is less specific.    location / {      proxy_pass http://api:3000/;      resolver 127.0.0.11 valid=30s;      add_header X-XSS-Protection "1; mode=block";      add_header X-Content-Type-Options nosniff;    }  }}
```

## Verify functionality

To verify that the feature is working, open an app in the Retool editor. If the multiplayer feature is enabled, you will see your avatar on the right side of the status bar.

The **Network** tab should show a WebSocket connection. The **Status** column should say `101` and the **Time** column should say `Pending` because the connection is left open.

![WebSocket connection](https://docs.retool.comhttps://docs.retool.com/assets/images/websocket_connection-7b77ba6d4110868344113e13d4eaf081.png)

The following screenshot shows example connection details. The expected response **Status Code** is `101 Switching Protocols`.

![Example connection details](https://docs.retool.comhttps://docs.retool.com/assets/images/example_connection_details-29ff2ac249252b76144f33590067d451.png)

## Troubleshooting

If multiplayer functionality isn’t working, or you see many repeated connection attempts in the **Network** tab, the proxy likely isn’t configured correctly. To confirm traffic is reaching the multiplayer service, check the service’s logs for messages such as `“Handle updated request for <url>” and “Handle new connection for <uuid>...”`.

If you don't see any logs from the multiplayer service, that can be an indicator that the routing is configured incorrectly, and that the traffic was directed to the backend service instead. Double check that your [web proxy](#configure-web-proxy) is configured correctly.

If you have any issues, please reach out to Retool Support and send your multiplayer service logs.