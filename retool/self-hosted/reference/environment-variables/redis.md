# Redis environment variables

Reference documentation for Redis-related environment variables.

Redis environment variables available for use with [Self-hosted Retool](/self-hosted/) deployments.

Only configure environment variables when needed. You can configure many environment variables from your organization's **Settings** rather than directly editing your deployment's configuration file.

You must restart your instance after setting any variables for them to take effect.

### `REDIS_DB`

The database number for read and write operations, between `0` and `15`.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M200,20H56A20,20,0,0,0,36,40V216a20,20,0,0,0,20,20H200a20,20,0,0,0,20-20V40A20,20,0,0,0,200,20Zm-4,192H60V44H196ZM80,76A12,12,0,0,1,92,64h72a12,12,0,0,1,0,24H92A12,12,0,0,1,80,76Zm40,52a16,16,0,1,1-16-16A16,16,0,0,1,120,128Zm48,0a16,16,0,1,1-16-16A16,16,0,0,1,168,128Zm-48,48a16,16,0,1,1-16-16A16,16,0,0,1,120,176Zm48,0a16,16,0,1,1-16-16A16,16,0,0,1,168,176Z"></path></svg></span>number</td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">0</code></td></tr></tbody></table>

Examples

```
0
```

* * *

### `REDIS_HOST`

The hostname of the Redis reader endpoint that connects the Redis instance as a caching layer.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M90.86,50.89a12,12,0,0,0-21.72,0l-64,136a12,12,0,0,0,21.71,10.22L42.44,164h75.12l15.58,33.11a12,12,0,0,0,21.72-10.22ZM53.74,140,80,84.18,106.27,140ZM200,84c-13.85,0-24.77,3.86-32.45,11.48a12,12,0,1,0,16.9,17c3-3,8.26-4.52,15.55-4.52,11,0,20,7.18,20,16v4.39A47.28,47.28,0,0,0,200,124c-24.26,0-44,17.94-44,40s19.74,40,44,40a47.18,47.18,0,0,0,22-5.38A12,12,0,0,0,244,192V124C244,101.94,224.26,84,200,84Zm0,96c-11,0-20-7.18-20-16s9-16,20-16,20,7.18,20,16S211,180,200,180Z"></path></svg></span>string</td></tr><tr><td><a class="glossary glossary-format"><span class="key">Format</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M128,24h0A104,104,0,1,0,232,128,104.12,104.12,0,0,0,128,24Zm88,104a87.61,87.61,0,0,1-3.33,24H174.16a157.44,157.44,0,0,0,0-48h38.51A87.61,87.61,0,0,1,216,128ZM102,168H154a115.11,115.11,0,0,1-26,45A115.27,115.27,0,0,1,102,168Zm-3.9-16a140.84,140.84,0,0,1,0-48h59.88a140.84,140.84,0,0,1,0,48ZM40,128a87.61,87.61,0,0,1,3.33-24H81.84a157.44,157.44,0,0,0,0,48H43.33A87.61,87.61,0,0,1,40,128ZM154,88H102a115.11,115.11,0,0,1,26-45A115.27,115.27,0,0,1,154,88Zm52.33,0H170.71a135.28,135.28,0,0,0-22.3-45.6A88.29,88.29,0,0,1,206.37,88ZM107.59,42.4A135.28,135.28,0,0,0,85.29,88H49.63A88.29,88.29,0,0,1,107.59,42.4ZM49.63,168H85.29a135.28,135.28,0,0,0,22.3,45.6A88.29,88.29,0,0,1,49.63,168Zm98.78,45.6a135.28,135.28,0,0,0,22.3-45.6h35.66A88.29,88.29,0,0,1,148.41,213.6Z"></path></svg></span><a class="glossary glossary-format-REDIS_HOST">Hostname</a></td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">null</code></td></tr></tbody></table>

Examples

```
redis-retool
```

* * *

### `REDIS_PASSWORD`

The password for the Redis instance.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M90.86,50.89a12,12,0,0,0-21.72,0l-64,136a12,12,0,0,0,21.71,10.22L42.44,164h75.12l15.58,33.11a12,12,0,0,0,21.72-10.22ZM53.74,140,80,84.18,106.27,140ZM200,84c-13.85,0-24.77,3.86-32.45,11.48a12,12,0,1,0,16.9,17c3-3,8.26-4.52,15.55-4.52,11,0,20,7.18,20,16v4.39A47.28,47.28,0,0,0,200,124c-24.26,0-44,17.94-44,40s19.74,40,44,40a47.18,47.18,0,0,0,22-5.38A12,12,0,0,0,244,192V124C244,101.94,224.26,84,200,84Zm0,96c-11,0-20-7.18-20-16s9-16,20-16,20,7.18,20,16S211,180,200,180Z"></path></svg></span>string</td></tr><tr><td><a class="glossary glossary-format"><span class="key">Format</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M48,56V200a8,8,0,0,1-16,0V56a8,8,0,0,1,16,0Zm92,54.5L120,117V96a8,8,0,0,0-16,0v21L84,110.5a8,8,0,0,0-5,15.22l20,6.49-12.34,17a8,8,0,1,0,12.94,9.4l12.34-17,12.34,17a8,8,0,1,0,12.94-9.4l-12.34-17,20-6.49A8,8,0,0,0,140,110.5ZM246,115.64A8,8,0,0,0,236,110.5L216,117V96a8,8,0,0,0-16,0v21l-20-6.49a8,8,0,0,0-4.95,15.22l20,6.49-12.34,17a8,8,0,1,0,12.94,9.4l12.34-17,12.34,17a8,8,0,1,0,12.94-9.4l-12.34-17,20-6.49A8,8,0,0,0,246,115.64Z"></path></svg></span><a class="glossary glossary-format-REDIS_PASSWORD">Password</a></td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">null</code></td></tr></tbody></table>

Examples

```
password
```

* * *

### `REDIS_PORT`

The port number of the Redis reader endpoint that connects the Redis instance as a caching layer.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M200,20H56A20,20,0,0,0,36,40V216a20,20,0,0,0,20,20H200a20,20,0,0,0,20-20V40A20,20,0,0,0,200,20Zm-4,192H60V44H196ZM80,76A12,12,0,0,1,92,64h72a12,12,0,0,1,0,24H92A12,12,0,0,1,80,76Zm40,52a16,16,0,1,1-16-16A16,16,0,0,1,120,128Zm48,0a16,16,0,1,1-16-16A16,16,0,0,1,168,128Zm-48,48a16,16,0,1,1-16-16A16,16,0,0,1,120,176Zm48,0a16,16,0,1,1-16-16A16,16,0,0,1,168,176Z"></path></svg></span>number</td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">6379</code></td></tr></tbody></table>

Examples

```
6379
```

* * *

### `REDIS_TLS`

Whether to use TLS for the Redis connection.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M176,52H80a76,76,0,0,0,0,152h96a76,76,0,0,0,0-152Zm0,128H80A52,52,0,0,1,80,76h96a52,52,0,0,1,0,104Zm0-92a40,40,0,1,0,40,40A40,40,0,0,0,176,88Zm0,56a16,16,0,1,1,16-16A16,16,0,0,1,176,144Z"></path></svg></span>boolean</td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">false</code></td></tr></tbody></table>

Examples

```
true
```

* * *