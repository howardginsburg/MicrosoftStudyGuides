# DP-420 domain 3 — Microsoft Learn research notes


## 3.1.1
<!-- staged:3-1-1 -->
# 3.1.1 Full-text search — research notes
- Config = container full-text policy (defaultLanguage, fullTextPaths[path, language]) + fullTextIndexes in indexing policy; array paths via /x/[].
- Queries work without policy/index but don't use the index → higher RU/latency.
- Functions: FullTextContains / FullTextContainsAll / FullTextContainsAny (WHERE); FullTextScore (BM25) in ORDER BY RANK; projection only when same expression in ORDER BY RANK.
- Fuzzy: {"term":..., "distance": n}, max 2.
- Multi-language (de-DE, es-ES, fr-FR, it-IT, pt-PT, pt-BR) is early preview, enroll via Features; stopword removal English only.
- Faceting via GROUP BY / COUNT / COUNTIF.
- https://learn.microsoft.com/en-us/azure/cosmos-db/gen-ai/full-text-search


## 3.1.2
<!-- staged:3-1-2 -->
# 3.1.2 Vector data design — research notes
- Vector search enabled by default (no capability registration); not supported with shared throughput; can't be disabled once enabled on a container.
- vectorEmbeddings: path, dataType (float32/float16/int8/uint8), dimensions (default 1536), distanceFunction (cosine default, dotproduct, euclidean). One policy per path; no wildcards / vectors in arrays.
- Index types: flat (exact, max 505 dims), quantizedFlat (brute force over quantized, max 4096, ~≤50k scope), diskANN (ANN, max 4096, >50k scope). quantizedFlat/diskANN need ≥1,000 vectors else full scan.
- Exclude vector path from range index (excludedPaths "/vector1/*"). Optional quantizerType product (default)/spherical.
- Can't change vector policy/index settings in place: drop and re-add. float16 halves storage.
- https://learn.microsoft.com/en-us/azure/cosmos-db/nosql/vector-search
- https://learn.microsoft.com/en-us/azure/cosmos-db/gen-ai/vector-search-performance-tips


## 3.1.3
<!-- staged:3-1-3 -->
# 3.1.3 Sharded DiskANN — research notes
- Without vectorIndexShardKey: one DiskANN index per physical partition. With it: one DiskANN index per distinct value of the property (any property, incl. partition key); single path in an array.
- Benefits: lower latency/RU, improved recall, scalability, isolation; use cases multitenant and category-specific search. Query filters shard value in WHERE.
- Hierarchical PK + vector search: contact cosmossearch team to configure.
- Build params: quantizationByteSize (1–512, default dynamic; larger = better recall, higher RU/latency; diskANN+quantizedFlat); indexingSearchListSize (default 100, max 500; diskANN only; larger = better recall, slower build/ingest). quantizerType product default, spherical (public preview).
- Python SDK: vectorIndexShardKey applies to diskANN and quantizedFlat; vector indexes can't be edited by container replace.
- https://learn.microsoft.com/en-us/azure/cosmos-db/gen-ai/sharded-diskann
- https://learn.microsoft.com/en-us/azure/cosmos-db/gen-ai/vector-search-performance-tips
- https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-manage-indexing-policy


## 3.1.4
<!-- staged:3-1-4 -->
# 3.1.4 Vector search — research notes
- VectorDistance(v1, v2, bool_expr, obj_expr): bool true = brute force (default false uses index); options distanceFunction, dataType, searchListSizeMultiplier, quantizedVectorListMultiplier, filterPriority.
- Always use TOP N with ORDER BY VectorDistance; otherwise higher RU/latency.
- Embeddings generated client-side (Azure OpenAI embeddings); same model/dimensions as stored vectors.
- diskANN approximate; results can vary slightly between runs (replicas build indexes independently).
- https://learn.microsoft.com/en-us/cosmos-db/query/vectordistance
- https://learn.microsoft.com/en-us/azure/cosmos-db/nosql/vector-search


## 3.1.5
<!-- staged:3-1-5 -->
- Hybrid search = VectorDistance + FullTextScore (BM25) fused via RRF inside ORDER BY RANK.
- Prereqs: vector policy, full-text policy, vector index, full-text index; vector policy/index immutable after creation.
- Optional weights array as last RRF arg, e.g. [2, 1] = vector twice as important.
- Sample indexing policy excludes /vector/* from range index.
- https://learn.microsoft.com/en-us/azure/cosmos-db/gen-ai/hybrid-search
- https://learn.microsoft.com/en-us/azure/cosmos-db/gen-ai/full-text-search


## 3.1.6
<!-- staged:3-1-6 -->
- Index types: flat (exact, max 505 dims), quantizedFlat (<~50K vectors/scope, 4096 dims), diskANN (>50K, lowest RU/latency at scale, 4096 dims).
- dataType float32/float16 (0.5x)/int8 (0.25x); try float16 first.
- quantizationByteSize (1-512, dynamic default), indexingSearchListSize (default 100, 10-500), quantizerType product (default) / spherical (preview), vectorIndexShardKey = sharded DiskANN.
- Query-time: searchListSizeMultiplier, quantizedVectorListMultiplier, filterPriority (4th arg of VectorDistance); higher = better recall, more RU.
- Scope by partition key; cross-partition cost ~ per-partition RU x partitions hit. Bulk: .NET AllowBulkExecution; Python async client; Spark connector for backfills.
- Measure RequestCharge across pages; brute-force baseline via VectorDistance 3rd arg true.
- https://learn.microsoft.com/en-us/azure/cosmos-db/gen-ai/vector-search-performance-tips


## 3.1.7
<!-- staged:3-1-7 -->
- RAG: chunk -> embed (same model for docs and queries) -> store chunk items with vector policy -> retrieve TOP k (VectorDistance or RRF hybrid) with tenant filter -> grounded prompt -> LLM -> citations.
- Semantic cache: vector query over cached question embeddings; maintain size via TTL, max size, similarity threshold.
- Freshness: change feed (Functions trigger / CFP .NET+Java / pull model Python). Latest version mode excludes deletes and TTL expirations -> soft-delete flag or all versions and deletes mode.
- https://learn.microsoft.com/en-us/azure/cosmos-db/gen-ai/rag
- https://learn.microsoft.com/azure/cosmos-db/gen-ai/semantic-cache
- https://learn.microsoft.com/azure/cosmos-db/how-to-cache
- https://learn.microsoft.com/azure/cosmos-db/change-feed-design-patterns


## 3.2.1
<!-- staged:3-2-1 -->
- Agent memories doc: recommended model one document per turn (threadId, turnIndex, messages, optional turnEmbedding); alt model = turns array per thread.
- Partition key options: /threadId; HPK ["/tenantId","/threadId"] for multitenant (locality per thread, tenant governance, fewer cross-partition scans).
- Agent Framework: CosmosChatHistoryProvider (.NET) / CosmosHistoryProvider (Python) for transcripts; CosmosMemoryContextProvider (Python) for long-term memory (facts, episodic, summaries).
- TTL: container defaultTtl must be set for item ttl to apply; -1 = no expiry. ETag If-Match for concurrency.
- https://learn.microsoft.com/azure/cosmos-db/gen-ai/agentic-memories
- https://learn.microsoft.com/agent-framework/integrations/by-component/context-providers/azure-cosmos
- https://learn.microsoft.com/en-us/azure/cosmos-db/nosql/database-transactions-optimistic-concurrency


## 3.2.2
<!-- staged:3-2-2 -->
# 3.2.2 Implement conversation state
- Agent memories doc recommends one document per turn/exchange: threadId, turnIndex, role, content, timestamp (or _ts), optional embedding; thread-as-PK colocates turns; HPK ["/tenantId","/threadId"] for multitenant.
- Latest N: SELECT TOP @k ... WHERE c.threadId = @threadId ORDER BY c.timestamp DESC.
- Single-doc-per-thread alternative: one read but needs client-side sort and grows unbounded.
- Agent Framework: CosmosChatHistoryProvider (.NET) / CosmosHistoryProvider (Python, session_id as PK); HPK used when tenant+user IDs present; configure TTL/retention.
- Optimistic concurrency via _etag If-Match → 412.
URLs:
- https://learn.microsoft.com/azure/cosmos-db/gen-ai/agentic-memories
- https://learn.microsoft.com/agent-framework/integrations/by-component/context-providers/azure-cosmos
- https://learn.microsoft.com/en-us/azure/cosmos-db/nosql/database-transactions-optimistic-concurrency


## 3.2.3
<!-- staged:3-2-3 -->
# 3.2.3 Implement semantic memory
- Agent Framework: CosmosMemoryContextProvider (Python) extracts facts/procedures/episodes/summaries in background after each turn; top_k, min_confidence (0.0-1.0); stable user_id scopes memory across sessions.
- Agent Memory Toolkit (preview): memory types turn/summary/fact/user_summary; change feed + Durable Functions pipeline; reconcile facts detects duplicates/contradictions with soft-deleted superseded records.
- VectorDistance: ORDER BY VectorDistance with TOP; cosine returns similarity (higher = closer); optional filterPriority/searchListSizeMultiplier.
- Embedding must be top-level path in vector policy.
URLs:
- https://learn.microsoft.com/azure/cosmos-db/gen-ai/agent-memory-toolkit
- https://learn.microsoft.com/agent-framework/integrations/by-component/context-providers/azure-cosmos
- https://learn.microsoft.com/cosmos-db/query/vectordistance
- https://learn.microsoft.com/azure/cosmos-db/gen-ai/vector-search-overview


## 3.3.1
<!-- staged:3-3-1 -->
# 3.3.1 Choose between Azure Cosmos DB and Cosmos DB in Microsoft Fabric
- Fabric FAQ: same engine; Fabric SLA (not Cosmos DB SLA); single region with AZs; no multi-region replication/writes; Entra auth only (no keys); billed in Fabric CUs via capacity; needs Fabric/Power BI Premium/trial capacity; automatic OneLake mirroring without ETL.
- Fabric mirroring limitations: mirroring to OneLake always on, can't be stopped; nested JSON as strings in SQL endpoint.
- Mirroring Azure Cosmos DB: requires continuous backup; no RU consumption; replication compute free; Synapse Link deprecation announced (retire Mar 2029) — new workloads use mirroring.
- Not confirmed: exact default autoscale max RU/s for Fabric containers (omitted).
URLs:
- https://learn.microsoft.com/fabric/database/cosmos-db/faq
- https://learn.microsoft.com/en-us/fabric/database/cosmos-db/overview
- https://learn.microsoft.com/fabric/database/cosmos-db/mirroring-limitations
- https://learn.microsoft.com/fabric/mirroring/azure-cosmos-db-faq
- https://learn.microsoft.com/azure/cosmos-db/analytics-and-business-intelligence-overview


## 3.3.2
<!-- staged:3-3-2 -->
3.3.2 Fabric mirroring for Azure Cosmos DB
- Prereq: NoSQL API only; continuous backup 7-day (free) or 30-day; can't disable; multi-region write unsupported.
- Initial backfill from continuous backup, then live container reads; not change feed/analytical store.
- Near real time (minutes); no transactional RU impact; Data Explorer source reads cost RUs; egress if cross-region.
- Replication compute free; OneLake mirror storage free up to capacity-based limit; query compute charged.
- Monitor replication: status, rows replicated, last completed, errors.
https://learn.microsoft.com/fabric/mirroring/azure-cosmos-db
https://learn.microsoft.com/fabric/mirroring/azure-cosmos-db-faq
https://learn.microsoft.com/fabric/mirroring/azure-cosmos-db-limitations


## 3.3.3
<!-- staged:3-3-3 -->
3.3.3 Query mirrored nested JSON
- Nested objects/arrays land as JSON strings; shred with OPENJSON ... WITH; OUTER APPLY keeps parents w/o array, CROSS APPLY drops.
- Use varchar(n) not varchar(max) in WITH for performance; OPENJSON without WITH auto-infers key/value rows.
- SQL analytics endpoint read-only; views and cross-database three-part-name joins in same workspace.
- Spark: Lakehouse shortcut to mirrored tables; from_json + explode/explode_outer; no RU cost.
https://learn.microsoft.com/en-us/fabric/mirroring/azure-cosmos-db-how-to-query-nested
https://learn.microsoft.com/en-us/fabric/mirroring/azure-cosmos-db-lakehouse-notebooks
https://learn.microsoft.com/fabric/mirroring/azure-cosmos-db


## 3.3.4
<!-- staged:3-3-4 -->
3.3.4 Cosmos DB Spark OLTP connector in Fabric
- Format cosmos.oltp; connects to live endpoint, consumes RUs (vs mirror: no RUs). Reverse ETL use case.
- Fabric: custom environment with azure-cosmos-spark_3-5_2-12 JAR (Runtime 1.3 / Spark 3.5) attached to notebook.
- Options: accountEndpoint, database, container; auth ServicePrincipal (Entra) or accountKey (store in Key Vault).
- Write strategies ItemOverwrite (default upsert), ItemAppend, ItemDelete, ItemPatch (bulk off, patch columnConfigs, defaultOperationType Set).
- Throughput control: buckets (server-side, preferred) or global control group (metadata container /groupId + TTL; targetThroughputThreshold or targetThroughput for serverless).
- Not confirmed on Learn this session: exact Fabric-specific Entra token auth options of fabric-cosmos-spark-auth package.
https://learn.microsoft.com/azure/cosmos-db/tutorial-spark-connector
https://learn.microsoft.com/azure/cosmos-db/throughput-control-spark
https://learn.microsoft.com/fabric/mirroring/azure-cosmos-db-lakehouse-notebooks
https://learn.microsoft.com/fabric/database/cosmos-db/how-to-use-spark-notebooks
