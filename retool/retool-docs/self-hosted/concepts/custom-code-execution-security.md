# Custom code execution security

Learn about the sandboxed environment for custom JavaScript and Python code in workflows.

The [code-executor](/self-hosted/concepts/architecture#code-executor) container executes arbitrary user-written code for custom JavaScript or Python libraries in [workflows](/workflows/). Retool recommends running [code-executor](/self-hosted/concepts/architecture#code-executor) with sandboxing enabled, for flow safety and data security reasons. But Retool does support running without sandboxing enabled, as it requires privileged container access, which some organizations do not allow.

[Privileged](https://docs.docker.com/reference/cli/docker/container/run/#privileged) container access is commonly restricted by default and why Retool allows code-executor to run in _unprivileged_ mode. Should this be the case, Retool recommends an exception be made so that Retool can run as a trusted product or framework. This will allow code-executor to safely manage your operational code.

## Security, functionality, and usability

Retool follows three core philosophies when developing the self-hosted architecture: _security_, _functionality_, and _usability_.

| Priority | Description |
| --- | --- |
| Security | Protect systems and data with strong safeguards. |
| Functionality | Build powerful and flexible features. |
| Usability | Provide straightforward and low-friction experiences. |

Too much focus on one priority can be at the detriment of the others. Retool's approach is to always strike the right balance across all three.

Due to the potential impact that executing arbitrary code can have, Retool prioritizes security and functionality above usability. As such, Retool's architecture is built so that this custom code is executed in a secure, sandboxed environment but without arbitrary restrictions. This approach ensures that customers don't have to review and ensure that all custom code written by their users is free from bugs or malicious code.

## Sandboxed environment with NsJail

Retool uses [NsJail](https://github.com/google/nsjail), a process isolation tool for Linux, to securely execute custom code. NsJail levegages Linux kernel features such as namespaces, control groups (cgroups), and [seccomp-bpf](https://en.wikipedia.org/wiki/Seccomp) [syscall](https://man7.org/linux/man-pages/man2/syscall.2.html) filters to isolate custom code from the rest of the system.

By doing so, NsJail is able to isolate the file system, restrict network access, and enforce CPU and memory limits to prevent any single workflow from impacting overall system stability.

## Priviledged and unprivileged modes

Docker containers can be run in either _unprivileged_ or _privileged_ mode.

| Mode | Description |
| --- | --- |
| Unprivileged | If the container cannot run with `--privileged`, NsJail cannot apply its sandbox. In this case, custom code runs without Retool’s isolation safeguards, and you must fully trust all user-written code. |
| Privileged | In self-hosted Retool, the code-executor container is configured with Docker’s `--privileged` flag. This allows NsJail to configure the kernel features required for sandboxing. NsJail then executes user code inside a jailed process with reduced privileges. |

The code-executor container is configured to run in privileged mode by default. Retool only uses the minimum amount of elevated permissions necessary to implement sandboxing and relinquishes these once no longer required.

Only the code-executor container is configured to run in privileged mode—all other backend services operate separately without any form of elevated permissions.

Retool strongly recommends that self-hosted organizations always use privileged mode unless there are specific reasons which prevent this.

## Exceptions for using unprivileged mode

In some cases, it may not be possible for a self-hosted deployment instance to run code-executor in priviledged mode. For instance:

-   Managed container orchestration environments, such as [GKE Autopilot](https://cloud.google.com/kubernetes-engine/docs/concepts/autopilot-overview) and [AWS Fargate](https://aws.amazon.com/fargate/), do not allow the use of privileged containers.
-   Kubernetes clusters with pod security policies can explicitly block privileged containers.

Retool provides customers with the option of [running the container in unprivileged mode](/self-hosted/guides/code-executor-security-privileges) for these types of situations. When you configure code-exector to use unprivileged mode, however, many of the safeguards that sandboxing provide are no longer in place. This assumes that you fully trust all user-written custom code that is executed.

## Risks of non-sandboxed custom code environment

A non-sandboxed environment should only be used if an organization can trust that all users will not write code that is either malicious or critically flawed.

| Risk Category | Examples |
| --- | --- |
| Data risks | Exfiltrating credentials or sensitive data to an external attacker; accessing or manipulating restricted data. |
| Account risks | Compromising or taking control of other user accounts. |
| Execution risks | Interfering with future code execution. Bugs or malicious code can cause unexpected or unstable results. |
| System risks | Damaging the deployment instance by deleting or modifying critical system files. Bugs in user code can also cause unintended damage, such as erroneous deletion of files or unpredictable outcomes. |
| External misuse | Coordinating targeted attacks using the deployment instance. |