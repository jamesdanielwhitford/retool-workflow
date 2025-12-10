# Configure Retool outbound regions for Retool Cloud

Learn how to route resources through different regions.

By default, traffic routes through the `us-west-2` region, based in Oregon, US. Retool’s European infrastructure is hosted in Frankfurt (AWS’s `eu-central-1` region), while our Asia-Pacific infrastructure is hosted in Singapore (AWS's `ap-southeast-1` region). You can select an outbound region that is closest to your resource and reduce query latency.

Outbound regions do not affect where Retool stores your applications or data. Queries run through Retool's primary region in `us-west-2` regardless of the outbound region you have set.

## Update inbound firewall rules

To allow Retool access from one of its outbound regions, you must include the necessary IP addresses in your allowlist if you use inbound firewall rules. You can also use the [Get IP Allowlist by Region](/api/get-ip-allowlist-by-region) endpoint to retrieve this list programmatically.

### us-west-2

CIDR IP addresses

```
35.90.103.132/3044.208.168.68/30
```

Individual IP addresses

```
35.90.103.13235.90.103.13335.90.103.13435.90.103.13544.208.168.6844.208.168.6944.208.168.7044.208.168.71
```

### eu-central-1

CIDR IP addresses

```
3.77.79.248/30
```

Individual IP addresses

```
3.77.79.2483.77.79.2493.77.79.2503.77.79.251
```

### ap-southeast-1

Individual IP addresses

```
47.128.165.25254.169.175.7154.255.139.141
```

## Set a default outbound region

Use the following steps to set a default region from which Retool accesses your data sources.

1.  Go to your organization's [Advanced](https://login.retool.com/auth/login?source=docs&redirectOnLogin=settings/advanced) settings.
2.  In **Other Options** > **Default Retool outbound region**, select **Set Region**.
3.  Choose your preferred default region. Confirm you've added the necessary IP addresses to your allowlist if your organization enforces inbound firewall rules.
4.  Save the region.

## Override default outbound regions

Use the following steps to set the outbound region for an individual resource. This overrides the organization default.

1.  Go to the resource's configuration page.
2.  In **Advanced options**, select **Override default outbound Retool region**. If you don't see this setting, [reach out](https://docs.retool.com/page/contact-support) to the Retool team.
3.  Select your region in the **Outbound Retool Region** setting.
4.  If it's available on your resource, select **Test Connection** to confirm your resource still works.
5.  Save your changes. Your resource now automatically uses the selected region.

![Override resource region](https://docs.retool.comhttps://docs.retool.com/assets/images/0dfe27b7-ac9e-4d31-b302-36a122c2ac77-d6b59432a23430a88f2652df4ef11bf4.png)