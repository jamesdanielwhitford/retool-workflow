# Authentication environment variables

Reference documentation for authentication-related environment variables.

Authentication environment variables available for use with [Self-hosted Retool](/self-hosted/) deployments.

Only configure environment variables when needed. You can configure many environment variables from your organization's **Settings** rather than directly editing your deployment's configuration file.

You must restart your instance after setting any variables for them to take effect.

### `CLIENT_ID`

A Google OAuth client app ID for OAuth-based authentication with Google (e.g., [Google SSO with OIDC](/sso/tutorials/google/oidc) or using a Google Sheets resource).

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M90.86,50.89a12,12,0,0,0-21.72,0l-64,136a12,12,0,0,0,21.71,10.22L42.44,164h75.12l15.58,33.11a12,12,0,0,0,21.72-10.22ZM53.74,140,80,84.18,106.27,140ZM200,84c-13.85,0-24.77,3.86-32.45,11.48a12,12,0,1,0,16.9,17c3-3,8.26-4.52,15.55-4.52,11,0,20,7.18,20,16v4.39A47.28,47.28,0,0,0,200,124c-24.26,0-44,17.94-44,40s19.74,40,44,40a47.18,47.18,0,0,0,22-5.38A12,12,0,0,0,244,192V124C244,101.94,224.26,84,200,84Zm0,96c-11,0-20-7.18-20-16s9-16,20-16,20,7.18,20,16S211,180,200,180Z"></path></svg></span>string</td></tr><tr><td><a class="glossary glossary-format"><span class="key">Format</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M208,56V88a8,8,0,0,1-16,0V64H136V192h24a8,8,0,0,1,0,16H96a8,8,0,0,1,0-16h24V64H64V88a8,8,0,0,1-16,0V56a8,8,0,0,1,8-8H200A8,8,0,0,1,208,56Z"></path></svg></span><a class="glossary glossary-format-CLIENT_ID">Plain Text</a></td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M71.68,97.22,34.74,128l36.94,30.78a12,12,0,1,1-15.36,18.44l-48-40a12,12,0,0,1,0-18.44l48-40A12,12,0,0,1,71.68,97.22Zm176,21.56-48-40a12,12,0,1,0-15.36,18.44L221.26,128l-36.94,30.78a12,12,0,1,0,15.36,18.44l48-40a12,12,0,0,0,0-18.44ZM164.1,28.72a12,12,0,0,0-15.38,7.18l-64,176a12,12,0,0,0,7.18,15.37A11.79,11.79,0,0,0,96,228a12,12,0,0,0,11.28-7.9l64-176A12,12,0,0,0,164.1,28.72Z"></path></svg></span>Settings &gt; SSO &gt; Client ID &gt; Client IDUpdate the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">null</code></td></tr></tbody></table>

Examples

```
123456789012-abcdefghijklmnopqrstuvwxyz.apps.googleusercontent.com
```

* * *

### `CLIENT_SECRET`

A Google OAuth client app secret for OAuth-based authentication with Google (e.g., [Google SSO with OIDC](/sso/tutorials/google/oidc) or using a Google Sheets resource).

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M90.86,50.89a12,12,0,0,0-21.72,0l-64,136a12,12,0,0,0,21.71,10.22L42.44,164h75.12l15.58,33.11a12,12,0,0,0,21.72-10.22ZM53.74,140,80,84.18,106.27,140ZM200,84c-13.85,0-24.77,3.86-32.45,11.48a12,12,0,1,0,16.9,17c3-3,8.26-4.52,15.55-4.52,11,0,20,7.18,20,16v4.39A47.28,47.28,0,0,0,200,124c-24.26,0-44,17.94-44,40s19.74,40,44,40a47.18,47.18,0,0,0,22-5.38A12,12,0,0,0,244,192V124C244,101.94,224.26,84,200,84Zm0,96c-11,0-20-7.18-20-16s9-16,20-16,20,7.18,20,16S211,180,200,180Z"></path></svg></span>string</td></tr><tr><td><a class="glossary glossary-format"><span class="key">Format</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M208,56V88a8,8,0,0,1-16,0V64H136V192h24a8,8,0,0,1,0,16H96a8,8,0,0,1,0-16h24V64H64V88a8,8,0,0,1-16,0V56a8,8,0,0,1,8-8H200A8,8,0,0,1,208,56Z"></path></svg></span><a class="glossary glossary-format-CLIENT_SECRET">Plain Text</a></td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">null</code></td></tr></tbody></table>

Examples

```
abcdefghijklmnopqrstuvwxyz
```

* * *

### `CUSTOM_LOGOUT_REDIRECT`

A URL that users are redirected to after logging out of Retool.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M90.86,50.89a12,12,0,0,0-21.72,0l-64,136a12,12,0,0,0,21.71,10.22L42.44,164h75.12l15.58,33.11a12,12,0,0,0,21.72-10.22ZM53.74,140,80,84.18,106.27,140ZM200,84c-13.85,0-24.77,3.86-32.45,11.48a12,12,0,1,0,16.9,17c3-3,8.26-4.52,15.55-4.52,11,0,20,7.18,20,16v4.39A47.28,47.28,0,0,0,200,124c-24.26,0-44,17.94-44,40s19.74,40,44,40a47.18,47.18,0,0,0,22-5.38A12,12,0,0,0,244,192V124C244,101.94,224.26,84,200,84Zm0,96c-11,0-20-7.18-20-16s9-16,20-16,20,7.18,20,16S211,180,200,180Z"></path></svg></span>string</td></tr><tr><td><a class="glossary glossary-format"><span class="key">Format</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M240,88.23a54.43,54.43,0,0,1-16,37L189.25,160a54.27,54.27,0,0,1-38.63,16h-.05A54.63,54.63,0,0,1,96,119.84a8,8,0,0,1,16,.45A38.62,38.62,0,0,0,150.58,160h0a38.39,38.39,0,0,0,27.31-11.31l34.75-34.75a38.63,38.63,0,0,0-54.63-54.63l-11,11A8,8,0,0,1,135.7,59l11-11A54.65,54.65,0,0,1,224,48,54.86,54.86,0,0,1,240,88.23ZM109,185.66l-11,11A38.41,38.41,0,0,1,70.6,208h0a38.63,38.63,0,0,1-27.29-65.94L78,107.31A38.63,38.63,0,0,1,144,135.71a8,8,0,0,0,16,.45A54.86,54.86,0,0,0,144,96a54.65,54.65,0,0,0-77.27,0L32,130.75A54.62,54.62,0,0,0,70.56,224h0a54.28,54.28,0,0,0,38.64-16l11-11A8,8,0,0,0,109,185.66Z"></path></svg></span><a class="glossary glossary-format-CUSTOM_LOGOUT_REDIRECT">URL</a></td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">null</code></td></tr></tbody></table>

Examples

```
https://example.com/logout/success
```

* * *

### `CUSTOM_OAUTH2_SSO_ACCESS_TOKEN_LIFESPAN_MINUTES`

The lifespan, in minutes, of custom OpenID provider tokens.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M200,20H56A20,20,0,0,0,36,40V216a20,20,0,0,0,20,20H200a20,20,0,0,0,20-20V40A20,20,0,0,0,200,20Zm-4,192H60V44H196ZM80,76A12,12,0,0,1,92,64h72a12,12,0,0,1,0,24H92A12,12,0,0,1,80,76Zm40,52a16,16,0,1,1-16-16A16,16,0,0,1,120,128Zm48,0a16,16,0,1,1-16-16A16,16,0,0,1,168,128Zm-48,48a16,16,0,1,1-16-16A16,16,0,0,1,120,176Zm48,0a16,16,0,1,1-16-16A16,16,0,0,1,168,176Z"></path></svg></span>number</td></tr><tr><td><a class="glossary glossary-format"><span class="key">Format</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M224,88H175.4l8.47-46.57a8,8,0,0,0-15.74-2.86l-9,49.43H111.4l8.47-46.57a8,8,0,0,0-15.74-2.86L95.14,88H48a8,8,0,0,0,0,16H92.23L83.5,152H32a8,8,0,0,0,0,16H80.6l-8.47,46.57a8,8,0,0,0,6.44,9.3A7.79,7.79,0,0,0,80,224a8,8,0,0,0,7.86-6.57l9-49.43H144.6l-8.47,46.57a8,8,0,0,0,6.44,9.3A7.79,7.79,0,0,0,144,224a8,8,0,0,0,7.86-6.57l9-49.43H208a8,8,0,0,0,0-16H163.77l8.73-48H224a8,8,0,0,0,0-16Zm-76.5,64H99.77l8.73-48h47.73Z"></path></svg></span><a class="glossary glossary-format-CUSTOM_OAUTH2_SSO_ACCESS_TOKEN_LIFESPAN_MINUTES">Integer</a></td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">120</code></td></tr></tbody></table>

Examples

```
60
```

* * *

### `CUSTOM_OAUTH2_SSO_AUDIENCE`

An identifier for a resource to which users should have access upon completion of an OpenID authorization process.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M90.86,50.89a12,12,0,0,0-21.72,0l-64,136a12,12,0,0,0,21.71,10.22L42.44,164h75.12l15.58,33.11a12,12,0,0,0,21.72-10.22ZM53.74,140,80,84.18,106.27,140ZM200,84c-13.85,0-24.77,3.86-32.45,11.48a12,12,0,1,0,16.9,17c3-3,8.26-4.52,15.55-4.52,11,0,20,7.18,20,16v4.39A47.28,47.28,0,0,0,200,124c-24.26,0-44,17.94-44,40s19.74,40,44,40a47.18,47.18,0,0,0,22-5.38A12,12,0,0,0,244,192V124C244,101.94,224.26,84,200,84Zm0,96c-11,0-20-7.18-20-16s9-16,20-16,20,7.18,20,16S211,180,200,180Z"></path></svg></span>string</td></tr><tr><td><a class="glossary glossary-format"><span class="key">Format</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M208,56V88a8,8,0,0,1-16,0V64H136V192h24a8,8,0,0,1,0,16H96a8,8,0,0,1,0-16h24V64H64V88a8,8,0,0,1-16,0V56a8,8,0,0,1,8-8H200A8,8,0,0,1,208,56Z"></path></svg></span><a class="glossary glossary-format-CUSTOM_OAUTH2_SSO_AUDIENCE">Plain Text</a></td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">null</code></td></tr></tbody></table>

Examples

```
https://retool.auth0.com/api/v2
```

* * *

### `CUSTOM_OAUTH2_SSO_JWT_ROLES_KEY`

Returns an array of strings where each string represents an OpenID group name. This setting is used with CUSTOM\_OAUTH2\_SSO\_ROLE\_MAPPING to map groups to Retool permission groups.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M90.86,50.89a12,12,0,0,0-21.72,0l-64,136a12,12,0,0,0,21.71,10.22L42.44,164h75.12l15.58,33.11a12,12,0,0,0,21.72-10.22ZM53.74,140,80,84.18,106.27,140ZM200,84c-13.85,0-24.77,3.86-32.45,11.48a12,12,0,1,0,16.9,17c3-3,8.26-4.52,15.55-4.52,11,0,20,7.18,20,16v4.39A47.28,47.28,0,0,0,200,124c-24.26,0-44,17.94-44,40s19.74,40,44,40a47.18,47.18,0,0,0,22-5.38A12,12,0,0,0,244,192V124C244,101.94,224.26,84,200,84Zm0,96c-11,0-20-7.18-20-16s9-16,20-16,20,7.18,20,16S211,180,200,180Z"></path></svg></span>string</td></tr><tr><td><a class="glossary glossary-format"><span class="key">Format</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M208,56V88a8,8,0,0,1-16,0V64H136V192h24a8,8,0,0,1,0,16H96a8,8,0,0,1,0-16h24V64H64V88a8,8,0,0,1-16,0V56a8,8,0,0,1,8-8H200A8,8,0,0,1,208,56Z"></path></svg></span><a class="glossary glossary-format-CUSTOM_OAUTH2_SSO_JWT_ROLES_KEY">Plain Text</a></td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">null</code></td></tr></tbody></table>

Examples

```
idToken.groups
```

* * *

### `CUSTOM_OAUTH2_SSO_ROLE_MAPPING`

The mapping of roles from your OpenID provider to Retool permission groups.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M90.86,50.89a12,12,0,0,0-21.72,0l-64,136a12,12,0,0,0,21.71,10.22L42.44,164h75.12l15.58,33.11a12,12,0,0,0,21.72-10.22ZM53.74,140,80,84.18,106.27,140ZM200,84c-13.85,0-24.77,3.86-32.45,11.48a12,12,0,1,0,16.9,17c3-3,8.26-4.52,15.55-4.52,11,0,20,7.18,20,16v4.39A47.28,47.28,0,0,0,200,124c-24.26,0-44,17.94-44,40s19.74,40,44,40a47.18,47.18,0,0,0,22-5.38A12,12,0,0,0,244,192V124C244,101.94,224.26,84,200,84Zm0,96c-11,0-20-7.18-20-16s9-16,20-16,20,7.18,20,16S211,180,200,180Z"></path></svg></span>string</td></tr><tr><td><a class="glossary glossary-format"><span class="key">Format</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M208,56V88a8,8,0,0,1-16,0V64H136V192h24a8,8,0,0,1,0,16H96a8,8,0,0,1,0-16h24V64H64V88a8,8,0,0,1-16,0V56a8,8,0,0,1,8-8H200A8,8,0,0,1,208,56Z"></path></svg></span><a class="glossary glossary-format-CUSTOM_OAUTH2_SSO_ROLE_MAPPING">Plain Text</a></td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">null</code></td></tr></tbody></table>

Examples

```
devops -> admin, support -> viewer
```

* * *

### `CUSTOM_OAUTH2_SSO_ROLE_MAPPING_DISABLED`

Disables the mapping of roles from your OpenID provider to Retool permission groups. Set this variable to true to disable passing roles from JWTs.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M176,52H80a76,76,0,0,0,0,152h96a76,76,0,0,0,0-152Zm0,128H80A52,52,0,0,1,80,76h96a52,52,0,0,1,0,104Zm0-92a40,40,0,1,0,40,40A40,40,0,0,0,176,88Zm0,56a16,16,0,1,1,16-16A16,16,0,0,1,176,144Z"></path></svg></span>boolean</td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">null</code></td></tr></tbody></table>

Examples

```
true
```

* * *

### `CUSTOM_OAUTH2_SSO_USERINFO_URL`

The endpoint for Retool to make an additional request for a [fat token](/sso/tutorials/custom/oidc#thin-tokens-and-fat-tokens) containing all available claims from your OpenID SSO provider.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M90.86,50.89a12,12,0,0,0-21.72,0l-64,136a12,12,0,0,0,21.71,10.22L42.44,164h75.12l15.58,33.11a12,12,0,0,0,21.72-10.22ZM53.74,140,80,84.18,106.27,140ZM200,84c-13.85,0-24.77,3.86-32.45,11.48a12,12,0,1,0,16.9,17c3-3,8.26-4.52,15.55-4.52,11,0,20,7.18,20,16v4.39A47.28,47.28,0,0,0,200,124c-24.26,0-44,17.94-44,40s19.74,40,44,40a47.18,47.18,0,0,0,22-5.38A12,12,0,0,0,244,192V124C244,101.94,224.26,84,200,84Zm0,96c-11,0-20-7.18-20-16s9-16,20-16,20,7.18,20,16S211,180,200,180Z"></path></svg></span>string</td></tr><tr><td><a class="glossary glossary-format"><span class="key">Format</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M208,56V88a8,8,0,0,1-16,0V64H136V192h24a8,8,0,0,1,0,16H96a8,8,0,0,1,0-16h24V64H64V88a8,8,0,0,1-16,0V56a8,8,0,0,1,8-8H200A8,8,0,0,1,208,56Z"></path></svg></span><a class="glossary glossary-format-CUSTOM_OAUTH2_SSO_USERINFO_URL">Plain Text</a></td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">null</code></td></tr></tbody></table>

Examples

```
https://yourcompany.okta.com/oauth2/v1/userinfo
```

* * *

### `DEFAULT_GROUP_FOR_DOMAINS`

The default Retool user group for a Google SSO domain. Default groups only apply to new users who sign up using SSO, not existing users signing in.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M90.86,50.89a12,12,0,0,0-21.72,0l-64,136a12,12,0,0,0,21.71,10.22L42.44,164h75.12l15.58,33.11a12,12,0,0,0,21.72-10.22ZM53.74,140,80,84.18,106.27,140ZM200,84c-13.85,0-24.77,3.86-32.45,11.48a12,12,0,1,0,16.9,17c3-3,8.26-4.52,15.55-4.52,11,0,20,7.18,20,16v4.39A47.28,47.28,0,0,0,200,124c-24.26,0-44,17.94-44,40s19.74,40,44,40a47.18,47.18,0,0,0,22-5.38A12,12,0,0,0,244,192V124C244,101.94,224.26,84,200,84Zm0,96c-11,0-20-7.18-20-16s9-16,20-16,20,7.18,20,16S211,180,200,180Z"></path></svg></span>string</td></tr><tr><td><a class="glossary glossary-format"><span class="key">Format</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M208,56V88a8,8,0,0,1-16,0V64H136V192h24a8,8,0,0,1,0,16H96a8,8,0,0,1,0-16h24V64H64V88a8,8,0,0,1-16,0V56a8,8,0,0,1,8-8H200A8,8,0,0,1,208,56Z"></path></svg></span><a class="glossary glossary-format-DEFAULT_GROUP_FOR_DOMAINS">Plain Text</a></td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M71.68,97.22,34.74,128l36.94,30.78a12,12,0,1,1-15.36,18.44l-48-40a12,12,0,0,1,0-18.44l48-40A12,12,0,0,1,71.68,97.22Zm176,21.56-48-40a12,12,0,1,0-15.36,18.44L221.26,128l-36.94,30.78a12,12,0,1,0,15.36,18.44l48-40a12,12,0,0,0,0-18.44ZM164.1,28.72a12,12,0,0,0-15.38,7.18l-64,176a12,12,0,0,0,7.18,15.37A11.79,11.79,0,0,0,96,228a12,12,0,0,0,11.28-7.9l64-176A12,12,0,0,0,164.1,28.72Z"></path></svg></span>Settings &gt; SSO &gt; Google SSO &gt; Default Group for DomainsUpdate the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">null</code></td></tr></tbody></table>

Examples

```
example1.org -> admin, example2.com -> viewer
```

* * *

### `DISABLE_USER_PASS_LOGIN`

Disable username and password authentication. If `true`, users can only log in using SSO.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M176,52H80a76,76,0,0,0,0,152h96a76,76,0,0,0,0-152Zm0,128H80A52,52,0,0,1,80,76h96a52,52,0,0,1,0,104Zm0-92a40,40,0,1,0,40,40A40,40,0,0,0,176,88Zm0,56a16,16,0,1,1,16-16A16,16,0,0,1,176,144Z"></path></svg></span>boolean</td></tr><tr><td><a class="glossary glossary-format"><span class="key">Format</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M229.66,77.66l-128,128a8,8,0,0,1-11.32,0l-56-56a8,8,0,0,1,11.32-11.32L96,188.69,218.34,66.34a8,8,0,0,1,11.32,11.32Z"></path></svg></span><a class="glossary glossary-format-DISABLE_USER_PASS_LOGIN">True/False</a></td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M71.68,97.22,34.74,128l36.94,30.78a12,12,0,1,1-15.36,18.44l-48-40a12,12,0,0,1,0-18.44l48-40A12,12,0,0,1,71.68,97.22Zm176,21.56-48-40a12,12,0,1,0-15.36,18.44L221.26,128l-36.94,30.78a12,12,0,1,0,15.36,18.44l48-40a12,12,0,0,0,0-18.44ZM164.1,28.72a12,12,0,0,0-15.38,7.18l-64,176a12,12,0,0,0,7.18,15.37A11.79,11.79,0,0,0,96,228a12,12,0,0,0,11.28-7.9l64-176A12,12,0,0,0,164.1,28.72Z"></path></svg></span>Settings &gt; SSO &gt; Disable Login with Email and PasswordUpdate the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">false</code></td></tr></tbody></table>

Examples

```
true
```

* * *

### `INVITES_PER_DAY`

The number of invites that can be sent to users.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M200,20H56A20,20,0,0,0,36,40V216a20,20,0,0,0,20,20H200a20,20,0,0,0,20-20V40A20,20,0,0,0,200,20Zm-4,192H60V44H196ZM80,76A12,12,0,0,1,92,64h72a12,12,0,0,1,0,24H92A12,12,0,0,1,80,76Zm40,52a16,16,0,1,1-16-16A16,16,0,0,1,120,128Zm48,0a16,16,0,1,1-16-16A16,16,0,0,1,168,128Zm-48,48a16,16,0,1,1-16-16A16,16,0,0,1,120,176Zm48,0a16,16,0,1,1-16-16A16,16,0,0,1,168,176Z"></path></svg></span>number</td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">50</code></td></tr></tbody></table>

Examples

```
100
```

* * *

### `JIT_ENABLED`

Whether to enable JIT user provisioning.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M176,52H80a76,76,0,0,0,0,152h96a76,76,0,0,0,0-152Zm0,128H80A52,52,0,0,1,80,76h96a52,52,0,0,1,0,104Zm0-92a40,40,0,1,0,40,40A40,40,0,0,0,176,88Zm0,56a16,16,0,1,1,16-16A16,16,0,0,1,176,144Z"></path></svg></span>boolean</td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">false</code></td></tr></tbody></table>

Examples

```
true
```

* * *

### `JWT_SECRET`

The JWT secret token to sign requests for authentication with Retool's backend API server. If changed, all active user login sessions are invalidated.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M90.86,50.89a12,12,0,0,0-21.72,0l-64,136a12,12,0,0,0,21.71,10.22L42.44,164h75.12l15.58,33.11a12,12,0,0,0,21.72-10.22ZM53.74,140,80,84.18,106.27,140ZM200,84c-13.85,0-24.77,3.86-32.45,11.48a12,12,0,1,0,16.9,17c3-3,8.26-4.52,15.55-4.52,11,0,20,7.18,20,16v4.39A47.28,47.28,0,0,0,200,124c-24.26,0-44,17.94-44,40s19.74,40,44,40a47.18,47.18,0,0,0,22-5.38A12,12,0,0,0,244,192V124C244,101.94,224.26,84,200,84Zm0,96c-11,0-20-7.18-20-16s9-16,20-16,20,7.18,20,16S211,180,200,180Z"></path></svg></span>string</td></tr><tr><td><a class="glossary glossary-format"><span class="key">Format</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M208,56V88a8,8,0,0,1-16,0V64H136V192h24a8,8,0,0,1,0,16H96a8,8,0,0,1,0-16h24V64H64V88a8,8,0,0,1-16,0V56a8,8,0,0,1,8-8H200A8,8,0,0,1,208,56Z"></path></svg></span><a class="glossary glossary-format-JWT_SECRET">Plain Text</a></td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">null</code></td></tr></tbody></table>

Examples

```
676765765327645bvbfgbsfhfbgr
```

* * *

### `LDAP_BASE_DOMAIN_COMPONENTS`

The organization's email domain in DC syntax when syncing [Google Groups to Retool](/sso/guides/group-sync/google-groups).

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M90.86,50.89a12,12,0,0,0-21.72,0l-64,136a12,12,0,0,0,21.71,10.22L42.44,164h75.12l15.58,33.11a12,12,0,0,0,21.72-10.22ZM53.74,140,80,84.18,106.27,140ZM200,84c-13.85,0-24.77,3.86-32.45,11.48a12,12,0,1,0,16.9,17c3-3,8.26-4.52,15.55-4.52,11,0,20,7.18,20,16v4.39A47.28,47.28,0,0,0,200,124c-24.26,0-44,17.94-44,40s19.74,40,44,40a47.18,47.18,0,0,0,22-5.38A12,12,0,0,0,244,192V124C244,101.94,224.26,84,200,84Zm0,96c-11,0-20-7.18-20-16s9-16,20-16,20,7.18,20,16S211,180,200,180Z"></path></svg></span>string</td></tr><tr><td><a class="glossary glossary-format"><span class="key">Format</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M208,56V88a8,8,0,0,1-16,0V64H136V192h24a8,8,0,0,1,0,16H96a8,8,0,0,1,0-16h24V64H64V88a8,8,0,0,1-16,0V56a8,8,0,0,1,8-8H200A8,8,0,0,1,208,56Z"></path></svg></span><a class="glossary glossary-format-LDAP_BASE_DOMAIN_COMPONENTS">Plain Text</a></td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">null</code></td></tr></tbody></table>

Examples

```
dc=example,dc=com
```

* * *

### `LDAP_ROLE_MAPPING`

The mapping of Google LDAP Groups or SAML groups to Retool permission groups used for [Google Group syncing](/sso/guides/group-sync/google-groups) and [SAML role mapping](/sso/guides/group-sync/saml-group-sync#3-role-mapping).

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M90.86,50.89a12,12,0,0,0-21.72,0l-64,136a12,12,0,0,0,21.71,10.22L42.44,164h75.12l15.58,33.11a12,12,0,0,0,21.72-10.22ZM53.74,140,80,84.18,106.27,140ZM200,84c-13.85,0-24.77,3.86-32.45,11.48a12,12,0,1,0,16.9,17c3-3,8.26-4.52,15.55-4.52,11,0,20,7.18,20,16v4.39A47.28,47.28,0,0,0,200,124c-24.26,0-44,17.94-44,40s19.74,40,44,40a47.18,47.18,0,0,0,22-5.38A12,12,0,0,0,244,192V124C244,101.94,224.26,84,200,84Zm0,96c-11,0-20-7.18-20-16s9-16,20-16,20,7.18,20,16S211,180,200,180Z"></path></svg></span>string</td></tr><tr><td><a class="glossary glossary-format"><span class="key">Format</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M208,56V88a8,8,0,0,1-16,0V64H136V192h24a8,8,0,0,1,0,16H96a8,8,0,0,1,0-16h24V64H64V88a8,8,0,0,1-16,0V56a8,8,0,0,1,8-8H200A8,8,0,0,1,208,56Z"></path></svg></span><a class="glossary glossary-format-LDAP_ROLE_MAPPING">Plain Text</a></td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">null</code></td></tr></tbody></table>

Examples

```
retool-admins -> admin, support -> Support
```

* * *

### `LDAP_ROLE_MAPPING_DISABLED`

Disable syncing SAML groups or [Google Groups to Retool](/sso/guides/group-sync/google-groups) permission groups. When LDAP\_ROLE\_MAPPING is set and LDAP\_ROLE\_MAPPING\_DISABLED is true, Retool logs the groups that would have synced to Retool when a user logs in.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M90.86,50.89a12,12,0,0,0-21.72,0l-64,136a12,12,0,0,0,21.71,10.22L42.44,164h75.12l15.58,33.11a12,12,0,0,0,21.72-10.22ZM53.74,140,80,84.18,106.27,140ZM200,84c-13.85,0-24.77,3.86-32.45,11.48a12,12,0,1,0,16.9,17c3-3,8.26-4.52,15.55-4.52,11,0,20,7.18,20,16v4.39A47.28,47.28,0,0,0,200,124c-24.26,0-44,17.94-44,40s19.74,40,44,40a47.18,47.18,0,0,0,22-5.38A12,12,0,0,0,244,192V124C244,101.94,224.26,84,200,84Zm0,96c-11,0-20-7.18-20-16s9-16,20-16,20,7.18,20,16S211,180,200,180Z"></path></svg></span>string</td></tr><tr><td><a class="glossary glossary-format"><span class="key">Format</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M208,56V88a8,8,0,0,1-16,0V64H136V192h24a8,8,0,0,1,0,16H96a8,8,0,0,1,0-16h24V64H64V88a8,8,0,0,1-16,0V56a8,8,0,0,1,8-8H200A8,8,0,0,1,208,56Z"></path></svg></span><a class="glossary glossary-format-LDAP_ROLE_MAPPING_DISABLED">Plain Text</a></td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">false</code></td></tr></tbody></table>

Examples

```
true
```

* * *

### `LDAP_SERVER_CERTIFICATE`

The certificate from the downloaded bundle when syncing [Google Groups to Retool](/sso/guides/group-sync/google-groups).

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M90.86,50.89a12,12,0,0,0-21.72,0l-64,136a12,12,0,0,0,21.71,10.22L42.44,164h75.12l15.58,33.11a12,12,0,0,0,21.72-10.22ZM53.74,140,80,84.18,106.27,140ZM200,84c-13.85,0-24.77,3.86-32.45,11.48a12,12,0,1,0,16.9,17c3-3,8.26-4.52,15.55-4.52,11,0,20,7.18,20,16v4.39A47.28,47.28,0,0,0,200,124c-24.26,0-44,17.94-44,40s19.74,40,44,40a47.18,47.18,0,0,0,22-5.38A12,12,0,0,0,244,192V124C244,101.94,224.26,84,200,84Zm0,96c-11,0-20-7.18-20-16s9-16,20-16,20,7.18,20,16S211,180,200,180Z"></path></svg></span>string</td></tr><tr><td><a class="glossary glossary-format"><span class="key">Format</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M208,56V88a8,8,0,0,1-16,0V64H136V192h24a8,8,0,0,1,0,16H96a8,8,0,0,1,0-16h24V64H64V88a8,8,0,0,1-16,0V56a8,8,0,0,1,8-8H200A8,8,0,0,1,208,56Z"></path></svg></span><a class="glossary glossary-format-LDAP_SERVER_CERTIFICATE">Plain Text</a></td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">null</code></td></tr></tbody></table>

Examples

```
filename
```

* * *

### `LDAP_SERVER_KEY`

The private key from the downloaded bundle when syncing [Google Groups to Retool](/sso/guides/group-sync/google-groups).

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M90.86,50.89a12,12,0,0,0-21.72,0l-64,136a12,12,0,0,0,21.71,10.22L42.44,164h75.12l15.58,33.11a12,12,0,0,0,21.72-10.22ZM53.74,140,80,84.18,106.27,140ZM200,84c-13.85,0-24.77,3.86-32.45,11.48a12,12,0,1,0,16.9,17c3-3,8.26-4.52,15.55-4.52,11,0,20,7.18,20,16v4.39A47.28,47.28,0,0,0,200,124c-24.26,0-44,17.94-44,40s19.74,40,44,40a47.18,47.18,0,0,0,22-5.38A12,12,0,0,0,244,192V124C244,101.94,224.26,84,200,84Zm0,96c-11,0-20-7.18-20-16s9-16,20-16,20,7.18,20,16S211,180,200,180Z"></path></svg></span>string</td></tr><tr><td><a class="glossary glossary-format"><span class="key">Format</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M208,56V88a8,8,0,0,1-16,0V64H136V192h24a8,8,0,0,1,0,16H96a8,8,0,0,1,0-16h24V64H64V88a8,8,0,0,1-16,0V56a8,8,0,0,1,8-8H200A8,8,0,0,1,208,56Z"></path></svg></span><a class="glossary glossary-format-LDAP_SERVER_KEY">Plain Text</a></td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">null</code></td></tr></tbody></table>

Examples

```
filename
```

* * *

### `LDAP_SERVER_NAME`

The LDAP server name when syncing [Google Groups to Retool](/sso/guides/group-sync/google-groups).

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M90.86,50.89a12,12,0,0,0-21.72,0l-64,136a12,12,0,0,0,21.71,10.22L42.44,164h75.12l15.58,33.11a12,12,0,0,0,21.72-10.22ZM53.74,140,80,84.18,106.27,140ZM200,84c-13.85,0-24.77,3.86-32.45,11.48a12,12,0,1,0,16.9,17c3-3,8.26-4.52,15.55-4.52,11,0,20,7.18,20,16v4.39A47.28,47.28,0,0,0,200,124c-24.26,0-44,17.94-44,40s19.74,40,44,40a47.18,47.18,0,0,0,22-5.38A12,12,0,0,0,244,192V124C244,101.94,224.26,84,200,84Zm0,96c-11,0-20-7.18-20-16s9-16,20-16,20,7.18,20,16S211,180,200,180Z"></path></svg></span>string</td></tr><tr><td><a class="glossary glossary-format"><span class="key">Format</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M208,56V88a8,8,0,0,1-16,0V64H136V192h24a8,8,0,0,1,0,16H96a8,8,0,0,1,0-16h24V64H64V88a8,8,0,0,1-16,0V56a8,8,0,0,1,8-8H200A8,8,0,0,1,208,56Z"></path></svg></span><a class="glossary glossary-format-LDAP_SERVER_NAME">Plain Text</a></td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">null</code></td></tr></tbody></table>

Examples

```
ldap.google.com
```

* * *

### `LDAP_SERVER_URL`

The LDAP server URL for Google's Secure LDAP Service when syncing [Google Groups to Retool](/sso/guides/group-sync/google-groups).

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M90.86,50.89a12,12,0,0,0-21.72,0l-64,136a12,12,0,0,0,21.71,10.22L42.44,164h75.12l15.58,33.11a12,12,0,0,0,21.72-10.22ZM53.74,140,80,84.18,106.27,140ZM200,84c-13.85,0-24.77,3.86-32.45,11.48a12,12,0,1,0,16.9,17c3-3,8.26-4.52,15.55-4.52,11,0,20,7.18,20,16v4.39A47.28,47.28,0,0,0,200,124c-24.26,0-44,17.94-44,40s19.74,40,44,40a47.18,47.18,0,0,0,22-5.38A12,12,0,0,0,244,192V124C244,101.94,224.26,84,200,84Zm0,96c-11,0-20-7.18-20-16s9-16,20-16,20,7.18,20,16S211,180,200,180Z"></path></svg></span>string</td></tr><tr><td><a class="glossary glossary-format"><span class="key">Format</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M208,56V88a8,8,0,0,1-16,0V64H136V192h24a8,8,0,0,1,0,16H96a8,8,0,0,1,0-16h24V64H64V88a8,8,0,0,1-16,0V56a8,8,0,0,1,8-8H200A8,8,0,0,1,208,56Z"></path></svg></span><a class="glossary glossary-format-LDAP_SERVER_URL">Plain Text</a></td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">null</code></td></tr></tbody></table>

Examples

```
ldaps://ldap.google.com:636
```

* * *

### `LDAP_SYNC_ALL_GROUPS`

Whether to sync all groups regardless of whether they're configured in the LDAP\_ROLE\_MAPPING environment variable. When enabled, new groups are created during SAML sync.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M176,52H80a76,76,0,0,0,0,152h96a76,76,0,0,0,0-152Zm0,128H80A52,52,0,0,1,80,76h96a52,52,0,0,1,0,104Zm0-92a40,40,0,1,0,40,40A40,40,0,0,0,176,88Zm0,56a16,16,0,1,1,16-16A16,16,0,0,1,176,144Z"></path></svg></span>boolean</td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">false</code></td></tr></tbody></table>

Examples

```
true
```

* * *

### `LDAP_SYNC_GROUP_CLAIMS`

Enable syncing [Google Groups to Retool](/sso/guides/group-sync/google-groups).

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M176,52H80a76,76,0,0,0,0,152h96a76,76,0,0,0,0-152Zm0,128H80A52,52,0,0,1,80,76h96a52,52,0,0,1,0,104Zm0-92a40,40,0,1,0,40,40A40,40,0,0,0,176,88Zm0,56a16,16,0,1,1,16-16A16,16,0,0,1,176,144Z"></path></svg></span>boolean</td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">false</code></td></tr></tbody></table>

Examples

```
true
```

* * *

### `PRESERVE_PASSWORDS_FIRST_GOOGLE_LOGIN`

Prevent Retool from resetting your password when logging in with Google for the first time.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M176,52H80a76,76,0,0,0,0,152h96a76,76,0,0,0,0-152Zm0,128H80A52,52,0,0,1,80,76h96a52,52,0,0,1,0,104Zm0-92a40,40,0,1,0,40,40A40,40,0,0,0,176,88Zm0,56a16,16,0,1,1,16-16A16,16,0,0,1,176,144Z"></path></svg></span>boolean</td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">null</code></td></tr></tbody></table>

Examples

```
true
```

* * *

### `RESTRICTED_DOMAIN`

Restrict users from logging in unless they use SSO for the specified domain. Specify comma-separated values for multiple domains.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M90.86,50.89a12,12,0,0,0-21.72,0l-64,136a12,12,0,0,0,21.71,10.22L42.44,164h75.12l15.58,33.11a12,12,0,0,0,21.72-10.22ZM53.74,140,80,84.18,106.27,140ZM200,84c-13.85,0-24.77,3.86-32.45,11.48a12,12,0,1,0,16.9,17c3-3,8.26-4.52,15.55-4.52,11,0,20,7.18,20,16v4.39A47.28,47.28,0,0,0,200,124c-24.26,0-44,17.94-44,40s19.74,40,44,40a47.18,47.18,0,0,0,22-5.38A12,12,0,0,0,244,192V124C244,101.94,224.26,84,200,84Zm0,96c-11,0-20-7.18-20-16s9-16,20-16,20,7.18,20,16S211,180,200,180Z"></path></svg></span>string</td></tr><tr><td><a class="glossary glossary-format"><span class="key">Format</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M208,56V88a8,8,0,0,1-16,0V64H136V192h24a8,8,0,0,1,0,16H96a8,8,0,0,1,0-16h24V64H64V88a8,8,0,0,1-16,0V56a8,8,0,0,1,8-8H200A8,8,0,0,1,208,56Z"></path></svg></span><a class="glossary glossary-format-RESTRICTED_DOMAIN">Plain Text</a></td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">null</code></td></tr></tbody></table>

Examples

```
example.com,example.org
```

* * *

### `SAML_FIRST_NAME_ATTRIBUTE`

The first name attribute in the SAML response.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M90.86,50.89a12,12,0,0,0-21.72,0l-64,136a12,12,0,0,0,21.71,10.22L42.44,164h75.12l15.58,33.11a12,12,0,0,0,21.72-10.22ZM53.74,140,80,84.18,106.27,140ZM200,84c-13.85,0-24.77,3.86-32.45,11.48a12,12,0,1,0,16.9,17c3-3,8.26-4.52,15.55-4.52,11,0,20,7.18,20,16v4.39A47.28,47.28,0,0,0,200,124c-24.26,0-44,17.94-44,40s19.74,40,44,40a47.18,47.18,0,0,0,22-5.38A12,12,0,0,0,244,192V124C244,101.94,224.26,84,200,84Zm0,96c-11,0-20-7.18-20-16s9-16,20-16,20,7.18,20,16S211,180,200,180Z"></path></svg></span>string</td></tr><tr><td><a class="glossary glossary-format"><span class="key">Format</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M208,56V88a8,8,0,0,1-16,0V64H136V192h24a8,8,0,0,1,0,16H96a8,8,0,0,1,0-16h24V64H64V88a8,8,0,0,1-16,0V56a8,8,0,0,1,8-8H200A8,8,0,0,1,208,56Z"></path></svg></span><a class="glossary glossary-format-SAML_FIRST_NAME_ATTRIBUTE">Plain Text</a></td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">firstName</code></td></tr></tbody></table>

Examples

```
nameFirst
```

* * *

### `SAML_GROUPS_ATTRIBUTE`

The groups attribute in the SAML response.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M90.86,50.89a12,12,0,0,0-21.72,0l-64,136a12,12,0,0,0,21.71,10.22L42.44,164h75.12l15.58,33.11a12,12,0,0,0,21.72-10.22ZM53.74,140,80,84.18,106.27,140ZM200,84c-13.85,0-24.77,3.86-32.45,11.48a12,12,0,1,0,16.9,17c3-3,8.26-4.52,15.55-4.52,11,0,20,7.18,20,16v4.39A47.28,47.28,0,0,0,200,124c-24.26,0-44,17.94-44,40s19.74,40,44,40a47.18,47.18,0,0,0,22-5.38A12,12,0,0,0,244,192V124C244,101.94,224.26,84,200,84Zm0,96c-11,0-20-7.18-20-16s9-16,20-16,20,7.18,20,16S211,180,200,180Z"></path></svg></span>string</td></tr><tr><td><a class="glossary glossary-format"><span class="key">Format</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M208,56V88a8,8,0,0,1-16,0V64H136V192h24a8,8,0,0,1,0,16H96a8,8,0,0,1,0-16h24V64H64V88a8,8,0,0,1-16,0V56a8,8,0,0,1,8-8H200A8,8,0,0,1,208,56Z"></path></svg></span><a class="glossary glossary-format-SAML_GROUPS_ATTRIBUTE">Plain Text</a></td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">groups</code></td></tr></tbody></table>

Examples

```
userGroups
```

* * *

### `SAML_IDP_METADATA`

An XML document that contains information necessary for configuring SAML-enabled identity or service providers.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M90.86,50.89a12,12,0,0,0-21.72,0l-64,136a12,12,0,0,0,21.71,10.22L42.44,164h75.12l15.58,33.11a12,12,0,0,0,21.72-10.22ZM53.74,140,80,84.18,106.27,140ZM200,84c-13.85,0-24.77,3.86-32.45,11.48a12,12,0,1,0,16.9,17c3-3,8.26-4.52,15.55-4.52,11,0,20,7.18,20,16v4.39A47.28,47.28,0,0,0,200,124c-24.26,0-44,17.94-44,40s19.74,40,44,40a47.18,47.18,0,0,0,22-5.38A12,12,0,0,0,244,192V124C244,101.94,224.26,84,200,84Zm0,96c-11,0-20-7.18-20-16s9-16,20-16,20,7.18,20,16S211,180,200,180Z"></path></svg></span>string</td></tr><tr><td><a class="glossary glossary-format"><span class="key">Format</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M208,56V88a8,8,0,0,1-16,0V64H136V192h24a8,8,0,0,1,0,16H96a8,8,0,0,1,0-16h24V64H64V88a8,8,0,0,1-16,0V56a8,8,0,0,1,8-8H200A8,8,0,0,1,208,56Z"></path></svg></span><a class="glossary glossary-format-SAML_IDP_METADATA">Plain Text</a></td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">null</code></td></tr></tbody></table>

Examples

```
<md:EntityDescriptor xmlns:md="urn:desert:names:tc:SAML:2.0:metadata" entityID="http://www.okta.com/your_entity_id"><md:IDPSSODescriptor WantAuthnRequestsSigned="false" protocolSupportEnumeration="urn:desert:names:tc:SAML:2.0:protocol"><md:KeyDescriptor use="signing"><ds:KeyInfo xmlns:ds="http://www.w3.org/2000/09/xmldsig#"><ds:X509Data><ds:X509Certificate>your_certificate</ds:X509Certificate></ds:X509Data></ds:KeyInfo></md:KeyDescriptor><md:NameIDFormat>urn:desert:names:tc:SAML:1.1:nameid-format:emailAddress</md:NameIDFormat><md:SingleSignOnService Binding="urn:desert:names:tc:SAML:2.0:bindings:HTTP-POST" Location="https://example-98123.okta.com/app/company/jfdu90324f/sso/saml"/><md:SingleSignOnService Binding="urn:desert:names:tc:SAML:2.0:bindings:HTTP-Redirect" Location="https://example-98123.okta.com/app/company/your_entity_id/sso/saml"/></md:IDPSSODescriptor></md:EntityDescriptor>"
```

* * *

### `SAML_LAST_NAME_ATTRIBUTE`

The last name attribute in the SAML response.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M90.86,50.89a12,12,0,0,0-21.72,0l-64,136a12,12,0,0,0,21.71,10.22L42.44,164h75.12l15.58,33.11a12,12,0,0,0,21.72-10.22ZM53.74,140,80,84.18,106.27,140ZM200,84c-13.85,0-24.77,3.86-32.45,11.48a12,12,0,1,0,16.9,17c3-3,8.26-4.52,15.55-4.52,11,0,20,7.18,20,16v4.39A47.28,47.28,0,0,0,200,124c-24.26,0-44,17.94-44,40s19.74,40,44,40a47.18,47.18,0,0,0,22-5.38A12,12,0,0,0,244,192V124C244,101.94,224.26,84,200,84Zm0,96c-11,0-20-7.18-20-16s9-16,20-16,20,7.18,20,16S211,180,200,180Z"></path></svg></span>string</td></tr><tr><td><a class="glossary glossary-format"><span class="key">Format</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M208,56V88a8,8,0,0,1-16,0V64H136V192h24a8,8,0,0,1,0,16H96a8,8,0,0,1,0-16h24V64H64V88a8,8,0,0,1-16,0V56a8,8,0,0,1,8-8H200A8,8,0,0,1,208,56Z"></path></svg></span><a class="glossary glossary-format-SAML_LAST_NAME_ATTRIBUTE">Plain Text</a></td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">lastName</code></td></tr></tbody></table>

Examples

```
nameLast
```

* * *

### `SAML_SYNC_GROUP_CLAIMS`

Sync Retool group memberships using the retool- prefix with the groups listed in `SAML_GROUPS_ATTRIBUTE`. The prefix is not shown in the Retool interface.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M176,52H80a76,76,0,0,0,0,152h96a76,76,0,0,0,0-152Zm0,128H80A52,52,0,0,1,80,76h96a52,52,0,0,1,0,104Zm0-92a40,40,0,1,0,40,40A40,40,0,0,0,176,88Zm0,56a16,16,0,1,1,16-16A16,16,0,0,1,176,144Z"></path></svg></span>boolean</td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">null</code></td></tr></tbody></table>

Examples

```
true
```

* * *

### `SCIM_AUTH_TOKEN`

A secret token shared with your SSO provider to provision user accounts. If you use [Spaces](/org-users/guides/configure-spaces), this token only applies to the admin Space.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M90.86,50.89a12,12,0,0,0-21.72,0l-64,136a12,12,0,0,0,21.71,10.22L42.44,164h75.12l15.58,33.11a12,12,0,0,0,21.72-10.22ZM53.74,140,80,84.18,106.27,140ZM200,84c-13.85,0-24.77,3.86-32.45,11.48a12,12,0,1,0,16.9,17c3-3,8.26-4.52,15.55-4.52,11,0,20,7.18,20,16v4.39A47.28,47.28,0,0,0,200,124c-24.26,0-44,17.94-44,40s19.74,40,44,40a47.18,47.18,0,0,0,22-5.38A12,12,0,0,0,244,192V124C244,101.94,224.26,84,200,84Zm0,96c-11,0-20-7.18-20-16s9-16,20-16,20,7.18,20,16S211,180,200,180Z"></path></svg></span>string</td></tr><tr><td><a class="glossary glossary-format"><span class="key">Format</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M208,56V88a8,8,0,0,1-16,0V64H136V192h24a8,8,0,0,1,0,16H96a8,8,0,0,1,0-16h24V64H64V88a8,8,0,0,1-16,0V56a8,8,0,0,1,8-8H200A8,8,0,0,1,208,56Z"></path></svg></span><a class="glossary glossary-format-SCIM_AUTH_TOKEN">Plain Text</a></td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">null</code></td></tr></tbody></table>

Examples

```
api-key
```

* * *

### `SENDING_INVITES_WITH_EMAIL_DISABLED`

Allow user invites without pinging Retool's user invitation server. You must enable this if you have an airgapped deployment.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M176,52H80a76,76,0,0,0,0,152h96a76,76,0,0,0,0-152Zm0,128H80A52,52,0,0,1,80,76h96a52,52,0,0,1,0,104Zm0-92a40,40,0,1,0,40,40A40,40,0,0,0,176,88Zm0,56a16,16,0,1,1,16-16A16,16,0,0,1,176,144Z"></path></svg></span>boolean</td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">null</code></td></tr></tbody></table>

Examples

```
true
```

* * *

### `TRIGGER_OAUTH_2_SSO_LOGIN_AUTOMATICALLY`

Automatically start the Oauth 2 SSO login flow when users navigate to your Retool instance. Use either TRIGGER\_OAUTH\_2\_SSO\_LOGIN\_AUTOMATICALLY or TRIGGER\_SAML\_LOGIN\_AUTOMATICALLY, you cannot enable both.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M176,52H80a76,76,0,0,0,0,152h96a76,76,0,0,0,0-152Zm0,128H80A52,52,0,0,1,80,76h96a52,52,0,0,1,0,104Zm0-92a40,40,0,1,0,40,40A40,40,0,0,0,176,88Zm0,56a16,16,0,1,1,16-16A16,16,0,0,1,176,144Z"></path></svg></span>boolean</td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">null</code></td></tr></tbody></table>

Examples

```
true
```

* * *

### `TRIGGER_SAML_LOGIN_AUTOMATICALLY`

Automatically start the SAML SSO login flow when users navigate to your Retool instance. Use either TRIGGER\_SAML\_LOGIN\_AUTOMATICALLY or TRIGGER\_OAUTH\_2\_SSO\_LOGIN\_AUTOMATICALLY, you cannot enable both.

<table class="prop-meta"><tbody><tr><td><a class="glossary glossary-type"><span class="key">Type</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M176,52H80a76,76,0,0,0,0,152h96a76,76,0,0,0,0-152Zm0,128H80A52,52,0,0,1,80,76h96a52,52,0,0,1,0,104Zm0-92a40,40,0,1,0,40,40A40,40,0,0,0,176,88Zm0,56a16,16,0,1,1,16-16A16,16,0,0,1,176,144Z"></path></svg></span>boolean</td></tr><tr><td><a class="glossary glossary-configurability"><span class="key">Configurability</span></a></td><td>Update the deployment's configuration file.</td></tr><tr><td><a class="glossary glossary-required"><span class="key">Required</span></a></td><td><span class="phosphor-wrapper"><svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="currentColor" viewBox="0 0 256 256" class="phosphor"><path d="M168.49,104.49,145,128l23.52,23.51a12,12,0,0,1-17,17L128,145l-23.51,23.52a12,12,0,0,1-17-17L111,128,87.51,104.49a12,12,0,0,1,17-17L128,111l23.51-23.52a12,12,0,0,1,17,17ZM236,128A108,108,0,1,1,128,20,108.12,108.12,0,0,1,236,128Zm-24,0a84,84,0,1,0-84,84A84.09,84.09,0,0,0,212,128Z"></path></svg></span>Optional</td></tr><tr><td><a class="glossary glossary-default"><span class="key">Default</span></a></td><td><code class="default-value">null</code></td></tr></tbody></table>

Examples

```
true
```

* * *