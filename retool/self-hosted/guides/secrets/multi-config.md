# Configure multiple Secrets Manager configurations

| Multiple Secrets Manager configurations Availability |
| --- |
| Self-hosted Edge 3.300 or later | Public beta | 
-   enterprise

 |
| Self-hosted Stable 3.300 or later | Public beta | 

-   enterprise

 |

You can create multiple [Secrets Manager](/self-hosted/guides/secrets/) configurations if you need to retrieve secrets from different locations.

## Enable the multiple configurations beta

Multiple configurations for Secrets Manager is currently in public beta. Admins can enable this functionality from the **Beta** page in your Retool organization's settings.

## Create additional configurations

You configure additional secrets managers using the same options as a single configuration. You can add multiple configurations for any supported secrets manager provider.

Click **Add Secrets Manager** and then select the configuration to create. You then provide the required settings based on whether you are configuring [AWS](/self-hosted/guides/secrets/aws), [HashiCorp Vault](/self-hosted/guides/secrets/hashicorp-vault), or [Google Cloud Platform](/self-hosted/guides/secrets/gcp).

Each configuration requires a unique string identifier (e.g., `vault_2`) so that it can be referenced across Retool.

![Multiple configurations.](https://docs.retool.comhttps://docs.retool.com/assets/images/multiple-secrets-5b81406067e55372a5cf25b4629f75c7.png)

## Reference secrets from different configurations

How you reference secrets with multiple configurations is slightly different once you start using multiple configurations, as each configuration's identifier must now also be included in the `{{ }}` expression.

Reference multiple configurations

```
{{ secrets['CONFIGURATION_NAME']['KEY_NAME']}}{{ secrets['gcp_1']['secret3'] }}{{ secrets['aws_1']['secret3'] }}{{ secrets['vault_1']['secret3'] }}
```

![Reference secrets from different configurations.](https://docs.retool.comhttps://docs.retool.com/assets/images/multi-secrets-ref-2efa965ee03a476c41e5469df9b17367.png)

## Select a different default configuration

Once you add a configuration, the previous secrets manager you configured is automatically set as the default. Any existing secrets references that don't include the configuration name are parsed as aliases that point to the default configuration.

For example, if the default configuration is named `gcp_1`, you can reference a secret named `secret_1` using either:

-   `{{ secrets['secret_1'] }}`
-   `{{ secrets['gcp_1']['secret_1'] }}`

If necessary, you can select a different configuration to operate as the default from the **Secrets Manager** settings page. Click to view options for the configuration and set it to the default.

If you change the default configuration to `aws_1` but currently use `{{ secrets['secret_1'] }}`, this would then point to `{{ secrets['aws_1']['secret_1'] }}`.

Changing the default configuration will cause any existing alias references—without the configuration identifier—to point to the newly selected default, and potentially break existing usage. Before you make changes, ensure you verify all existing references to secrets so they include the configuration name.