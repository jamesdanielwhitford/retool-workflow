# Query caching

Learn more about caching query results to increase app performance.

Retool provides support for caching query results, allowing users to better manage their data. By caching query results, you can speed up the performance and load speeds of an application.

Query caching is most helpful in cases of:

-   Expensive database queries on slow updating datasets. Running an aggregation query over months of event data can be expensive and slow. Caching the results of these queries means expensive queries run less frequently and results load faster.
-   Database or API queries that return a very large amount of results. Querying your database for 5,000+ rows of data can be very resource-intensive for your application. Caching the results can free up the time and resources that the query would originally have used.

Caching is not recommended for transactional queries. If your data is updating in realtime, via an upstream source or Retool app actions, caching increases the likelihood that your users will see stale, incorrect data.

## How query caching works

When enabled, queries are cached server-side inside of the Retool database connector. Whenever a query is run, Retool checks the inputs and cache duration lifespan to determine whether to return cached results or route the query to your database.

If the exact same query is run using the same inputs within the **Cache duration** lifespan, the cached result is returned rather than querying the resource. If the cache lifespan for the specific query and input combination has expired or the cache has been invalidated, the query is routed to the resource.

![Query cache flow diagram](https://docs.retool.comhttps://docs.retool.com/assets/images/6717ef33-1cbc-43a7-b31c-8eba336a4dad-d853aa8147454e5780675faa0147e66e.png)

By default, the cache is shared across users in the same organization. If two users run a query with the same requests—even with different auth tokens—the cached results are still returned.

Administrators can disable **Cache queries across all users** in your organization's [Advanced](https://login.retool.com/auth/login?source=docs&redirectOnLogin=settings/advanced) settings to perform caching on a per-user basis instead.

![](https://docs.retool.comhttps://docs.retool.comdata:image/png;base64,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)

## Use query caching

Caching is set at the query level. Check **Cache the results of this query** in the **Advanced** tab of the query editor to turn on caching for a specific query. You must specify the number of seconds the query should be cached for (e.g., `3600` for one hour).

![Enabling query caching](https://docs.retool.comhttps://docs.retool.com/assets/images/8baad8bc7200a769b99ea91a68b8a285-1800-998bf027bf60f4cecb88bb9ba85ed45a.jpg)

### Monitor the cache

You can use cache-related [query properties](/queries/reference/objects/query) to determine if a cached result was used, when the cached results were fetched from the resource and whether the next run will hit the cache.

| Property | Description |
| --- | --- |
| `query.servedFromCache` | Boolean indicating whether query results were returned from cache. |
| `query.lastReceivedFromResourceAt` | Unix timestamp in milliseconds when the query result was last received from the resource. |
| `query.cacheKeyTtl` | The cache duration in seconds, referenced as the TTL (Time to Live) time. If `query.lastReceivedFromResourceAt + (query.cacheKeyTtl * 1000) > Date.now()` the next run will query the resource and cache fresh results. |

### Invalidate the cache

You can use the [invalidateCache()](/queries/reference/objects/query#invalidatecache) JavaScript method to invalidate the cache before the TTL runs out. You can also use [event handlers](/apps/guides/interaction-navigation/event-handlers) to invalidate the cache by selecting the **Control query** action and **Clear cache** method.

## Configure the cache for Self-hosted deployments

### Redis caching

Without a Redis-connected resource, the cache is stored on the local file system of the Retool server. The cache can be invalidated if the Retool worker stops running which may cause in-memory and file system caches to be wiped.

With a Redis-connected resource, the cache is stored within Redis instead of the file system, and is automatically set up once connected. This enables greater flexibility around caching behavior and also gives you visibility on how data is stored.

Refer to our documentation on [environment variables](/self-hosted/reference/environment-variables/redis) to view Redis-specific variable information. Once set up and connected, Retool automatically leverages the Redis instance as a caching layer for queries with caching enabled.

### Connect Retool to Redis on AWS ElastiCache

1.  Log in to the AWS console for your appropriate region.
2.  Create an Amazon ElastiCache cluster.
3.  Choose Redis as your cluster engine. Do not enable cluster mode. Cluster mode will handle spreading keys across multiple shards. By default, the Redis shard should be able to store 13GB of data which is substantial.

![](https://docs.retool.comhttps://docs.retool.com/assets/images/045735b-Screen_Shot_2021-06-11_at_3.56.29_PM-3fc0e00eb7b9ddf0c7101a40ef84e9b4.png)

4.  Enter the name and description of the cluster. Leave the rest of the fields as-is.

-   **Port**: 6379 by default. A [custom port](https://www.cloudconformity.com/knowledge-base/aws/ElastiCache/default-port.html) can be specified as an additional layer of protection though for most use cases is not required.
-   **Node type**: Large by default. Automatically set to be able to store 13GB of data.
-   **Multi-AZ**: True by default. Multi-AZ is especially useful when we have strong high availability requirements for the use case (many users, critical workflow). Redis is usually highly available even without this feature as long as we replicate to at least 2 nodes.
-   **Number of Replicas**: 2 by default. This will replicate the data into 2 other nodes as well.

In the event that the primary node for the cluster fails, Multi-AZ ensures that it follows protocol to assign a new primary immediately (taking the read replica with the fastest recorded latency times). For small or medium use cases, or for testing purposes, you can set this to `false`. You can change this retroactively by modifying the replication group.

5.  Advanced Redis Settings: Ensure we are under the same VPC for this Redis instance as the instance where Retool is deployed. Otherwise, the two will not be able to communicate. For Multi-AZs, we need to provide two subnets.

![](https://docs.retool.comhttps://docs.retool.com/assets/images/caffb4f-8_B9UI79-d7391b70af1eb28207021441ad5b718f.png)

6.  Data Management: **Enable automatic backups**. This is optional but highly recommended. If you experience unexplained issues, you can retrieve the previous backup.
    
7.  Create Cluster.
    

#### Monitor the Redis instance

1.  Log in to the Retool instance (or create a new one in the same VPC as both Retool and Redis) and enter the following commands.

```
sudo wget http://download.redis.io/redis-stable.tar.gzsudo tar xvzf redis-stable.tar.gzcd redis-stablesudo CC=clang make BUILD_TLS=yes # only if TLS is enabled
```

2.  Read the Redis instance by running either of the two commands below. The cluster endpoint should be the reader hostname. The port number should be the port number entered above (by default, it is 6379).

```
# If no password is setup, run:redis-cli -h <cluster-endpoint> -c -p <port number># Otherwise...redis-cli -h <cluster-endpoint> --tls -a <your-password> -p <port number>
```

3.  Once in the Redis CLI, run some `get` and `set` commands to verify expected behavior. Running the `INFO` command displays stats for the Redis cluster.