# Query GraphQL APIs

Learn how to query GraphQL APIs.

If you're unfamiliar with GraphQL, check out the [Introduction to GraphQL](https://graphql.org/learn/) guide by the [GraphQL Foundation](https://graphql.org/foundation/) to learn more about its fundamental concepts.

You can write queries to interact with an existing [GraphQL resource](/data-sources/guides/connect/graphql) in your Retool organization. Retool can read GraphQL schema from the API's introspection endpoint, which enables autocomplete and linting of GraphQL queries.

To interact with a GraphQL API that is not configured as a resource, select the **GraphQL** resource from the **Resource** field in the query editor. You manually define the API endpoint and other parameters in the available fields.

Clicking **Test** on a GraphQL query runs the query with your latest changes. Retool recommends testing your query on non-production data to avoid making unintended changes to your resource. Refer to [Testing queries](/queries/quickstart#testing-queries) for more information.

The following example is a GraphQL query that retrieves a list of three SpaceX launches.

[Demo](https://docsdemos.retool.com/embedded/public/196d33dc-eed6-49e8-bb3c-bd007d0370c3)

### Query

SpaceX launch history

```
query Launches($limit: Int) {  histories(limit: $limit) {    details    title    event_date_utc    id  }}
```

### Response

Response

```
{  "data": {    "histories": [      {        "details": "Falcon 1 becomes the first privately developed liquid-fuel rocket to reach Earth orbit.",        "title": "Falcon reaches Earth orbit",        "event_date_utc": "2008-09-28T23:15:00Z",        "id": "5f6fb2cfdcfdf403df37971e"      },      ...    ]  }}
```

## Reference values in GraphQL variables

Unlike other query types, you use [variables](https://graphql.org/learn/queries/#variables) to reference values within Retool in the query body. You specify the variables to use in the query editor and then reference those within the GraphQL query body.

GraphQL variables begin with the `$` character. In the previous example, `$limit` references the **limit** variable from the query editor.

![GraphQL variables in the query editor.](https://docs.retool.comhttps://docs.retool.com/assets/images/graphql-variable-11a025502d89eb0c0ae2d3c174c19b5f.png)

In certain situations you may need to use JavaScript directly in the query body (e.g., to dynamically specify a query field, rather than a value). You can use `{{ }}` expressions in the query body.

## Fetch and mutate data

GraphQL queries that only fetch data can run automatically. GraphQL queries that modify data must contain a `mutation` field. Similar to **POST** REST API requests, mutation queries cannot run automatically and must be triggered by an event handler.

## Paginate GraphQL data

The [Table](https://retool.com/components/table) component supports [GraphQL Relay-based cursor pagination](https://relay.dev/graphql/connections.htm). You can enable this from the **Add-ons** section of the Inspector.

1.  Click **+** and select **Pagination**.
2.  Click the **Pagination** add-on and toggle **Enable server-side pagination**.
3.  Set the **Pagination type** to **GraphQL Relay Cursor based**.

Refer to the [server-side pagination](/apps/guides/data/table/pagination) guide to learn more about paginating data.