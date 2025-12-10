# Workflows environment variables

Reference documentation for Retool Workflows-related environment variables.

Workflow environment variables available for use with [Self-hosted Retool](/self-hosted/) deployments. These environment variables specifically can be applied to the `api`, `workflows-worker`, and `workflows-backend` [services](/self-hosted/concepts/architecture#containers-and-services).

Only configure environment variables when needed. You can configure many environment variables from your organization's **Settings** rather than directly editing your deployment's configuration file.

You must restart your instance after setting any variables for them to take effect.

### `AGENT_EVALS_S3_ACCESS_KEY_ID`

The Amazon S3 access key ID for running agent evals.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M90.86,50.89a12,12,0,0,0-21.72,0l-64,136a12,12,0,0,0,21.71,10.22L42.44,164h75.12l15.58,33.11a12,12,0,0,0,21.72-10.22ZM53.74,140,80,84.18,106.27,140ZM200,84c-13.85,0-24.77,3.86-32.45,11.48a12,12,0,1,0,16.9,17c3-3,8.26-4.52,15.55-4.52,11,0,20,7.18,20,16v4.39A47.28,47.28,0,0,0,200,124c-24.26,0-44,17.94-44,40s19.74,40,44,40a47.18,47.18,0,0,0,22-5.38A12,12,0,0,0,244,192V124C244,101.94,224.26,84,200,84Zm0,96c-11,0-20-7.18-20-16s9-16,20-16,20,7.18,20,16S211,180,200,180Z"></path></svg></span>string</td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">null</code></td></tr></tbody></table>

Examples

```
AKIAIOSFODNN7EXAMPLE
```

* * *

### `AGENT_EVALS_S3_BUCKET`

The Amazon S3 bucket for running agent evals.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M90.86,50.89a12,12,0,0,0-21.72,0l-64,136a12,12,0,0,0,21.71,10.22L42.44,164h75.12l15.58,33.11a12,12,0,0,0,21.72-10.22ZM53.74,140,80,84.18,106.27,140ZM200,84c-13.85,0-24.77,3.86-32.45,11.48a12,12,0,1,0,16.9,17c3-3,8.26-4.52,15.55-4.52,11,0,20,7.18,20,16v4.39A47.28,47.28,0,0,0,200,124c-24.26,0-44,17.94-44,40s19.74,40,44,40a47.18,47.18,0,0,0,22-5.38A12,12,0,0,0,244,192V124C244,101.94,224.26,84,200,84Zm0,96c-11,0-20-7.18-20-16s9-16,20-16,20,7.18,20,16S211,180,200,180Z"></path></svg></span>string</td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">null</code></td></tr></tbody></table>

Examples

```
retool-agent-evals
```

* * *

### `AGENT_EVALS_S3_REGION`

The Amazon S3 region for running agent evals.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M90.86,50.89a12,12,0,0,0-21.72,0l-64,136a12,12,0,0,0,21.71,10.22L42.44,164h75.12l15.58,33.11a12,12,0,0,0,21.72-10.22ZM53.74,140,80,84.18,106.27,140ZM200,84c-13.85,0-24.77,3.86-32.45,11.48a12,12,0,1,0,16.9,17c3-3,8.26-4.52,15.55-4.52,11,0,20,7.18,20,16v4.39A47.28,47.28,0,0,0,200,124c-24.26,0-44,17.94-44,40s19.74,40,44,40a47.18,47.18,0,0,0,22-5.38A12,12,0,0,0,244,192V124C244,101.94,224.26,84,200,84Zm0,96c-11,0-20-7.18-20-16s9-16,20-16,20,7.18,20,16S211,180,200,180Z"></path></svg></span>string</td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">null</code></td></tr></tbody></table>

Examples

```
us-west-2
```

* * *

### `AGENT_EVALS_S3_SECRET_ACCESS_KEY`

The Amazon S3 secret access key for running agent evals.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M90.86,50.89a12,12,0,0,0-21.72,0l-64,136a12,12,0,0,0,21.71,10.22L42.44,164h75.12l15.58,33.11a12,12,0,0,0,21.72-10.22ZM53.74,140,80,84.18,106.27,140ZM200,84c-13.85,0-24.77,3.86-32.45,11.48a12,12,0,1,0,16.9,17c3-3,8.26-4.52,15.55-4.52,11,0,20,7.18,20,16v4.39A47.28,47.28,0,0,0,200,124c-24.26,0-44,17.94-44,40s19.74,40,44,40a47.18,47.18,0,0,0,22-5.38A12,12,0,0,0,244,192V124C244,101.94,224.26,84,200,84Zm0,96c-11,0-20-7.18-20-16s9-16,20-16,20,7.18,20,16S211,180,200,180Z"></path></svg></span>string</td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">null</code></td></tr></tbody></table>

Examples

```
wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY
```

* * *

### `CODE_EXECUTOR_INGRESS_DOMAIN`

The domain for the **code-executor** service that executes arbitrary user-defined JavaScript and Python code with installed custom libraries. The value depends on your deployment configuration, but must include a protocol (`http://` or `https://`).

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M90.86,50.89a12,12,0,0,0-21.72,0l-64,136a12,12,0,0,0,21.71,10.22L42.44,164h75.12l15.58,33.11a12,12,0,0,0,21.72-10.22ZM53.74,140,80,84.18,106.27,140ZM200,84c-13.85,0-24.77,3.86-32.45,11.48a12,12,0,1,0,16.9,17c3-3,8.26-4.52,15.55-4.52,11,0,20,7.18,20,16v4.39A47.28,47.28,0,0,0,200,124c-24.26,0-44,17.94-44,40s19.74,40,44,40a47.18,47.18,0,0,0,22-5.38A12,12,0,0,0,244,192V124C244,101.94,224.26,84,200,84Zm0,96c-11,0-20-7.18-20-16s9-16,20-16,20,7.18,20,16S211,180,200,180Z"></path></svg></span>string</td></tr><tr><td><a class="glossary glossary-format"><span class="key">Format</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M208,56V88a8,8,0,0,1-16,0V64H136V192h24a8,8,0,0,1,0,16H96a8,8,0,0,1,0-16h24V64H64V88a8,8,0,0,1-16,0V56a8,8,0,0,1,8-8H200A8,8,0,0,1,208,56Z"></path></svg></span><a class="glossary glossary-format-CODE_EXECUTOR_INGRESS_DOMAIN">Plain Text</a></td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">null</code></td></tr></tbody></table>

Examples

```
code-executor.example.com
```

* * *

### `CUSTOM_API_KEY`

An API key to authenticate [workflow webhook requests](/workflows/guides/webhooks). Add to the request as an `x-api-key` header to trigger workflows.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M90.86,50.89a12,12,0,0,0-21.72,0l-64,136a12,12,0,0,0,21.71,10.22L42.44,164h75.12l15.58,33.11a12,12,0,0,0,21.72-10.22ZM53.74,140,80,84.18,106.27,140ZM200,84c-13.85,0-24.77,3.86-32.45,11.48a12,12,0,1,0,16.9,17c3-3,8.26-4.52,15.55-4.52,11,0,20,7.18,20,16v4.39A47.28,47.28,0,0,0,200,124c-24.26,0-44,17.94-44,40s19.74,40,44,40a47.18,47.18,0,0,0,22-5.38A12,12,0,0,0,244,192V124C244,101.94,224.26,84,200,84Zm0,96c-11,0-20-7.18-20-16s9-16,20-16,20,7.18,20,16S211,180,200,180Z"></path></svg></span>string</td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">null</code></td></tr></tbody></table>

Examples

```
retool_wk_2ed0cfe975474f4091fbe603d975d7b7
```

* * *

### `TEMPORAL_TASKQUEUE_WORKFLOW`

The task queue for the Temporal cluster. Used by clients connecting to Temporal for all Retool Workflow-related requests (enqueue, query, etc.). This value should match `WORKER_TEMPORAL_TASKQUEUE`.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M90.86,50.89a12,12,0,0,0-21.72,0l-64,136a12,12,0,0,0,21.71,10.22L42.44,164h75.12l15.58,33.11a12,12,0,0,0,21.72-10.22ZM53.74,140,80,84.18,106.27,140ZM200,84c-13.85,0-24.77,3.86-32.45,11.48a12,12,0,1,0,16.9,17c3-3,8.26-4.52,15.55-4.52,11,0,20,7.18,20,16v4.39A47.28,47.28,0,0,0,200,124c-24.26,0-44,17.94-44,40s19.74,40,44,40a47.18,47.18,0,0,0,22-5.38A12,12,0,0,0,244,192V124C244,101.94,224.26,84,200,84Zm0,96c-11,0-20-7.18-20-16s9-16,20-16,20,7.18,20,16S211,180,200,180Z"></path></svg></span>string</td></tr><tr><td><a class="glossary glossary-format"><span class="key">Format</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M208,56V88a8,8,0,0,1-16,0V64H136V192h24a8,8,0,0,1,0,16H96a8,8,0,0,1,0-16h24V64H64V88a8,8,0,0,1-16,0V56a8,8,0,0,1,8-8H200A8,8,0,0,1,208,56Z"></path></svg></span><a class="glossary glossary-format-TEMPORAL_TASKQUEUE_WORKFLOW">Plain Text</a></td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">workflows</code></td></tr></tbody></table>

Examples

```
workflows
```

* * *

### `WORKER_TEMPORAL_TASKQUEUE`

The task queue for the Temporal worker. Used by workers connecting to Temporal for all Retool Workflow-related requests (enqueue, query, etc.). This value should match `TEMPORAL_TASKQUEUE_WORKFLOW`.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M90.86,50.89a12,12,0,0,0-21.72,0l-64,136a12,12,0,0,0,21.71,10.22L42.44,164h75.12l15.58,33.11a12,12,0,0,0,21.72-10.22ZM53.74,140,80,84.18,106.27,140ZM200,84c-13.85,0-24.77,3.86-32.45,11.48a12,12,0,1,0,16.9,17c3-3,8.26-4.52,15.55-4.52,11,0,20,7.18,20,16v4.39A47.28,47.28,0,0,0,200,124c-24.26,0-44,17.94-44,40s19.74,40,44,40a47.18,47.18,0,0,0,22-5.38A12,12,0,0,0,244,192V124C244,101.94,224.26,84,200,84Zm0,96c-11,0-20-7.18-20-16s9-16,20-16,20,7.18,20,16S211,180,200,180Z"></path></svg></span>string</td></tr><tr><td><a class="glossary glossary-format"><span class="key">Format</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M208,56V88a8,8,0,0,1-16,0V64H136V192h24a8,8,0,0,1,0,16H96a8,8,0,0,1,0-16h24V64H64V88a8,8,0,0,1-16,0V56a8,8,0,0,1,8-8H200A8,8,0,0,1,208,56Z"></path></svg></span><a class="glossary glossary-format-WORKER_TEMPORAL_TASKQUEUE">Plain Text</a></td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">workflows</code></td></tr></tbody></table>

Examples

```
workflows
```

* * *

### `WORKFLOW_BACKEND_HOST`

The hostname for all Retool Workflow-related backend requests, such as querying resources, updating workflow status, and storing block results and logs. The value depends on your deployment configuration, but must include a protocol (`http://` or `https://`).

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M90.86,50.89a12,12,0,0,0-21.72,0l-64,136a12,12,0,0,0,21.71,10.22L42.44,164h75.12l15.58,33.11a12,12,0,0,0,21.72-10.22ZM53.74,140,80,84.18,106.27,140ZM200,84c-13.85,0-24.77,3.86-32.45,11.48a12,12,0,1,0,16.9,17c3-3,8.26-4.52,15.55-4.52,11,0,20,7.18,20,16v4.39A47.28,47.28,0,0,0,200,124c-24.26,0-44,17.94-44,40s19.74,40,44,40a47.18,47.18,0,0,0,22-5.38A12,12,0,0,0,244,192V124C244,101.94,224.26,84,200,84Zm0,96c-11,0-20-7.18-20-16s9-16,20-16,20,7.18,20,16S211,180,200,180Z"></path></svg></span>string</td></tr><tr><td><a class="glossary glossary-format"><span class="key">Format</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M208,56V88a8,8,0,0,1-16,0V64H136V192h24a8,8,0,0,1,0,16H96a8,8,0,0,1,0-16h24V64H64V88a8,8,0,0,1-16,0V56a8,8,0,0,1,8-8H200A8,8,0,0,1,208,56Z"></path></svg></span><a class="glossary glossary-format-WORKFLOW_BACKEND_HOST">Plain Text</a></td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">null</code></td></tr></tbody></table>

Examples

```
http://workflow-backend
```

* * *

### `WORKFLOW_TEMPORAL_ACTIVITY_TASK_POLLERS`

The number of [Temporal activity task pollers](https://typescript.temporal.io/api/interfaces/worker.WorkerOptions#maxconcurrentactivitytaskpolls) that concurrently run.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M200,20H56A20,20,0,0,0,36,40V216a20,20,0,0,0,20,20H200a20,20,0,0,0,20-20V40A20,20,0,0,0,200,20Zm-4,192H60V44H196ZM80,76A12,12,0,0,1,92,64h72a12,12,0,0,1,0,24H92A12,12,0,0,1,80,76Zm40,52a16,16,0,1,1-16-16A16,16,0,0,1,120,128Zm48,0a16,16,0,1,1-16-16A16,16,0,0,1,168,128Zm-48,48a16,16,0,1,1-16-16A16,16,0,0,1,120,176Zm48,0a16,16,0,1,1-16-16A16,16,0,0,1,168,176Z"></path></svg></span>number</td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">2</code></td></tr></tbody></table>

Examples

```
2
```

* * *

### `WORKFLOW_TEMPORAL_CLUSTER_FRONTEND_HOST`

The hostname for the Temporal cluster. If you're using [Temporal Cloud](https://temporal.io/cloud/), your host may end with `.tmprl.cloud`. This environment variable does not need to be set if using [Retool-managed Temporal cluster](/self-hosted/concepts/temporal#compare-options).

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M90.86,50.89a12,12,0,0,0-21.72,0l-64,136a12,12,0,0,0,21.71,10.22L42.44,164h75.12l15.58,33.11a12,12,0,0,0,21.72-10.22ZM53.74,140,80,84.18,106.27,140ZM200,84c-13.85,0-24.77,3.86-32.45,11.48a12,12,0,1,0,16.9,17c3-3,8.26-4.52,15.55-4.52,11,0,20,7.18,20,16v4.39A47.28,47.28,0,0,0,200,124c-24.26,0-44,17.94-44,40s19.74,40,44,40a47.18,47.18,0,0,0,22-5.38A12,12,0,0,0,244,192V124C244,101.94,224.26,84,200,84Zm0,96c-11,0-20-7.18-20-16s9-16,20-16,20,7.18,20,16S211,180,200,180Z"></path></svg></span>string</td></tr><tr><td><a class="glossary glossary-format"><span class="key">Format</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M208,56V88a8,8,0,0,1-16,0V64H136V192h24a8,8,0,0,1,0,16H96a8,8,0,0,1,0-16h24V64H64V88a8,8,0,0,1-16,0V56a8,8,0,0,1,8-8H200A8,8,0,0,1,208,56Z"></path></svg></span><a class="glossary glossary-format-WORKFLOW_TEMPORAL_CLUSTER_FRONTEND_HOST">Plain Text</a></td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">null</code></td></tr></tbody></table>

Examples

```
org.example.tmprl.cloud
```

* * *

### `WORKFLOW_TEMPORAL_CLUSTER_FRONTEND_PORT`

The port for the Temporal cluster.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M200,20H56A20,20,0,0,0,36,40V216a20,20,0,0,0,20,20H200a20,20,0,0,0,20-20V40A20,20,0,0,0,200,20Zm-4,192H60V44H196ZM80,76A12,12,0,0,1,92,64h72a12,12,0,0,1,0,24H92A12,12,0,0,1,80,76Zm40,52a16,16,0,1,1-16-16A16,16,0,0,1,120,128Zm48,0a16,16,0,1,1-16-16A16,16,0,0,1,168,128Zm-48,48a16,16,0,1,1-16-16A16,16,0,0,1,120,176Zm48,0a16,16,0,1,1-16-16A16,16,0,0,1,168,176Z"></path></svg></span>number</td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">7233</code></td></tr></tbody></table>

Examples

```
7233
```

* * *

### `WORKFLOW_TEMPORAL_CLUSTER_NAMESPACE`

The namespace for the Temporal cluster.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M90.86,50.89a12,12,0,0,0-21.72,0l-64,136a12,12,0,0,0,21.71,10.22L42.44,164h75.12l15.58,33.11a12,12,0,0,0,21.72-10.22ZM53.74,140,80,84.18,106.27,140ZM200,84c-13.85,0-24.77,3.86-32.45,11.48a12,12,0,1,0,16.9,17c3-3,8.26-4.52,15.55-4.52,11,0,20,7.18,20,16v4.39A47.28,47.28,0,0,0,200,124c-24.26,0-44,17.94-44,40s19.74,40,44,40a47.18,47.18,0,0,0,22-5.38A12,12,0,0,0,244,192V124C244,101.94,224.26,84,200,84Zm0,96c-11,0-20-7.18-20-16s9-16,20-16,20,7.18,20,16S211,180,200,180Z"></path></svg></span>string</td></tr><tr><td><a class="glossary glossary-format"><span class="key">Format</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M208,56V88a8,8,0,0,1-16,0V64H136V192h24a8,8,0,0,1,0,16H96a8,8,0,0,1,0-16h24V64H64V88a8,8,0,0,1-16,0V56a8,8,0,0,1,8-8H200A8,8,0,0,1,208,56Z"></path></svg></span><a class="glossary glossary-format-WORKFLOW_TEMPORAL_CLUSTER_NAMESPACE">Plain Text</a></td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">workflows</code></td></tr></tbody></table>

Examples

```
workflows
```

* * *

### `WORKFLOW_TEMPORAL_CONCURRENT_ACTIVITIES_LIMIT`

The maximum number of concurrent activities that can be executed by a single workflow. Refer to the [Temporal documentation](https://typescript.temporal.io/api/interfaces/worker.WorkerOptions#maxconcurrentactivitytaskexecutions) for more information.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M200,20H56A20,20,0,0,0,36,40V216a20,20,0,0,0,20,20H200a20,20,0,0,0,20-20V40A20,20,0,0,0,200,20Zm-4,192H60V44H196ZM80,76A12,12,0,0,1,92,64h72a12,12,0,0,1,0,24H92A12,12,0,0,1,80,76Zm40,52a16,16,0,1,1-16-16A16,16,0,0,1,120,128Zm48,0a16,16,0,1,1-16-16A16,16,0,0,1,168,128Zm-48,48a16,16,0,1,1-16-16A16,16,0,0,1,120,176Zm48,0a16,16,0,1,1-16-16A16,16,0,0,1,168,176Z"></path></svg></span>number</td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">10</code></td></tr></tbody></table>

Examples

```
10
```

* * *

### `WORKFLOW_TEMPORAL_CONCURRENT_TASKS_LIMIT`

The maximum number of concurrent tasks that can be executed by a single workflow. Refer to the [Temporal documentation](https://typescript.temporal.io/api/interfaces/worker.WorkerOptions#maxconcurrentworkflowtaskexecutions) for more information.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M200,20H56A20,20,0,0,0,36,40V216a20,20,0,0,0,20,20H200a20,20,0,0,0,20-20V40A20,20,0,0,0,200,20Zm-4,192H60V44H196ZM80,76A12,12,0,0,1,92,64h72a12,12,0,0,1,0,24H92A12,12,0,0,1,80,76Zm40,52a16,16,0,1,1-16-16A16,16,0,0,1,120,128Zm48,0a16,16,0,1,1-16-16A16,16,0,0,1,168,128Zm-48,48a16,16,0,1,1-16-16A16,16,0,0,1,120,176Zm48,0a16,16,0,1,1-16-16A16,16,0,0,1,168,176Z"></path></svg></span>number</td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">10</code></td></tr></tbody></table>

Examples

```
10
```

* * *

### `WORKFLOW_TEMPORAL_OPENTELEMETRY_COLLECTOR`

The [OpenTelemetry collector](https://opentelemetry.io/docs/collector/) endpoint for [Temporal Worker metrics](https://docs.temporal.io/references/sdk-metrics).

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M90.86,50.89a12,12,0,0,0-21.72,0l-64,136a12,12,0,0,0,21.71,10.22L42.44,164h75.12l15.58,33.11a12,12,0,0,0,21.72-10.22ZM53.74,140,80,84.18,106.27,140ZM200,84c-13.85,0-24.77,3.86-32.45,11.48a12,12,0,1,0,16.9,17c3-3,8.26-4.52,15.55-4.52,11,0,20,7.18,20,16v4.39A47.28,47.28,0,0,0,200,124c-24.26,0-44,17.94-44,40s19.74,40,44,40a47.18,47.18,0,0,0,22-5.38A12,12,0,0,0,244,192V124C244,101.94,224.26,84,200,84Zm0,96c-11,0-20-7.18-20-16s9-16,20-16,20,7.18,20,16S211,180,200,180Z"></path></svg></span>string</td></tr><tr><td><a class="glossary glossary-format"><span class="key">Format</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M208,56V88a8,8,0,0,1-16,0V64H136V192h24a8,8,0,0,1,0,16H96a8,8,0,0,1,0-16h24V64H64V88a8,8,0,0,1-16,0V56a8,8,0,0,1,8-8H200A8,8,0,0,1,208,56Z"></path></svg></span><a class="glossary glossary-format-WORKFLOW_TEMPORAL_OPENTELEMETRY_COLLECTOR">Plain Text</a></td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">null</code></td></tr></tbody></table>

Examples

```
http://open-telemetry-collector-opentelemetry-collector:4318
```

* * *

### `WORKFLOW_TEMPORAL_SERVER_NAME_OVERRIDE`

The server name override for the Temporal cluster. This overrides the target name (SNI) used for TLS host name checking. It can be useful if you have reverse proxy in front of Temporal server and you need to override the SNI to direct traffic to the appropriate backend server based on custom routing rules. Connections can be refused if the provided SNI does not match the expected host. Adding this override should be done with care. This does not need to be set if using [Retool-managed Temporal cluster](/self-hosted/concepts/temporal.mdx#compare-options).

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M90.86,50.89a12,12,0,0,0-21.72,0l-64,136a12,12,0,0,0,21.71,10.22L42.44,164h75.12l15.58,33.11a12,12,0,0,0,21.72-10.22ZM53.74,140,80,84.18,106.27,140ZM200,84c-13.85,0-24.77,3.86-32.45,11.48a12,12,0,1,0,16.9,17c3-3,8.26-4.52,15.55-4.52,11,0,20,7.18,20,16v4.39A47.28,47.28,0,0,0,200,124c-24.26,0-44,17.94-44,40s19.74,40,44,40a47.18,47.18,0,0,0,22-5.38A12,12,0,0,0,244,192V124C244,101.94,224.26,84,200,84Zm0,96c-11,0-20-7.18-20-16s9-16,20-16,20,7.18,20,16S211,180,200,180Z"></path></svg></span>string</td></tr><tr><td><a class="glossary glossary-format"><span class="key">Format</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M208,56V88a8,8,0,0,1-16,0V64H136V192h24a8,8,0,0,1,0,16H96a8,8,0,0,1,0-16h24V64H64V88a8,8,0,0,1-16,0V56a8,8,0,0,1,8-8H200A8,8,0,0,1,208,56Z"></path></svg></span><a class="glossary glossary-format-WORKFLOW_TEMPORAL_SERVER_NAME_OVERRIDE">Plain Text</a></td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">null</code></td></tr></tbody></table>

Examples

```
other.domain.tmprl.cld
```

* * *

### `WORKFLOW_TEMPORAL_SERVER_ROOT_CA_CRT`

Base64 encoded [PEM certificate](https://typescript.temporal.io/api/interfaces/client.TLSConfig#serverrootcacertificate) for the root CA of the Temporal cluster. This does not need to be set if using [Retool-managed Temporal cluster](/self-hosted/concepts/temporal.mdx#compare-options).

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M90.86,50.89a12,12,0,0,0-21.72,0l-64,136a12,12,0,0,0,21.71,10.22L42.44,164h75.12l15.58,33.11a12,12,0,0,0,21.72-10.22ZM53.74,140,80,84.18,106.27,140ZM200,84c-13.85,0-24.77,3.86-32.45,11.48a12,12,0,1,0,16.9,17c3-3,8.26-4.52,15.55-4.52,11,0,20,7.18,20,16v4.39A47.28,47.28,0,0,0,200,124c-24.26,0-44,17.94-44,40s19.74,40,44,40a47.18,47.18,0,0,0,22-5.38A12,12,0,0,0,244,192V124C244,101.94,224.26,84,200,84Zm0,96c-11,0-20-7.18-20-16s9-16,20-16,20,7.18,20,16S211,180,200,180Z"></path></svg></span>string</td></tr><tr><td><a class="glossary glossary-format"><span class="key">Format</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M208,56V88a8,8,0,0,1-16,0V64H136V192h24a8,8,0,0,1,0,16H96a8,8,0,0,1,0-16h24V64H64V88a8,8,0,0,1-16,0V56a8,8,0,0,1,8-8H200A8,8,0,0,1,208,56Z"></path></svg></span><a class="glossary glossary-format-WORKFLOW_TEMPORAL_SERVER_ROOT_CA_CRT">Plain Text</a></td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">null</code></td></tr></tbody></table>

Examples

```
UXVpcyBjb21tb2RvIGV4ZXJjaXRhd
```

* * *

### `WORKFLOW_TEMPORAL_STICKY_CACHE_SIZE`

The size of the [Temporal sticky queue cache](https://typescript.temporal.io/api/interfaces/worker.WorkerOptions#maxcachedworkflows).

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M200,20H56A20,20,0,0,0,36,40V216a20,20,0,0,0,20,20H200a20,20,0,0,0,20-20V40A20,20,0,0,0,200,20Zm-4,192H60V44H196ZM80,76A12,12,0,0,1,92,64h72a12,12,0,0,1,0,24H92A12,12,0,0,1,80,76Zm40,52a16,16,0,1,1-16-16A16,16,0,0,1,120,128Zm48,0a16,16,0,1,1-16-16A16,16,0,0,1,168,128Zm-48,48a16,16,0,1,1-16-16A16,16,0,0,1,120,176Zm48,0a16,16,0,1,1-16-16A16,16,0,0,1,168,176Z"></path></svg></span>number</td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">200</code></td></tr></tbody></table>

Examples

```
100
```

* * *

### `WORKFLOW_TEMPORAL_TLS_CRT`

Base64 encoded certificate for TLS client certification pair. See [Temporal documentation](https://typescript.temporal.io/api/interfaces/client.TLSConfig#clientcertpair) for more details. This does not need to be set if using [Retool-managed Temporal cluster](/self-hosted/concepts/temporal.mdx#compare-options).

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M90.86,50.89a12,12,0,0,0-21.72,0l-64,136a12,12,0,0,0,21.71,10.22L42.44,164h75.12l15.58,33.11a12,12,0,0,0,21.72-10.22ZM53.74,140,80,84.18,106.27,140ZM200,84c-13.85,0-24.77,3.86-32.45,11.48a12,12,0,1,0,16.9,17c3-3,8.26-4.52,15.55-4.52,11,0,20,7.18,20,16v4.39A47.28,47.28,0,0,0,200,124c-24.26,0-44,17.94-44,40s19.74,40,44,40a47.18,47.18,0,0,0,22-5.38A12,12,0,0,0,244,192V124C244,101.94,224.26,84,200,84Zm0,96c-11,0-20-7.18-20-16s9-16,20-16,20,7.18,20,16S211,180,200,180Z"></path></svg></span>string</td></tr><tr><td><a class="glossary glossary-format"><span class="key">Format</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M208,56V88a8,8,0,0,1-16,0V64H136V192h24a8,8,0,0,1,0,16H96a8,8,0,0,1,0-16h24V64H64V88a8,8,0,0,1-16,0V56a8,8,0,0,1,8-8H200A8,8,0,0,1,208,56Z"></path></svg></span><a class="glossary glossary-format-WORKFLOW_TEMPORAL_TLS_CRT">Plain Text</a></td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">null</code></td></tr></tbody></table>

Examples

```
UXVpcyBjb21tb2RvIGV4ZXJjaXRhd
```

* * *

### `WORKFLOW_TEMPORAL_TLS_ENABLED`

Whether to enable TLS for the Temporal cluster. You can set this to `true` if you use your own [Temporal Cloud](https://temporal.io/cloud/). This does not need to be set if using [Retool-managed Temporal cluster](/self-hosted/concepts/temporal.mdx#compare-options).

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M176,52H80a76,76,0,0,0,0,152h96a76,76,0,0,0,0-152Zm0,128H80A52,52,0,0,1,80,76h96a52,52,0,0,1,0,104Zm0-92a40,40,0,1,0,40,40A40,40,0,0,0,176,88Zm0,56a16,16,0,1,1,16-16A16,16,0,0,1,176,144Z"></path></svg></span>boolean</td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">false</code></td></tr></tbody></table>

Examples

```
true
```

* * *

### `WORKFLOW_TEMPORAL_TLS_KEY`

Base64 encoded private key for [TLS client certification pair](https://typescript.temporal.io/api/interfaces/client.TLSConfig#clientcertpair). This does not need to be set if using [Retool-managed Temporal cluster](/self-hosted/concepts/temporal.mdx#compare-options).

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M90.86,50.89a12,12,0,0,0-21.72,0l-64,136a12,12,0,0,0,21.71,10.22L42.44,164h75.12l15.58,33.11a12,12,0,0,0,21.72-10.22ZM53.74,140,80,84.18,106.27,140ZM200,84c-13.85,0-24.77,3.86-32.45,11.48a12,12,0,1,0,16.9,17c3-3,8.26-4.52,15.55-4.52,11,0,20,7.18,20,16v4.39A47.28,47.28,0,0,0,200,124c-24.26,0-44,17.94-44,40s19.74,40,44,40a47.18,47.18,0,0,0,22-5.38A12,12,0,0,0,244,192V124C244,101.94,224.26,84,200,84Zm0,96c-11,0-20-7.18-20-16s9-16,20-16,20,7.18,20,16S211,180,200,180Z"></path></svg></span>string</td></tr><tr><td><a class="glossary glossary-format"><span class="key">Format</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M208,56V88a8,8,0,0,1-16,0V64H136V192h24a8,8,0,0,1,0,16H96a8,8,0,0,1,0-16h24V64H64V88a8,8,0,0,1-16,0V56a8,8,0,0,1,8-8H200A8,8,0,0,1,208,56Z"></path></svg></span><a class="glossary glossary-format-WORKFLOW_TEMPORAL_TLS_KEY">Plain Text</a></td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">null</code></td></tr></tbody></table>

Examples

```
c2VjcmV0X2tleQ==
```

* * *

### `WORKFLOW_TEMPORAL_WORKER_SHUTDOWN_GRACE_TIME`

The timeout, in minutes, to wait for pending workflows to complete before the Temporal worker gracefully shuts down. If the worker does not shut down within this time, it is forcefully terminated.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M200,20H56A20,20,0,0,0,36,40V216a20,20,0,0,0,20,20H200a20,20,0,0,0,20-20V40A20,20,0,0,0,200,20Zm-4,192H60V44H196ZM80,76A12,12,0,0,1,92,64h72a12,12,0,0,1,0,24H92A12,12,0,0,1,80,76Zm40,52a16,16,0,1,1-16-16A16,16,0,0,1,120,128Zm48,0a16,16,0,1,1-16-16A16,16,0,0,1,168,128Zm-48,48a16,16,0,1,1-16-16A16,16,0,0,1,120,176Zm48,0a16,16,0,1,1-16-16A16,16,0,0,1,168,176Z"></path></svg></span>number</td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">15</code></td></tr></tbody></table>

Examples

```
15
```

* * *

### `WORKFLOW_TEMPORAL_WORKFLOW_TASK_POLLERS`

The number of [Temporal workflow task pollers](https://typescript.temporal.io/api/interfaces/worker.WorkerOptions#maxconcurrentworkflowtaskpolls) that concurrently run.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M200,20H56A20,20,0,0,0,36,40V216a20,20,0,0,0,20,20H200a20,20,0,0,0,20-20V40A20,20,0,0,0,200,20Zm-4,192H60V44H196ZM80,76A12,12,0,0,1,92,64h72a12,12,0,0,1,0,24H92A12,12,0,0,1,80,76Zm40,52a16,16,0,1,1-16-16A16,16,0,0,1,120,128Zm48,0a16,16,0,1,1-16-16A16,16,0,0,1,168,128Zm-48,48a16,16,0,1,1-16-16A16,16,0,0,1,120,176Zm48,0a16,16,0,1,1-16-16A16,16,0,0,1,168,176Z"></path></svg></span>number</td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">10</code></td></tr></tbody></table>

Examples

```
10
```

* * *

### `WORKFLOW_WORKER_HEALTHCHECK_PORT`

The port for the `/api/checkHealth` health check endpoint for the Temporal worker.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M200,20H56A20,20,0,0,0,36,40V216a20,20,0,0,0,20,20H200a20,20,0,0,0,20-20V40A20,20,0,0,0,200,20Zm-4,192H60V44H196ZM80,76A12,12,0,0,1,92,64h72a12,12,0,0,1,0,24H92A12,12,0,0,1,80,76Zm40,52a16,16,0,1,1-16-16A16,16,0,0,1,120,128Zm48,0a16,16,0,1,1-16-16A16,16,0,0,1,168,128Zm-48,48a16,16,0,1,1-16-16A16,16,0,0,1,120,176Zm48,0a16,16,0,1,1-16-16A16,16,0,0,1,168,176Z"></path></svg></span>number</td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">3005</code></td></tr></tbody></table>

Examples

```
3005
```

* * *