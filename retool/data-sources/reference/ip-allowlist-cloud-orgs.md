# Retool Cloud IP addresses

Learn how to give Retool Cloud access to your resources.

Retool Cloud organizations must ensure that any configured resources, such as APIs and databases, allow access from Retool's IP addresses. If you make use of inbound firewall rules, include the following IP addresses in its allowlist. Refer to your data source or firewall documentation for specific guidance.

Retool is gathering interest in a feature that would enable querying firewalled resources without allowlisting Retool’s IP address. To learn more or be considered for early access, contact [cloud-connect@retool.com](mailto:cloud-connect@retool.com).

By default, Retool uses the AWS `us-west-2` region, based in Oregon, US. To route resources through Europe or other regions, see the [outbound regions documentation](/data-sources/guides/connections/outbound-retool-regions).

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

If you use Retool Self-hosted, refer to the [self-hosted network and storage requirements](/self-hosted/reference/requirements) for additional details.