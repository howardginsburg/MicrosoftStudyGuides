# DP-420 domain 1 — Microsoft Learn research notes


## 1.1.1
<!-- staged:1-1-1 -->
# 1.1.1 Evaluate consistency levels
- Five levels; Session is the default; account-level default, client/request can only relax (weaker).
- Strong/bounded staleness reads use local minority quorum (2 replicas) -> ~2x read RU; writes same RU at all levels; Strong writes need global majority.
- Strong not supported with multi-region writes; bounded staleness on multi-write is an anti-pattern.
- Bounded staleness minimum K/T: single region 10 ops / 5 s; multi-region 100,000 ops / 300 s.
- Session token returned after each write; share it across clients for read-your-writes.
- https://learn.microsoft.com/en-us/azure/cosmos-db/consistency-levels
- https://learn.microsoft.com/azure/cosmos-db/request-units
- https://learn.microsoft.com/azure/cosmos-db/global-distribution


## 1.1.2
<!-- staged:1-1-2 -->
# 1.1.2 Evaluate Request Unit (RU) consumption requirements
- RU = normalized CPU/IOPS/memory; deterministic; 1 KB point read = 1 RU; 100 KB point read = 10 RUs; ~5 RU create of 1 KB item (cost planning table).
- Factors: item size, indexing/indexed properties, property count, consistency (strong/bounded ~2x reads), read type (point < query), query patterns, scripts.
- Query with id filter is not a point read.
- RequestCharge (.NET) / x-ms-request-charge header (Python last_response_headers).
- 429 RequestRateTooLarge + x-ms-retry-after-ms; SDKs retry automatically (.NET default 9 retries / 30 s).
- RU/s provisioned per region: R x N regions.
- https://learn.microsoft.com/azure/cosmos-db/request-units
- https://learn.microsoft.com/azure/cosmos-db/optimize-cost-reads-writes
- https://learn.microsoft.com/azure/cosmos-db/troubleshoot-request-rate-too-large
- https://learn.microsoft.com/azure/cosmos-db/performance-tips-python-sdk


## 1.1.3
<!-- staged:1-1-3 -->
# 1.1.3 Evaluating and configuring appropriate throughput
- Manual min 400 RU/s container; shared DB 400 RU/s for first 25 containers (+100 per container beyond 25); max 25 containers per shared DB.
- Autoscale: 10%-100% of Tmax, min Tmax 1,000 (100-1,000); billed hourly on highest RU/s reached; minimum max = MAX(1000, 10*GB, highest/10).
- Manual minimum = MAX(400, 1*GB, highest ever/100). Scaling beyond 100x min may be async (partition splits).
- Serverless: single region, no throughput set/read, no shared DB, ~5,000 RU/s per partition, no guarantees.
- Burst capacity: per partition, 5 min idle capacity at up to 3,000 RU/s; provisioned only; account-level.
- Priority-based execution: High/Low per request, low throttled first (best effort); default High; enable via az cosmosdb update --enable-priority-based-execution. .NET PriorityLevel, Python priority="Low".
- Container-level throughput recommended for production; shared DB gives no per-container guarantee.
- https://learn.microsoft.com/azure/cosmos-db/set-throughput
- https://learn.microsoft.com/azure/cosmos-db/concepts-limits
- https://learn.microsoft.com/azure/cosmos-db/serverless
- https://learn.microsoft.com/azure/cosmos-db/serverless-performance
- https://learn.microsoft.com/azure/cosmos-db/burst-capacity
- https://learn.microsoft.com/azure/cosmos-db/priority-based-execution
- https://learn.microsoft.com/azure/cosmos-db/how-to-provision-autoscale-throughput
- https://learn.microsoft.com/azure/cosmos-db/autoscale-faq


## 1.1.4
<!-- staged:1-1-4 -->
# 1.1.4 research notes
- Unique keys: defined only at container creation; scoped to logical partition; policy can't be changed afterward.
- Burst capacity: account property enableBurstCapacity; up to 5 min idle capacity per physical partition at up to 3000 RU/s; provisioned only (not serverless); not guaranteed.
- Container ARM properties include conflictResolutionPolicy, computedProperties, clientEncryptionPolicy, analyticalStorageTtl.
- Partition key change requires a new container + migration.
- https://learn.microsoft.com/azure/cosmos-db/unique-keys
- https://learn.microsoft.com/azure/cosmos-db/burst-capacity
- https://learn.microsoft.com/azure/cosmos-db/resource-model
- https://learn.microsoft.com/azure/cosmos-db/change-partition-key


## 1.1.5
<!-- staged:1-1-5 -->
# 1.1.5 research notes
- Data-plane RBAC: read metadata, item CRUD, queries, change feed, sprocs, conflicts — not resource management (no create db/container).
- Role assignment via az cosmosdb sql role assignment create; scopes '/', /dbs/<db>, /dbs/<db>/colls/<c>.
- Unique keys defined at container creation via portal/SDK (UniqueKeyPolicy).
- Database-level throughput is shared by containers; container-level is dedicated.
- https://learn.microsoft.com/azure/cosmos-db/how-to-connect-role-based-access-control
- https://learn.microsoft.com/azure/cosmos-db/resource-model
- https://learn.microsoft.com/azure/cosmos-db/how-to-define-unique-keys


## 1.1.6
<!-- staged:1-1-6 -->
# 1.1.6 research notes
- Gateway (HTTPS 443) supported by all SDKs; Direct (TCP) only .NET and Java; Direct needs ports 10000-20000 (0-65535 with private endpoints); missing ports -> 503.
- Preferred regions: ordered list; SDK picks optimal endpoint and fails over; Python preferred_locations.
- Collocate clients with the account (1-2 ms same region vs >50 ms cross-coast).
- Singleton client per account per app; .NET 429 retry defaults 9 attempts / 30 s.
- https://learn.microsoft.com/azure/cosmos-db/sdk-connection-modes
- https://learn.microsoft.com/azure/cosmos-db/conceptual-resilient-sdk-applications
- https://learn.microsoft.com/azure/cosmos-db/tutorial-global-distribution
- https://learn.microsoft.com/azure/cosmos-db/performance-tips-python-sdk


## 1.2.1
<!-- staged:1-2-1 -->
# 1.2.1 research notes
- Pages split by MaxItemCount, RU throttling, response size (4 MB), execution time (5 s); empty pages possible before completion.
- MaxItemCount = -1 means no per-page item cap; REST header default 100, range 1–1000.
- Continuation token resumes stateless query; drain until token null / HasMoreResults false.
- OFFSET/LIMIT is inefficient for deep paging (charges for skipped items); prefer continuation tokens.
- URLs: https://learn.microsoft.com/cosmos-db/query/pagination ; https://learn.microsoft.com/azure/cosmos-db/concepts-limits#per-request-limits ; https://learn.microsoft.com/ef/core/providers/cosmos/querying#pagination ; https://learn.microsoft.com/training/modules/query-azure-cosmos-db-nosql/


## 1.2.2
<!-- staged:1-2-2 -->
# 1.2.2 research notes
- Point read requires id + partition key; methods ReadItemAsync, ReadItemStreamAsync, ReadManyItemsAsync (.NET).
- ReadManyItemsAsync takes (id, PartitionKey) tuples; better latency than query with IN.
- Hierarchical keys: PartitionKeyBuilder in .NET; Python passes list of all levels to read_item.
- Point read of 1 KB item ~1 RU (cost optimization guidance).
- URLs: https://learn.microsoft.com/azure/cosmos-db/how-to-dotnet-read-item ; https://learn.microsoft.com/azure/cosmos-db/hierarchical-partition-keys ; https://learn.microsoft.com/azure/cosmos-db/optimize-cost-reads-writes


## 1.2.3
<!-- staged:1-2-3 -->
# 1.2.3 research notes
- Patch ops: Add, Set, Replace (strict, fails if missing), Remove (error if missing), Increment (creates if absent, +/- values), Move (requires from).
- Max 10 patch operations per single-document patch; also usable in transactional batch and bulk.
- Conditional update via SQL-like filter predicate; fails if not satisfied (412).
- Patch reduces client CPU/latency/bandwidth and merges discrete paths in multi-region writes.
- Create 409 on duplicate; Replace full document; Upsert create-or-replace; delete by partition key is preview.
- URLs: https://learn.microsoft.com/azure/cosmos-db/partial-document-update ; https://learn.microsoft.com/en-us/azure/cosmos-db/nosql/how-to-dotnet-create-item


## 1.2.4
<!-- staged:1-2-4 -->
- Transactional batch: one logical partition/container; ops serialized into one request; all-or-nothing; failed op returns own code (409 for duplicate create), others 424.
- Limits: max 100 operations per batch; 2 MB max request size (EF Core doc also states 2 MB batch total).
- Python: execute_item_batch(batch_operations=[(op, args, kwargs)], partition_key=...); kwargs if_match_etag / if_none_match_etag / filter_predicate.
- Bulk (.NET/Java AllowBulkExecution) = independent ops, no rollback; Python SDK has no equivalent switch (Q&A) -> concurrency via async.
- https://learn.microsoft.com/azure/cosmos-db/transactional-batch
- https://learn.microsoft.com/azure/cosmos-db/concepts-limits
- https://learn.microsoft.com/python/api/overview/azure/cosmos-readme?view=azure-python
- https://learn.microsoft.com/training/modules/implement-azure-cosmos-db-nosql-operations/


## 1.2.5
<!-- staged:1-2-5 -->
- DefaultTimeToLive: null/missing = off (item ttl ignored); -1 = on, no default expiry; n = expire n s after last modified.
- Item ttl overrides default; -1 never expires; null item ttl unsupported (omit to inherit). Max 2,147,483,647 s.
- Expired items vanish from queries immediately; background delete uses leftover RUs (provisioned) or billed as deletes (serverless).
- Change feed latest-version mode excludes deletes (incl. TTL); use soft delete or all versions and deletes mode.
- https://learn.microsoft.com/azure/cosmos-db/time-to-live
- https://learn.microsoft.com/training/modules/implement-azure-cosmos-db-nosql-operations/


## 1.2.6
<!-- staged:1-2-6 -->
- OCC: _etag changes on each update; If-Match with stale ETag -> HTTP 412; client re-fetches and retries. If-None-Match also supported.
- Replace requires explicit if-match in request options; stored procedures implicitly check ETags and roll back on conflict.
- .NET ItemRequestOptions.IfMatchEtag; Python etag + match_condition (azure.core MatchConditions); Python batch kwargs if_match_etag / filter_predicate.
- 412 not retried by SDK (resilient SDK apps table lists retryable codes).
- Multi-region writes: conflict resolution policy LWW (_ts or custom numeric path, default) or custom (merge sproc / conflicts feed).
- https://learn.microsoft.com/azure/cosmos-db/database-transactions-optimistic-concurrency
- https://learn.microsoft.com/azure/cosmos-db/faq
- https://learn.microsoft.com/azure/cosmos-db/conceptual-resilient-sdk-applications


## 1.3.1
<!-- staged:1-3-1 -->
# 1.3.1 research notes
- Model from workload: rank reads/writes; treat entities as self-contained JSON items; denormalized models favor reads, normalized favor writes.
- Multiple entity types can share a container + partition key; type discriminator property.
- Max item size 2 MB; transactions scoped to a logical partition.
- No foreign keys/constraints; links between items are "weak".
- https://learn.microsoft.com/azure/cosmos-db/modeling-data
- https://learn.microsoft.com/en-us/azure/cosmos-db/concepts-limits
- https://learn.microsoft.com/azure/cosmos-db/partitioning


## 1.3.2
<!-- staged:1-3-2 -->
# 1.3.2 research notes
- Choose key with high cardinality, even storage and request spread, present in frequent query filters; immutable after creation.
- Logical partition 20 GB; physical partition up to 10,000 RU/s and 50 GB.
- Time-based keys funnel writes into one partition (IoT example: 10 physical partitions x 10K RU/s, month key caps at 10K).
- /id anti-pattern: great write spread, cross-partition for other filters.
- https://learn.microsoft.com/azure/cosmos-db/partitioning
- https://learn.microsoft.com/azure/cosmos-db/design-partitioning-iot
- https://learn.microsoft.com/en-us/azure/cosmos-db/concepts-limits


## 1.3.3
<!-- staged:1-3-3 -->
# 1.3.3 research notes
- Embed when: contained relationship, one-to-few, changes infrequently, not unbounded, queried together. Denormalized = better reads.
- Reference when: one-to-many, many-to-many, frequently changing, unbounded. Normalized = better writes, more round trips.
- No foreign keys; links are weak; integrity in app or triggers/sprocs.
- Hybrid: copy author name/thumbnail into books; update on change (change feed propagation).
- Comments example: separate items, postId as partition key.
- https://learn.microsoft.com/azure/cosmos-db/modeling-data


## 1.3.4
<!-- staged:1-3-4 -->
# 1.3.4 research notes
- Throughput distributed evenly across physical partitions (each up to 10,000 RU/s, 50 GB); logical partition maps to one physical partition.
- Hot key -> 429s despite unused aggregate RU/s; cross-partition queries fan out to all physical partitions.
- Automatic physical partition splits; logical partitions don't split (20 GB cap). Transactions scoped to a logical partition.
- Insights > Throughput > Normalized RU Consumption (%) By PartitionKeyRangeID to count/inspect physical partitions.
- https://learn.microsoft.com/azure/cosmos-db/partitioning
- https://learn.microsoft.com/azure/cosmos-db/scaling-provisioned-throughput-best-practices


## 1.3.5
<!-- staged:1-3-5 -->
# 1.3.5 HPK and multitenancy
- HPK: up to 3 levels, MultiHash v2, set only at creation (copy job to migrate); logical partition = full path (20 GB each); prefix can exceed 20 GB and 10k RU/s.
- Full key / leading prefix in WHERE -> routed; middle-only -> fan-out. Point ops need full key (PartitionKeyBuilder in .NET).
- End path with /id for unlimited prefix size, but loses multi-item transactions. Low first-level cardinality limits ingest.
- Multitenancy: partition-key-per-tenant (cheap, shared RU/s, logical isolation) vs account-per-tenant (CMK, regions, RU/s, RBAC, fleet pools); container/database-per-tenant not recommended (limits, metadata ops, shared CMK).
- https://learn.microsoft.com/azure/cosmos-db/hierarchical-partition-keys
- https://learn.microsoft.com/azure/cosmos-db/hierarchical-partition-keys-faq
- https://learn.microsoft.com/azure/cosmos-db/hierarchical-partition-keys-unlimited-scale
- https://learn.microsoft.com/azure/architecture/guide/multitenant/service/cosmos-db


## 1.3.6
<!-- staged:1-3-6 -->
# 1.3.6 Synthetic partition keys
- Techniques: concatenate properties; random suffix (best write spread, readers must query all suffixes); precalculated suffix from hash of a lookup property (writes spread + point reads).
- Opaque single value: no prefix routing (HPK provides that); buckets split transaction scope.
- Multitenancy guide: use synthetic keys or /id instead of HPK when per-tenant cardinality is low or when optimizing for writes.
- https://learn.microsoft.com/azure/cosmos-db/synthetic-partition-keys
- https://learn.microsoft.com/azure/architecture/guide/multitenant/service/cosmos-db


## 1.3.7
<!-- staged:1-3-7 -->
# 1.3.7 Partitioning anti-patterns
- Anti-patterns: low cardinality (status, country), date keys on write-heavy data, skewed tenant keys, keys absent from main query filters (fan-out), unbounded logical partitions (20 GB), constant key.
- Symptom: 429s while consumed RU/s < provisioned; Insights > Throughput > Normalized RU Consumption by PartitionKeyRangeID (one range ~100%, others low).
- CDBPartitionKeyRUConsumption diagnostic logs find top logical keys (Log Analytics cost). Normalized RU = max across ranges; 1-5% 429s can be healthy.
- Fix: new container + migration; short-term raise RU/s or redistribute throughput (preview), isolate big tenant.
- https://learn.microsoft.com/azure/cosmos-db/troubleshoot-request-rate-too-large
- https://learn.microsoft.com/azure/cosmos-db/monitor-normalized-request-units
- https://learn.microsoft.com/azure/cosmos-db/use-metrics
- https://learn.microsoft.com/azure/cosmos-db/how-to-redistribute-throughput-across-partitions


## 1.3.8
<!-- staged:1-3-8 -->
# 1.3.8 Workload cost estimation
- Capacity planner / Cost Estimator: inputs API, regions, multi-region writes, transactional + analytical storage, item size, op rates; advanced mode (signed in) tunes indexing/consistency; compares serverless vs provisioned, single vs multi-region.
- Autoscale RU/s billed with 1.5x factor (single write region); reservations consumption = RUs x 1.5 x regional ratio for autoscale; reservations in 100 RU/s units; RU/s billed per region.
- Monitor normalized RU: autoscale consistently at max -> manual may be cheaper.
- Serverless: per-RU billing, intermittent/low average-to-peak traffic.
- https://learn.microsoft.com/azure/cosmos-db/estimate-ru-with-capacity-planner
- https://learn.microsoft.com/azure/cosmos-db/plan-manage-costs
- https://learn.microsoft.com/azure/cosmos-db/reserved-capacity
- https://learn.microsoft.com/azure/cosmos-db/monitor-normalized-request-units


## 1.4.1
<!-- staged:1-4-1 -->
# 1.4.1 Implement change feed operations
- Change feed: on by default; latest version mode = inserts/updates only, latest state, no deletes, no retention limit; per-partition-key ordering; at-least-once.
- Consumers: Functions trigger, change feed processor (.NET/Java), pull model (.NET/Java/Python/JS), Spark connector.
- Start: now (default), beginning, point in time (~5 s precision), continuation; start options ignored after leases initialized.
- Patterns: materialized views, denormalization sync, event-driven integration, migrations.
- https://learn.microsoft.com/azure/cosmos-db/change-feed
- https://learn.microsoft.com/azure/cosmos-db/change-feed-modes
- https://learn.microsoft.com/azure/cosmos-db/change-feed-processor


## 1.4.2
<!-- staged:1-4-2 -->
# 1.4.2 Differentiate between change feed processor and pull mode models
- Processor: .NET v3/Java v4 only; lease container bookmark; automatic polling (WithPollInterval), checkpointing, load balancing across instances sharing processor name.
- Pull: .NET/Java/Python/JS; continuation token you persist; manual polling; 304 Not Modified when caught up; parallelize with FeedRange (GetFeedRangesAsync / read_feed_ranges); single partition key via FeedRange.FromPartitionKey.
- Tokens and leases are not convertible. Use pull for single PK, pace control, one-time reads.
- https://learn.microsoft.com/azure/cosmos-db/change-feed-pull-model
- https://learn.microsoft.com/azure/cosmos-db/change-feed-processor
- https://learn.microsoft.com/azure/cosmos-db/change-feed-modes


## 1.4.3
<!-- staged:1-4-3 -->
# 1.4.3 Configure lease containers
- Lease container: partition key /id; stores one lease per partition key range (owner instance + continuation); can be in another db/account; modest RU/s but avoid throttling.
- Same processor name (.NET) / lease prefix (Java, Functions) + same lease container = one deployment unit splitting work; unique instance names. Different names = independent consumers.
- Estimator: GetChangeFeedEstimatorBuilder(name, delegate, interval) push (default 5 s) or GetChangeFeedEstimator + GetCurrentStateIterator; same name + lease container; estimate only.
- Functions trigger: LeaseContainerName (default leases), CreateLeaseContainerIfNotExists (default false), LeasesContainerThroughput, LeaseContainerPrefix for multiple functions.
- https://learn.microsoft.com/azure/cosmos-db/change-feed-processor
- https://learn.microsoft.com/azure/cosmos-db/how-to-use-change-feed-estimator
- https://learn.microsoft.com/azure/cosmos-db/change-feed-functions


## 1.4.4
<!-- staged:1-4-4 -->
## 1.4.4 Change feed modes
- Latest version: default, creates/updates only, newest image, no retention limit, start from beginning/time/now/checkpoint; all APIs except Table & PostgreSQL.
- All versions and deletes: NoSQL only, requires continuous backup, includes deletes + TTL deletes with metadata (operationType, lsn, crts, previousImageLSN, timeToLiveExpired); retention = backup window; start only now/checkpoint; Gateway mode always; no partition-merge accounts.
- SDK support: pull model .NET 3.60+/Java/Python/Node/Spark; CFP .NET/Java only; Functions trigger .NET isolated only (AVAD).
- Enable via Features page (~30 min) or enableAllVersionsAndDeletesChangeFeed property; not at account creation.
- Soft delete: deleted flag + ttl for latest version mode.
- https://learn.microsoft.com/en-us/azure/cosmos-db/change-feed-modes


## 1.4.5
<!-- staged:1-4-5 -->
## 1.4.5 Container copy jobs (preview)
- Use cases: change partition key/HPK, unique keys, throughput granularity, rename; same API only (NoSQL/Mongo/Cassandra).
- Offline: stop source writes first; uses latest version change feed. Online (NoSQL): continuous backup + AVAD + EnableOnlineContainerCopy capability (wait 30 min); extra 50–100% RU on replace/delete; call complete after stopping writes.
- Rate: dest throughput >= 2x source; default 2 x 4 vCPU/16 GB instances; jobs run consecutively; no SLA; partition merge unsupported.
- Item TTL copied, container TTL not copied.
- CLI: az cosmosdb copy create/show/list/pause/resume/cancel/complete (cosmosdb-preview ext).
- https://learn.microsoft.com/en-us/azure/cosmos-db/container-copy
- https://learn.microsoft.com/azure/cosmos-db/how-to-container-copy?pivots=api-nosql


## 1.5.1
<!-- staged:1-5-1 -->
## 1.5.1 Agent Kit — install and best-practice guidance
- Open-source Agent Skills collection (AzureCosmosDB/cosmosdb-agent-kit); skill cosmosdb-best-practices; loaded on demand.
- Areas: partition key, hot partitions, query optimization, data modeling, SDK usage, security/access, indexing, throughput/scaling, global distribution, tooling, monitoring, vector & full-text search, design patterns.
- Install: npx skills add AzureCosmosDB/cosmosdb-agent-kit (Node/npm); host-specific: Copilot CLI /plugin marketplace add + /plugin install cosmosdb@cosmosdb-agent-kit, Claude Code plugin, Gemini extension, APM, Codex. One method per host.
- Verify discovery in host skills view/logs; mentioning Cosmos DB isn't proof.
- No subscription needed; skills don't authenticate or grant data access; Learn MCP = docs only.
- https://learn.microsoft.com/en-us/azure/cosmos-db/gen-ai/agent-kit
- https://learn.microsoft.com/en-us/azure/cosmos-db/gen-ai/agent-kit/overview
- https://learn.microsoft.com/en-us/azure/cosmos-db/gen-ai/agent-kit/setup


## 1.5.2
<!-- staged:1-5-2 -->
## 1.5.2 Agent Kit for AI app development
- Usage recipes: partition key review, query optimization, SDK review; supply sanitized shapes, filters, write rates, growth, SDK version, diagnostics; ask for assumptions/missing info.
- Best use cases include vector/full-text/hybrid search, indexing for vector workloads, agentic workflow/change feed/materialized view patterns, auth/security.
- Limits: skill activation depends on host; no DB connection unless separately configured; recommendations don't prove execution or RU improvement.
- Validation checklist used in guide: client reuse + Entra ID, vector embedding policy matches model, diskANN vector index + exclude vector path, VectorDistance with TOP/ORDER BY + tenant filter, parameterized queries.
- https://learn.microsoft.com/en-us/azure/cosmos-db/gen-ai/agent-kit/usage
- https://learn.microsoft.com/en-us/azure/cosmos-db/gen-ai/agent-kit/overview
