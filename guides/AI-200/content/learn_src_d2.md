# AI-200 domain 2 research notes

Research date: 2026-12-10. This pack covers each domain objective using public Microsoft Learn.

## 2.1.1 Connect to Azure Cosmos DB for NoSQL by using the SDK and run queries

- The Python SDK exposes `CosmosClient`, database and container clients, and
  `query_items`; iteration executes and retrieves query results. Explicitly
  enable cross-partition queries when necessary. Use parameters instead of
  building a query from untrusted input.
- An item ID and partition key enable an SDK point read, which is not the same
  operation as a query filtering on those values.

Sources:
- https://learn.microsoft.com/python/api/overview/azure/cosmos-readme?view=azure-python
- https://learn.microsoft.com/python/api/azure-cosmos/azure.cosmos.containerproxy?view=azure-python
- https://learn.microsoft.com/azure/cosmos-db/optimize-cost-reads-writes

## 2.1.2 Optimize query performance and Request Units (RUs) consumption by using indexing policies and consistency levels

- The default policy indexes properties automatically. Excluding paths that
  are not queried can reduce write RU and index storage, but removing a needed
  index can make queries less efficient.
- Strong and bounded-staleness reads consume approximately twice the RUs of
  the more relaxed levels. Choose a consistency level for the application's
  correctness requirements, not only its cost.
- Measure request charges and query/index metrics for representative data.
  Point reads are generally the most RU-efficient way to retrieve a known item.

Sources:
- https://learn.microsoft.com/azure/cosmos-db/request-units
- https://learn.microsoft.com/azure/cosmos-db/consistency-levels
- https://learn.microsoft.com/cosmos-db/sample-indexing-policies

## 2.1.3 Store and retrieve embeddings and execute vector similarity search for semantic retrieval

- A container vector policy defines the vector path, type, dimension and
  distance function; a compatible vector index supports efficient search.
  The quickstart contrasts DiskANN and quantized-flat indexes.
- Store embeddings with their source text and metadata; query with
  `VectorDistance`, optionally narrowing results using metadata.
- The vector policy and vector index in the cited quickstart are immutable;
  that sample recreates containers to change their configuration.
- `VectorDistance` can be used in an `ORDER BY` query; pass a query embedding
  as a parameter in SDK code.

Sources:
- https://learn.microsoft.com/training/modules/implement-vector-search-azure-cosmos-db/
- https://learn.microsoft.com/azure/cosmos-db/quickstart-create-vector-index-python
- https://learn.microsoft.com/azure/cosmos-db/quickstart-vector-store-python

## 2.1.4 Implement a change feed processor to detect and handle new or updated items

- The change feed processor distributes work using leases and provides
  at-least-once delivery. A handler can receive a change more than once, so
  side effects must tolerate retries.
- The processor library is available in the .NET v3 and Java v4 SDKs; Python
  and Node.js can use the pull model and manage their own checkpoints.
- One use is updating an index or embeddings when source records change;
  downstream replication via change feed is eventually consistent.

Sources:
- https://learn.microsoft.com/azure/cosmos-db/change-feed-processor
- https://learn.microsoft.com/azure/cosmos-db/change-feed-design-patterns
- https://learn.microsoft.com/training/modules/implement-vector-search-azure-cosmos-db/

## 2.2.1 Connect and query Azure Database for PostgreSQL by using SDKs

Use a PostgreSQL driver such as psycopg to connect to the flexible server and execute parameterized SQL with an authenticated database principal.

- Set the server, database, user, and TLS options; store credentials securely or use supported Microsoft Entra authentication.
- Use query parameters rather than string concatenation for values.
- Close or return connections to the pool and verify firewall or private network connectivity.

Sources:
- https://learn.microsoft.com/azure/postgresql/connectivity/connect-python

## 2.2.2 Model schemas and implement indexing strategies, including designing tables and choosing appropriate data types

Model source text, identifiers, metadata, and embeddings with types and constraints suited to the application's access patterns.

- Allowlist the extension named vector and create it in each database before using vector types.
- A vector(n) column enforces an embedding dimension; choose relational types and keys for metadata and identities.
- Use appropriate metadata indexes for selective filters and measure the resulting plans and write overhead.

Sources:
- https://learn.microsoft.com/azure/postgresql/extensions/how-to-use-pgvector

## 2.2.3 Implement indexing strategies, including optimizing query latency and reducing pgvector compute overhead

Approximate vector indexes trade some recall for lower search effort. Choose and test index type, operator class, and search settings against the workload.

- HNSW and IVFFlat are approximate search options; compare build cost, memory, latency, and recall on representative data.
- Match the index operator class to the distance operator used by the query.
- Use EXPLAIN to verify plan selection; tune search effort and assess recall rather than optimizing latency alone.

Sources:
- https://learn.microsoft.com/azure/postgresql/extensions/how-to-optimize-performance-pgvector

## 2.2.4 Configure compute, memory, and storage resources to support vector workloads

Vector ingestion, index building, and similarity search consume different amounts of CPU, memory, and storage. Size the server against measured workload phases.

- Plan memory for vector indexes and query execution, and storage for the table, index, and operational growth.
- Index construction can be resource-intensive; observe CPU, memory, I/O, and build duration under representative load.
- Tune server configuration within the chosen compute tier and remeasure latency, throughput, and recall after changes.

Sources:
- https://learn.microsoft.com/azure/postgresql/extensions/how-to-optimize-performance-pgvector

## 2.2.5 Run vector similarity search, including storing embeddings, semantic retrieval, and implementing retrieval-augmented generation (RAG) patterns by using metadata filter

Store document chunks and embeddings, filter candidate rows by metadata, and retrieve nearest vectors as grounded context for generation.

- Use compatible embeddings and dimensions for source chunks and user queries.
- pgvector uses <=> for cosine distance and <-> for Euclidean distance; ascending distance returns nearer vectors.
- Use metadata filters to restrict candidate documents and enforce authorization separately from semantic relevance.

Sources:
- https://learn.microsoft.com/azure/postgresql/extensions/how-to-use-pgvector
- https://learn.microsoft.com/azure/postgresql/extensions/how-to-optimize-performance-pgvector

## 2.2.6 Implement connection optimization to improve throughput and minimize latency

Connection pooling reuses database connections across requests, reducing the cost of repeatedly creating PostgreSQL sessions.

- The built-in PgBouncer feature uses port 6432; direct PostgreSQL connections typically use 5432.
- Pool mode affects when a server connection can be reused; test session-dependent behavior before adopting transaction pooling.
- Monitor waiting clients and pool saturation; size application and server pools rather than multiplying connections across replicas.

Sources:
- https://learn.microsoft.com/azure/postgresql/flexible-server/concepts-pgbouncer

## 2.3.1 Implement Azure Managed Redis data operations, including caching, expiration, and invalidation

Use a cache-aside pattern to check Redis first, obtain data from the source on a miss, and store a bounded-lifetime result.

- Configure secure client connections and authenticate; avoid hard-coded credentials.
- A TTL limits how long cached data can remain without a refresh, while explicit invalidation can remove stale entries after source updates.
- Partition and version cached results by tenant and model or prompt version where necessary to avoid inappropriate reuse.

Sources:
- https://learn.microsoft.com/azure/redis/tutorial-semantic-cache
- https://learn.microsoft.com/azure/redis/python-get-started

## 2.3.2 Implement vector indexing to enable similarity search

Azure Managed Redis uses RediSearch to index vector fields in hashes or JSON documents for similarity search.

- Plan module, tier, and clustering policy during provisioning; RediSearch cannot be added after instance creation.
- FLAT provides exact search; HNSW is approximate and can reduce latency for larger datasets at a recall and memory tradeoff.
- Match dimensions and distance metric to the embedding model; use metadata filters and tenant boundaries.

Sources:
- https://learn.microsoft.com/azure/redis/overview-vector-similarity
- https://learn.microsoft.com/azure/redis/tutorial-agent-memory
