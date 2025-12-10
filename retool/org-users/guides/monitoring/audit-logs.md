# View user audit logs

Learn how to view and query user audit logs.

| Audit Logs Availability |
| --- |
| Cloud | Generally Available | 
-   business
-   enterprise

 |
| Self-hosted Edge 3.36 or later | Generally Available | 

-   business
-   enterprise

 |
| Self-hosted Stable 3.33 or later | Generally Available | 

-   business
-   enterprise

 |

Audit logs require administrator [permissions](/permissions/quickstart).

Retool automatically logs user actions, such as query runs and password resets. The logs include the user's name, the action taken, and when the action took place.

You can access audit logs from either:

-   The **User** menu on the top-right when browsing your organization.
-   The **Retool** menu on the top-left of the App IDE.

![Viewing audit logs](https://docs.retool.comhttps://docs.retool.com/assets/images/4c500738-723c-4873-a42f-04377c2a45b2-0d8511cbbfe62d9785351b81820c6d8b.png)

## Logged events

By default, Retool captures the following events in the audit log:

| Action | Identifier in logs |
| --- | --- |
| Query runs | `QUERY_RUN` |
| Query tests | `QUERY_PREVIEW` |
| Page views | `PAGE_VIEW` |
| User logs in | `LOGIN` |
| User logs out | `LOGOUT` |
| User signs up | `SIGN_UP` |
| User redeems an invite | `REDEEM_INVITE` |
| User invites another user | `INVITE_USER` |
| User re-sends invite | `RE_INVITE_USER` |
| User runs a query in the Query Library | `PLAYGROUND_QUERY_RUN` |
| User disables two-factor authentication | `DISABLE_TWO_FACTOR_AUTH` |
| User requests a password reset link | `REQUEST_PASSWORD_RESET_LINK` |
| User requests passwordless login | `REQUEST_PASSWORDLESS_LOGIN` |
| User confirms a password reset request | `CONFIRM_PASSWORD_RESET_LINK` |
| User creates a group | `CREATE_GROUP` |
| User deletes a group | `DELETE_GROUP` |
| User adds other users to a group | `ADD_USERS_TO_GROUP` |
| User removes other users from a group | `REMOVE_USERS_FROM_GROUP` |
| User disables another user | `DISABLE_USER` |
| User enables another user | `ENABLE_USER` |
| User updates an organization | `UPDATE_ORGANIZATION` |
| User creates a resource | `CREATE_RESOURCE` |
| User updates a resource | `UPDATE_RESOURCE` |
| User deletes a resource | `DELETE_RESOURCE` |
| User exports a page | `PAGE_EXPORT` |
| User creates a workflow | `CREATE_WORKFLOW` |
| User deletes a workflow | `DELETE_WORKFLOW` |
| User releases a workflow | `RELEASE_WORKFLOW` |
| User views a workflow | `VIEW_WORKFLOW` |
| User runs a workflow manually | `RUN_WORKFLOW` |
| User runs a workflow block manually | `RUN_WORKFLOW_BLOCK` |
| User enables a workflow trigger | `ENABLE_TRIGGER` |
| User disables a workflow trigger | `DISABLE_TRIGGER` |

To access the audit log, visit `/audit`. You can see a list of all the events, the user who performed them, and the time. You can also explore more detailed information, including the exact query, the parameters passed, the user's IP address, or response time.

Audit logs for Retool Cloud organizations are retained for one year. Self-hosted deployments manage their own audit log retention.

## Access audit logs in SQL

Access to the audit logs SQL table are only available on self-hosted deployments. If you're interested in a self-hosted deployment, [reach out](https://retool.com/demo/?meeting_page_source=docs) for a demo.

Self-hosted Retool deployments can use SQL to query the audit logs database table.

### Query audit logs in SQL

Retool logs events to the `audit_trail_events` table in the [postgres](/self-hosted/concepts/architecture#postgres) database of the deployment instance. You can create a [PostgreSQL resource](/data-sources/guides/connect/postgresql) if you want to build apps and workflows to query audit log data.

The `audit_trail_events` table contains the following columns.

| Column | Description |
| --- | --- |
| `actionType` | The type of action taken. See [Logged events](#logged-events) for possible values. |
| `userId` | The ID of the user taking the action. |
| `ipAddress` | The IP address of the user taking the action. |
| `responseTimeMs` | The response time of the action, in milliseconds. |
| `pageName` | The name of the app, module, workflow, or page on which the action was taken. |
| `queryName` | For query actions, the name of the query. |
| `resourceName` | For actions on resources, the name of the resource. |
| `metadata` | Additional data about the action. |

You can join the `audit_trail_events` table with the `users` table to learn more details about the users who performed actions. For example, the following query returns records of groups created and the user who created each group.

```
selectu.email, u."userName", a."actionType", a.metadatafrom  audit_trail_events a  join users u on a."userId" = u.id  where a."actionType" = 'CREATE_GROUP';
```

## Export and download audit logs

If you self-host Retool, you can export and stream audit logs using SQL and `stdout` or by connecting to DataDog, which is supported on Retool Cloud as well.

### Output audit logs to stdout

If you self-host Retool, set the [environment variable](/self-hosted/reference/environment-variables/#log_audit_events) `LOG_AUDIT_EVENTS=true` to output all audit log events to `stdout`. This is useful if you use external services to monitor and consume logs from `stdout`. You can set up a sidecar service that ingests these logs and set up custom monitoring in your APM solution.

### Stream audit logs to Datadog and Splunk

This feature is only available on the Enterprise plan. If you self-host Retool, you must be running version 3.38 or later for Datadog and 3.114 or later for Splunk.

### Datadog

To configure Datadog:

1.  [Create a Datadog API key](https://docs.datadoghq.com/account_management/api-app-keys/) for streaming Retool audit logs.
2.  Enter your Datadog API key on **Settings** > **Advanced** under **Audit Log**.

Logs will be sent to Datadog with `service:retool-audit-log` attribute.

### Splunk

To configure Splunk:

1.  [Create an HTTP Event Collector (HEC) token](https://docs.splunk.com/Documentation/Splunk/9.3.2/Data/UsetheHTTPEventCollector) for Retool audit logs.
2.  [Determine the HEC URI](https://docs.splunk.com/Documentation/Splunk/9.3.2/Data/UsetheHTTPEventCollector#Send_data_to_HTTP_Event_Collector) where the logs should be sent.
3.  Enter your HEC token and URI on **Settings** > **Advanced** under **Audit Log**.

Retool sends logs to Splunk with `source:retool-audit-log` attribute.

### Download audit logs on Retool Cloud

Retool Cloud customers on Business and Enterprise plans can download audit logs directly from the Audit Logs page.

![Downloading audit logs](https://docs.retool.comhttps://docs.retool.com/assets/images/2f37b6fe-3022-409b-bd2a-1575218903cc-9d66945e8c25008d6d9c7ef96fb04400.png)

After selecting a date range and starting a download, the download job is displayed in a list with a **Pending** status. Once complete, a temporary link with a compressed CSV file is made available in the **Downloads** list. The link expires an hour after being created.

### Download audit logs on Self-hosted

If you self-host Retool and have connected to the Retool audit logs database table, you can export audit logs through the following SQL command:

```
\copy audit_trail_events to 'audit_logs' csv;
```

## Hide query data from logs

You can hide parameters from logs on a per-query basis. See the [query documentation](/queries/quickstart#hide-parameters-from-audit-logs) for more details.

To prevent all headers in queries from being logged, enable the `HIDE_ALL_HEADERS_IN_AUDIT_LOG_EVENTS` [environment variable](/self-hosted/reference/environment-variables/#hide_all_headers_in_audit_log_events). This is only available on self-hosted deployments.