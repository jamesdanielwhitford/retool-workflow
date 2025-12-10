# Configure code-executor security and privileges

Learn how to disable the default security configuration for code-executor or run in unprivileged mode.

Retool strongly recommends running the `code-executor` container in priviledged modes so that [custom code executes in a sandboxed environment](/self-hosted/concepts/custom-code-execution-security). You should only use unprivileged mode if it is not possible for your deployment to use privileged mode.

The [code-executor](/self-hosted/quickstart#containers-and-services) service uses a default security configuration. It also runs in a privileged mode that runs workflow code in a sandboxed environment.

## Disable default security configuration

If necessary, you can explicitly disable the default security configuration for a link-local address. This is useful if privileged access (e,g, `NET_ADMIN`) cannot be given to the code-executor service container.

First, run the following startup commands with elevated privileges:

```
iptables-legacy -A OUTPUT -d 169.254.0.0/16 -m owner --uid-owner retool_user -j DROP
```

```
iptables-legacy -A OUTPUT -d 192.168.0.0/16 -m owner --uid-owner retool_user -j DROP
```

Next, set the `DISABLE_IPTABLES_SECURITY_CONFIGURATION` environment variable to `true`.

```
DISABLE_IPTABLES_SECURITY_CONFIGURATION=true
```

## Run code-executor in unprivileged mode

The Code executor service uses [NsJail](https://github.com/google/nsjail) to sandbox code execution. NsJail requires [privileged](https://docs.docker.com/reference/cli/docker/container/run/#privileged) container access. If your deployment framework does not support privileged access, (e.g., [ECS Fargate](https://docs.aws.amazon.com/AmazonECS/latest/bestpracticesguide/fargate-security-considerations.html), you can set the `CONTAINER_UNPRIVILEGED_MODE` environment variable to `true`. While you can run without NsJail, we recommend using privileged mode with NsJail enabled whenever possible, as it provides sandboxing and stronger security.

```
CONTAINER_UNPRIVILEGED_MODE=true
```

This environment variable is also used to disable default security configs for link-local address to prevent EC2 metadata leaks. You must also run the startup commands to [disable the default security configuration](#disable-default-security-configuration).