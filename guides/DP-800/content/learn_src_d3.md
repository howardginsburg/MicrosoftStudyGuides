# DP-800 domain 3 research (incomplete)

Verified 2026-12-10 against public Microsoft Learn. This is a partial research pack,
not an authored study guide. The objective identifiers below correspond to the
March 12, 2026 blueprint. Missing objectives require further research.

Blueprint: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/dp-800

## 3.1.2 External models

- An external model object records an inference endpoint's location, authentication
  method, and purpose. Azure SQL Managed Instance support is limited to the
  Always-up-to-date update policy in the cited documentation.
- For a SQL Server 2025 managed identity deployment, the documented Azure Arc path
  requires enabling the host's primary managed identity and granting endpoint access.

Sources:
- https://learn.microsoft.com/sql/t-sql/statements/create-external-model-transact-sql?view=sql-server-ver17

## 3.1.5-3.1.6 Chunking and embedding generation

- `AI_GENERATE_CHUNKS` splits input text into fragments. Smaller pieces can fit a
  model's context window and support more focused retrieval.
- `AI_GENERATE_EMBEDDINGS` uses a previously configured model definition to
  generate vectors, which can be stored in a vector column alongside source data.

Sources:
- https://learn.microsoft.com/sql/sql-server/what-s-new-in-sql-server-2025?view=sql-server-ver17#language
- https://learn.microsoft.com/sql/t-sql/functions/ai-generate-embeddings-transact-sql?view=sql-server-ver17#examples

## 3.2.1, 3.2.5, 3.2.7 Exact and approximate search

- Exact nearest-neighbor search compares distances and selects the nearest results;
  it is exhaustive and can become expensive as the searched set grows.
- `VECTOR_SEARCH` is an approximate nearest-neighbor operator; its speed and
  recall should be measured against an exact baseline for the workload.
- Vector indexes and `VECTOR_SEARCH` are generally available in Azure SQL Database,
  SQL database in Fabric, and Azure SQL Managed Instance with the Always-up-to-date
  update policy. For SQL Server 2025 and Managed Instance with the SQL Server 2025
  update policy, these are preview features and require `PREVIEW_FEATURES`.
- For latest-version vector indexes, the documented syntax uses
  `SELECT TOP (N) WITH APPROXIMATE`, rather than the earlier `TOP_N` argument.
  Check the index version and applicable product documentation before implementing.

Sources:
- https://learn.microsoft.com/sql/sql-server/ai/vectors?view=sql-server-ver17#vector-search
- https://learn.microsoft.com/sql/t-sql/functions/vector-search-transact-sql?view=sql-server-ver17

## 3.2.8-3.2.9 Hybrid retrieval and rank fusion

- Hybrid retrieval combines lexical full-text and semantic vector rankings.
  Reciprocal rank fusion combines ranked result lists; it is not a direct sum of
  the two systems' raw relevance scores.
- SQL implementation details differ from other products' built-in RRF functions;
  consult the SQL-specific source before writing a query.

Sources:
- https://learn.microsoft.com/ef/core/providers/sql-server/vector-search#hybrid-search
- https://learn.microsoft.com/azure/search/hybrid-search-ranking#how-rrf-ranking-works

## Complete objective research map (2026-12-10)

The earlier notes are retained as a historical partial pack. The following entries
cover all 21 objectives in the supplied blueprint. Product availability and preview
status are version-dependent; examples assume the documented platform and permissions.

### o-3-1-1 Evaluate external models
- Compare input modalities, languages, input/output limits, quality, latency, cost,
  deployment region, and schema support on representative data. Structured output
  constrains response shape; it does not establish factual correctness.
Sources:
- https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/models
- https://learn.microsoft.com/en-us/azure/ai-services/openai/how-to/structured-outputs

### o-3-1-2 Create and manage external models
- `CREATE EXTERNAL MODEL` registers an embedding endpoint, API format, model name and
  optional credential; it doesn't deploy the model. Grant model EXECUTE separately.
Sources:
- https://learn.microsoft.com/en-us/sql/t-sql/statements/create-external-model-transact-sql

### o-3-1-3 Choose embedding maintenance
- SQL triggers run in the write transaction; Change Tracking records changed keys,
  whereas CDC records captured changes. SQL-triggered Functions poll Change Tracking;
  Logic Apps, CES, and Foundry-based pipelines are integration choices whose support
  and freshness depend on the target service. Handle deletes, retries and retention.
Sources:
- https://learn.microsoft.com/en-us/sql/relational-databases/track-changes/about-change-tracking-sql-server
- https://learn.microsoft.com/en-us/azure/azure-sql/database/change-data-capture-overview
- https://learn.microsoft.com/en-us/azure/azure-functions/functions-bindings-azure-sql-trigger
- https://learn.microsoft.com/en-us/azure/connectors/connectors-create-api-sqlazure

### o-3-1-4 Select embedding columns
- Embed useful descriptive text in a consistent representation; use identifiers,
  access-control attributes and exact-match fields as relational filters when suitable.
  Minimize sensitive data sent to external endpoints.
Sources:
- https://learn.microsoft.com/en-us/azure/azure-sql/database/ai-artificial-intelligence-intelligent-applications
- https://learn.microsoft.com/en-us/azure/search/retrieval-augmented-generation-overview

### o-3-1-5 Design chunks
- `AI_GENERATE_CHUNKS` requires compatibility level 170. FIXED size is in characters;
  OVERLAP is an integer percentage between 0 and 50. Preserve source identifiers,
  sequence and offset. Content-aware chunking is an alternative outside this function.
Sources:
- https://learn.microsoft.com/en-us/sql/t-sql/functions/ai-generate-chunks-transact-sql
- https://learn.microsoft.com/en-us/azure/search/vector-search-how-to-chunk-documents

### o-3-1-6 Generate embeddings
- `AI_GENERATE_EMBEDDINGS(text USE MODEL model)` invokes an existing external embedding
  model. Use compatible models and dimensions for source and query vectors.
Sources:
- https://learn.microsoft.com/en-us/sql/t-sql/functions/ai-generate-embeddings-transact-sql
- https://learn.microsoft.com/en-us/azure/search/vector-search-how-to-query

### o-3-2-1 Choose search
- Full-text uses linguistic terms; vector search compares embeddings; hybrid combines
  both ranked candidate lists to address vocabulary and meaning together.
Sources:
- https://learn.microsoft.com/en-us/sql/relational-databases/search/full-text-search
- https://learn.microsoft.com/en-us/azure/search/retrieval-augmented-generation-overview

### o-3-2-2 Full-text search
- A full-text index needs a single unique, non-null key. `CONTAINS` is a predicate;
  `CONTAINSTABLE` returns keys and relevance ranks.
Sources:
- https://learn.microsoft.com/en-us/sql/relational-databases/search/full-text-search
- https://learn.microsoft.com/en-us/sql/relational-databases/search/query-with-full-text-search

### o-3-2-3 Vector design
- `VECTOR(n)` defaults to float32. Float32 permits 1,998 dimensions and float16
  permits 3,996; base-type availability depends on platform. Plan for storage,
  compatible model output, index resources, and precision/recall.
Sources:
- https://learn.microsoft.com/en-us/sql/t-sql/data-types/vector-data-type
- https://learn.microsoft.com/en-us/sql/t-sql/statements/create-vector-index-transact-sql

### o-3-2-4 Vector functions
- `VECTOR_NORMALIZE` takes a norm, `VECTORPROPERTY` reports dimensions or base type,
  `VECTOR_DISTANCE` calculates exact distance, and `VECTOR_SEARCH` can use ANN indexes.
Sources:
- https://learn.microsoft.com/en-us/sql/t-sql/functions/vector-normalize-transact-sql
- https://learn.microsoft.com/en-us/sql/t-sql/functions/vectorproperty-transact-sql
- https://learn.microsoft.com/en-us/sql/t-sql/functions/vector-distance-transact-sql
- https://learn.microsoft.com/en-us/sql/t-sql/functions/vector-search-transact-sql

### o-3-2-5 Choose ANN or ENN
- ENN computes distances over qualifying vectors; ANN trades exactness for speed.
  Recall at k compares ANN results to exact neighbors using the same inputs and filter.
Sources:
- https://learn.microsoft.com/en-us/sql/sql-server/ai/vectors

### o-3-2-6 Index types and metrics
- SQL vector indexes use DiskANN; supported metrics are cosine, euclidean, and negative
  dot. Azure AI Search HNSW is a different product implementation. Query metric and
  index metric must match for index eligibility.
Sources:
- https://learn.microsoft.com/en-us/sql/t-sql/statements/create-vector-index-transact-sql
- https://learn.microsoft.com/en-us/azure/search/vector-search-ranking

### o-3-2-7 Implement vector search
- Current SQL vector-index syntax uses `TOP (N) WITH APPROXIMATE`, `VECTOR_SEARCH`,
  and ascending distance. Older indexes use `TOP_N`; availability varies by version.
Sources:
- https://learn.microsoft.com/en-us/sql/t-sql/functions/vector-search-transact-sql

### o-3-2-8 Implement hybrid search
- Retrieve lexical and vector candidate lists, retain stable document keys and ranks,
  apply authorization to both, then merge and rerank. Raw scores are on different scales.
Sources:
- https://learn.microsoft.com/en-us/sql/relational-databases/search/query-with-full-text-search
- https://learn.microsoft.com/en-us/azure/search/hybrid-search-ranking

### o-3-2-9 Implement RRF
- Sum `1/(k + rank)` for each list containing a document; absent documents contribute
  zero. The RRF constant is separate from the nearest-neighbor result count.
Sources:
- https://learn.microsoft.com/en-us/azure/search/hybrid-search-ranking

### o-3-2-10 Evaluate search performance
- Compare recall against exact nearest neighbors and relevance against labeled queries;
  measure latency, throughput, resource use and retrieval freshness under realistic filters.
Sources:
- https://learn.microsoft.com/en-us/sql/sql-server/ai/vectors
- https://learn.microsoft.com/en-us/azure/search/vector-search-ranking

### o-3-3-1 Identify RAG use cases
- Retrieve current, authorized domain content and provide it as context at inference;
  RAG is not model training and doesn't guarantee truth or authorization by itself.
Sources:
- https://learn.microsoft.com/en-us/azure/search/retrieval-augmented-generation-overview

### o-3-3-2 Create prompts for REST invocation
- Construct a model-specific JSON request with instructions, question and retrieved
  context; invoke a trusted HTTPS endpoint with appropriate scoped credentials.
Sources:
- https://learn.microsoft.com/en-us/sql/relational-databases/system-stored-procedures/sp-invoke-external-rest-endpoint-transact-sql
- https://learn.microsoft.com/en-us/azure/azure-sql/database/ai-artificial-intelligence-intelligent-applications

### o-3-3-3 Convert relational results to JSON
- `FOR JSON PATH` emits a JSON array, supports nested aliases, escapes values and omits
  null properties by default. `JSON_QUERY` preserves nested JSON as JSON.
Sources:
- https://learn.microsoft.com/en-us/sql/relational-databases/json/format-query-results-as-json-with-for-json-sql-server
- https://learn.microsoft.com/en-us/sql/relational-databases/json/json-data-sql-server

### o-3-3-4 Send results to the model
- `sp_invoke_external_rest_endpoint` takes URL, payload, method, credential and output
  response. Return code 0 indicates HTTP 2xx; non-2xx returns the HTTP code; transport
  failure raises an exception. Authenticate, limit data and handle throttling.
Sources:
- https://learn.microsoft.com/en-us/sql/relational-databases/system-stored-procedures/sp-invoke-external-rest-endpoint-transact-sql

### o-3-3-5 Extract model responses
- Inspect the HTTP result and service-specific JSON schema; JSON_VALUE extracts a
  scalar, JSON_QUERY an object or array and OPENJSON shreds arrays. Validate refusals,
  missing fields and incomplete responses before downstream use.
- JSON_VALUE without RETURNING is limited to 4,000 characters; OPENJSON with an
  nvarchar(max) schema handles a longer response from the text-based REST envelope.
Sources:
- https://learn.microsoft.com/en-us/sql/relational-databases/system-stored-procedures/sp-invoke-external-rest-endpoint-transact-sql
- https://learn.microsoft.com/en-us/sql/relational-databases/json/json-data-sql-server
- https://learn.microsoft.com/en-us/sql/t-sql/functions/json-value-transact-sql
- https://learn.microsoft.com/en-us/sql/t-sql/functions/openjson-transact-sql

## 3.1.1
<!-- staged:3-1-1 -->
# 3.1.1 Evaluate external models
- External models in SQL: MODEL_TYPE accepts EMBEDDINGS only; API_FORMAT Azure OpenAI / OpenAI / Ollama / ONNX Runtime (local, SQL Server 2025 Windows, preview).
- PARAMETERS can pass {"dimensions": n} to text-embedding-3 models; vector(n) must match.
- Chat completions are called through sp_invoke_external_rest_endpoint; parse the response with JSON_VALUE('$.result.choices[0].message.content') and OPENJSON.
- Structured outputs: response_format json_schema + strict:true; JSON mode guarantees only valid JSON.
- Changing the model means re-embedding the corpus (different vector space).
URLs:
- https://learn.microsoft.com/en-us/sql/t-sql/statements/create-external-model-transact-sql
- https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/models
- https://learn.microsoft.com/en-us/azure/ai-services/openai/how-to/structured-outputs


## 3.1.2
<!-- staged:3-1-2 -->
# 3.1.2 Create and manage external models
- CREATE EXTERNAL MODEL: LOCATION (HTTPS/TLS), API_FORMAT (Azure OpenAI/OpenAI/Ollama/ONNX Runtime), MODEL_TYPE=EMBEDDINGS only, MODEL, CREDENTIAL, PARAMETERS (dimensions, sql_rest_options.retry_count 0-10), LOCAL_RUNTIME_PATH, AUTHORIZATION owner.
- Permissions: CREATE EXTERNAL MODEL / ALTER ANY EXTERNAL MODEL to manage; EXECUTE ON EXTERNAL MODEL::x to use.
- Credential name = URL; same scheme+host, no query string, same or more generic path. Managed Identity vs HTTPEndpointHeaders (api-key / Bearer).
- SQL Server 2025 MI: Arc + primary managed identity + sp_configure 'allow server scoped db credentials'; RBAC role on Azure OpenAI.
- MI (Managed Instance) needs Always-up-to-date policy. SCHEMABINDING views block DROP. sys.external_models catalog view.
- sp_invoke_external_rest_endpoint disabled by default in SQL Server 2025/MI: 'external rest endpoint enabled'; needs EXECUTE ANY EXTERNAL ENDPOINT.
URLs:
- https://learn.microsoft.com/en-us/sql/t-sql/statements/create-external-model-transact-sql
- https://learn.microsoft.com/sql/t-sql/statements/alter-external-model-transact-sql?view=sql-server-ver17
- https://learn.microsoft.com/sql/relational-databases/system-catalog-views/sys-external-models-transact-sql?view=sql-server-ver17
- https://learn.microsoft.com/sql/relational-databases/system-stored-procedures/sp-invoke-external-rest-endpoint-transact-sql?view=sql-server-ver17


## 3.1.3
<!-- staged:3-1-3 -->
# 3.1.3 Choose an embedding maintenance method
- Trigger = synchronous, in the write transaction; model latency or failure affects writes. Prefer a lightweight enqueue/dirty-flag trigger.
- CT = changed keys + operation, retention window, CHANGETABLE(CHANGES ...), checkpoint version. Azure Functions SQL trigger binding polls CT (DB + table enabled), batches, can coalesce updates, uses lease tables.
- CDC = log-based, before/after images, history.
- CES (preview): SQL Server 2025 + Azure SQL DB push changes to Event Hubs / Fabric Eventstream; no initial snapshot; full recovery model on SQL Server; db_owner/CONTROL DATABASE; AMQP deprecated Aug 15, 2026 (use Kafka).
- Logic Apps SQL connector polling triggers; Foundry hosts models and external pipelines.
URLs:
- https://learn.microsoft.com/sql/relational-databases/track-changes/change-event-streaming/configure?view=sql-server-ver17
- https://learn.microsoft.com/en-us/azure/azure-functions/functions-bindings-azure-sql-trigger
- https://learn.microsoft.com/en-us/sql/relational-databases/track-changes/about-change-tracking-sql-server
- https://learn.microsoft.com/en-us/azure/azure-sql/database/change-data-capture-overview


## 3.1.4
<!-- staged:3-1-4 -->
# 3.1.4 Identify which columns to include in embeddings
- Embed semantic natural-language columns (title, description, category name, tags); keep IDs, numbers, dates, flags, tenant keys as relational filters (hybrid WHERE + ORDER BY VECTOR_DISTANCE).
- Concatenate with labels and a consistent template; resolve lookup IDs to names; CONCAT/CONCAT_WS are NULL-safe.
- Exclude PII/secrets before sending to the endpoint; embeddings don't enforce authorization.
- Respect input token limits (text-embedding-3: 8,192 tokens); chunk long text. Re-embed only when embedded columns change.
URLs:
- https://learn.microsoft.com/en-us/azure/azure-sql/database/ai-artificial-intelligence-intelligent-applications
- https://learn.microsoft.com/en-us/azure/search/retrieval-augmented-generation-overview
- https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/models


## 3.1.5
<!-- staged:3-1-5 -->
## 3.1.5 Chunking
- AI_GENERATE_CHUNKS: TVF, SQL Server 2025 / Azure SQL DB / SQL MI (SQL Server 2025 or Always-up-to-date policy) / Fabric SQL database; compat level >= 170.
- CHUNK_TYPE = FIXED only (literal); CHUNK_SIZE = characters, required, not NULL/0/negative.
- OVERLAP = whole-number percent 0-50 of CHUNK_SIZE, default 0.
- ENABLE_CHUNK_SET_ID = 1 returns chunk_set_id; outputs chunk, chunk_order, chunk_offset, chunk_length.
- Used with CROSS APPLY; can be combined with AI_GENERATE_EMBEDDINGS in INSERT...SELECT.
- https://learn.microsoft.com/en-us/sql/t-sql/functions/ai-generate-chunks-transact-sql
- https://learn.microsoft.com/en-us/azure/search/vector-search-how-to-chunk-documents


## 3.1.6
<!-- staged:3-1-6 -->
## 3.1.6 Generate embeddings
- AI_GENERATE_EMBEDDINGS(source USE MODEL name [PARAMETERS json]); model = external model of type EMBEDDINGS (CREATE EXTERNAL MODEL).
- Applies to SQL Server 2025, Azure SQL DB, SQL MI (Always-up-to-date), Fabric SQL database.
- Returns JSON float array; assignable to vector(n) column (UPDATE example in docs).
- SQL Server: sp_configure 'external rest endpoint enabled', 1; on by default in Azure SQL DB and Fabric.
- PARAMETERS can override e.g. dimensions at runtime. XEvents: ai_generate_embeddings_summary, external_rest_endpoint_summary.
- https://learn.microsoft.com/en-us/sql/t-sql/functions/ai-generate-embeddings-transact-sql
- https://learn.microsoft.com/en-us/sql/t-sql/statements/create-external-model-transact-sql


## 3.2.1
<!-- staged:3-2-1 -->
## 3.2.1 Choose search type
- Full-text: lexical, word breakers/stemming, CONTAINS/FREETEXT; codes/IDs/phrases/Boolean; no model cost.
- Vector: embeddings + VECTOR_DISTANCE/VECTOR_SEARCH; paraphrase, multilingual with multilingual model; embedding cost, always returns neighbors.
- Hybrid: run both, fuse with RRF score 1/(k+rank), k ~ 60; fuses by position since score scales differ.
- https://learn.microsoft.com/en-us/sql/relational-databases/search/full-text-search
- https://learn.microsoft.com/azure/search/hybrid-search-overview
- https://learn.microsoft.com/en-us/azure/search/retrieval-augmented-generation-overview


## 3.2.2
<!-- staged:3-2-2 -->
## 3.2.2 Full-text search
- Catalog + one FT index per table; KEY INDEX unique single-column non-null; CHANGE_TRACKING AUTO/MANUAL/OFF.
- CONTAINS (phrase, "prefix*", NEAR, Boolean, FORMSOF) vs FREETEXT (natural language, inflections/thesaurus).
- CONTAINSTABLE/FREETEXTTABLE return KEY, RANK; optional top_n_by_rank.
- Fabric limitations page: Azure SQL DB FTS yes (no 3rd-party filters/word breakers); Fabric SQL DB FTS preview, same restriction.
- https://learn.microsoft.com/en-us/sql/relational-databases/search/full-text-search
- https://learn.microsoft.com/en-us/sql/relational-databases/search/query-with-full-text-search
- https://learn.microsoft.com/fabric/database/sql/limitations#features-of-azure-sql-database-and-fabric-sql-database


## 3.2.3
<!-- staged:3-2-3 -->
## 3.2.3 Vector data design
- vector(n[, float16]); default float32 4 bytes/element; max dims float32 1,998, float16 3,996; all compat levels.
- float16 GA in Azure SQL DB / MI / Fabric; preview in SQL Server 2025 (PREVIEW_FEATURES = ON).
- Limits: only NULL/NOT NULL constraints; no PK/FK/UNIQUE/DEFAULT/CHECK; no memory-optimized; no B-tree/columnstore key (include column OK).
- CREATE VECTOR INDEX ... METRIC cosine/euclidean/dot, TYPE DiskANN only; GA Azure SQL DB/Fabric/MI always-up-to-date; preview SQL Server 2025 & MI 2025 policy.
- Index: >=100 non-NULL rows (Msg 42266); no partitioning; not replicated; TRUNCATE blocked; latest version full DML + iterative filtering; older versions read-only (PK clustered int requirement listed under earlier-version limitations).
- https://learn.microsoft.com/en-us/sql/t-sql/data-types/vector-data-type
- https://learn.microsoft.com/en-us/sql/t-sql/statements/create-vector-index-transact-sql


## 3.2.4
<!-- staged:3-2-4 -->
# 3.2.4 research notes
- vector(n) type; VECTORPROPERTY 'Dimensions' -> int, 'BaseType' -> sysname.
- VECTOR_NORMALIZE(v, norm1|norm2|norminf) -> unit vector; VECTOR_NORM -> float; invalid norm errors; NULL -> NULL. Azure OpenAI vectors already normalized.
- VECTOR_DISTANCE metrics cosine/euclidean/dot (dot = negative dot product); exact, no index; lower = closer.
- VECTOR_SEARCH: TVF, returns table cols + distance; ANN via matching index; GA Azure SQL DB/Fabric/MI AUTD, preview in SQL Server 2025 + MI SQL2025 policy (PREVIEW_FEATURES).
- https://learn.microsoft.com/en-us/sql/t-sql/functions/vector-normalize-transact-sql
- https://learn.microsoft.com/en-us/sql/t-sql/functions/vector-norm-transact-sql
- https://learn.microsoft.com/en-us/sql/t-sql/functions/vectorproperty-transact-sql
- https://learn.microsoft.com/en-us/sql/t-sql/functions/vector-distance-transact-sql
- https://learn.microsoft.com/en-us/sql/t-sql/functions/vector-search-transact-sql


## 3.2.5
<!-- staged:3-2-5 -->
# 3.2.5 research notes
- ENN/kNN = exhaustive distance to all vectors, perfect recall, CPU heavy; VECTOR_DISTANCE + TOP/ORDER BY.
- Guidance: exact search when fewer than ~50,000 vectors to search; table can have more if filters reduce candidates.
- ANN = DiskANN graph, recall < 1, vastly better perf; recall = share of exact neighbors found.
- VECTOR_SEARCH with plain TOP + ORDER BY distance (no WITH APPROXIMATE) runs as exact kNN; no matching index -> warning + kNN.
- Vector index GA Azure SQL DB / Fabric / MI AUTD; preview SQL Server 2025 + MI SQL2025 policy (PREVIEW_FEATURES).
- https://learn.microsoft.com/en-us/sql/sql-server/ai/vectors
- https://learn.microsoft.com/en-us/sql/t-sql/functions/vector-search-transact-sql


## 3.2.6
<!-- staged:3-2-6 -->
# 3.2.6 research notes
- CREATE VECTOR INDEX ... WITH (METRIC cosine|dot|euclidean, TYPE='DiskANN' only/default, MAXDOP). Base table, vector column.
- Latest version (Version=3 in sys.vector_indexes.build_parameters): Azure SQL DB, Fabric SQL DB, MI AUTD (GA). Full DML, iterative filtering, optimizer kNN vs index, quantization. Needs >=100 non-NULL rows.
- Preview in SQL Server 2025 / MI SQL2025 policy (PREVIEW_FEATURES). Earlier versions: read-only table (ALLOW_STALE_VECTOR_INDEX to allow DML), post-filter only, TOP_N, int clustered PK required. Upgrade = drop + recreate.
- All: no partitioning, no TRUNCATE, not replicated, no DACPAC.
- Query uses index only if metric + column match; else warning + kNN.
- https://learn.microsoft.com/en-us/sql/t-sql/statements/create-vector-index-transact-sql
- https://learn.microsoft.com/en-us/sql/sql-server/ai/vectors


## 3.2.7
<!-- staged:3-2-7 -->
# 3.2.7 research notes
- Embed query: DECLARE @qv vector(1536) = AI_GENERATE_EMBEDDINGS(N'...' USE MODEL name).
- VECTOR_SEARCH(TABLE = t AS a, COLUMN, SIMILAR_TO (vector var/col), METRIC) returns table cols + distance; reference cols via TABLE alias.
- Latest index: SELECT TOP (N) WITH APPROXIMATE, ORDER BY distance ASC only; iterative filtering; multi-col sort via subquery. TOP_N -> Msg 42274.
- Earlier index (SQL Server 2025 preview): TOP_N, post-filtering -> oversample.
- Plain TOP + ORDER BY distance = exact kNN; no TOP = full scan. Base table only; not in view body.
- https://learn.microsoft.com/en-us/sql/t-sql/functions/vector-search-transact-sql
- https://learn.microsoft.com/en-us/sql/sql-server/ai/vectors
- https://learn.microsoft.com/en-us/sql/t-sql/statements/create-vector-index-transact-sql


## 3.2.8
<!-- staged:3-2-8 -->
- Hybrid search in SQL is hand-built T-SQL: CONTAINSTABLE/FREETEXTTABLE (KEY, RANK 0-1000, optional top_n_by_rank) + VECTOR_DISTANCE / VECTOR_SEARCH branch.
- Merge via CTEs + FULL OUTER JOIN on key, COALESCE keys; normalize (rank/max, 1 - cosine distance) or use RRF.
- Raw BM25/full-text scores and cosine scores are on incompatible scales (Azure HorizonDB / AI Search hybrid docs).
- Apply filters in each branch.
https://learn.microsoft.com/en-us/sql/relational-databases/search/query-with-full-text-search
https://learn.microsoft.com/sql/sql-server/ai/vectors?view=sql-server-ver17
https://learn.microsoft.com/azure/search/hybrid-search-ranking


## 3.2.9
<!-- staged:3-2-9 -->
- RRF: sum over lists of 1/(k+rank); docs absent from a list add 0; Azure AI Search uses k=60 and supports weighted vector queries.
- Rank-based fusion avoids incompatible score scales (BM25/full-text RANK vs cosine distance).
- T-SQL: ROW_NUMBER per branch with deterministic tiebreak, FULL OUTER JOIN or UNION ALL + GROUP BY, use 1.0 to avoid integer division.
- Cosmos DB exposes a built-in RRF function; SQL Database Engine requires hand-written T-SQL.
https://learn.microsoft.com/azure/search/hybrid-search-ranking
https://learn.microsoft.com/cosmos-db/hybrid-search


## 3.2.10
<!-- staged:3-2-10 -->
- Exact kNN = VECTOR_DISTANCE + ORDER BY (full scan, 100% recall); ANN = VECTOR_SEARCH over DiskANN index.
- Latest index: SELECT TOP (N) WITH APPROXIMATE, iterative filtering in WHERE; TOP_N deprecated (earlier versions, post-filtering), errors Msg 42274 with latest.
- ANN index used only if index exists on same column with same metric; distance ordered ASC only.
- GA in Azure SQL DB / Fabric SQL / MI Always-up-to-date; preview in SQL Server 2025 (PREVIEW_FEATURES).
- Recall@k vs exact baseline; Query Store, STATISTICS TIME/IO, latency under concurrency, index build time/size.
https://learn.microsoft.com/sql/t-sql/functions/vector-search-transact-sql?view=sql-server-ver17
https://learn.microsoft.com/sql/sql-server/ai/vectors?view=sql-server-ver17
https://learn.microsoft.com/sql/t-sql/statements/create-vector-index-transact-sql?view=sql-server-ver17


## 3.3.1
<!-- staged:3-3-1 -->
- RAG = retrieve relevant authorized content + supply to LLM at inference; no weight changes; good for private/current data and citations.
- Fine-tuning = change model behavior/format; point-in-time, costly. Plain SQL for exact structured answers.
- SQL engines store vectors with source rows; retrieval via vector/full-text/hybrid + relational filters; RLS trims per user; sp_invoke_external_rest_endpoint calls the model.
- Limits: residual hallucination, stale embeddings, context window size, prompt injection in retrieved text.
https://learn.microsoft.com/azure/azure-sql/database/ai-artificial-intelligence-intelligent-applications?view=azuresql
https://learn.microsoft.com/training/modules/design-implement-rag-with-sql/
https://learn.microsoft.com/azure/search/retrieval-augmented-generation-overview


## 3.3.2
<!-- staged:3-3-2 -->
# 3.3.2 sp_invoke_external_rest_endpoint prompt
- Params: @url (https), @method default POST, @headers JSON, @payload, @credential, @timeout default 30s (1-230), @retry_count 0-10, @response OUTPUT.
- Disabled by default on SQL Server 2025 and MI (SQL Server 2025 / Always-up-to-date policy): sp_configure 'external rest endpoint enabled', 1; RECONFIGURE (ALTER SETTINGS). On by default in Azure SQL DB and Fabric SQL database.
- Permission: EXECUTE ANY EXTERNAL ENDPOINT.
- Managed identity credential: IDENTITY='Managed Identity', SECRET='{"resourceid":"..."}'; credential name = URL prefix; user-assigned primary identity preferred over system-assigned.
- Allowed endpoints list applies to Azure SQL DB and MI only (includes *.openai.azure.com, *.cognitiveservices.azure.com).
- https://learn.microsoft.com/en-us/sql/relational-databases/system-stored-procedures/sp-invoke-external-rest-endpoint-transact-sql
- https://learn.microsoft.com/en-us/azure/azure-sql/database/ai-artificial-intelligence-intelligent-applications


## 3.3.3
<!-- staged:3-3-3 -->
# 3.3.3 Structured data to JSON
- FOR JSON PATH (explicit aliases, dot nesting) vs AUTO (nesting from table structure); WITHOUT_ARRAY_WRAPPER for single object; INCLUDE_NULL_VALUES; ROOT.
- Empty result -> NULL. Escapes special chars automatically.
- JSON_QUERY to nest JSON text without escaping; JSON_OBJECT / JSON_ARRAY / JSON_ARRAYAGG constructors.
- STRING_AGG for compact text context. Keep payload small: needed columns, TOP n by relevance, LEFT() truncation.
- https://learn.microsoft.com/en-us/sql/relational-databases/json/format-query-results-as-json-with-for-json-sql-server
- https://learn.microsoft.com/en-us/sql/relational-databases/json/json-data-sql-server


## 3.3.4
<!-- staged:3-3-4 -->
# 3.3.4 Send results to language model
- Return 0 = HTTP 2xx; else the HTTP status code; no HTTP call possible = exception (use TRY/CATCH).
- @timeout seconds default 30, max 230. @retry_count 0-10 default 0; honors Retry-After, exponential backoff for specific codes, else 200 ms delay.
- Context embedded in messages; prompt tokens + max_tokens must fit context window (else 400). Content filter blocks also return 400.
- Log status, duration, usage.total_tokens to a table; avoid long transactions around the call.
- https://learn.microsoft.com/en-us/sql/relational-databases/system-stored-procedures/sp-invoke-external-rest-endpoint-transact-sql


## 3.3.5
<!-- staged:3-3-5 -->
# 3.3.5 Extract language model responses
- @response envelope: response.status.http.code/description, response.headers; result = service body (absent on 204).
- Chat answer: $.result.choices[0].message.content; finish_reason stop/length/content_filter; usage tokens at $.result.usage; errors at $.result.error.
- JSON_VALUE scalar (nvarchar(4000) default, lax NULL on overflow; strict raises); JSON_QUERY object/array; OPENJSON WITH typed columns, AS JSON for nested.
- Structured output: content is JSON string -> ISJSON check -> OPENJSON second pass.
- https://learn.microsoft.com/en-us/sql/relational-databases/system-stored-procedures/sp-invoke-external-rest-endpoint-transact-sql
- https://learn.microsoft.com/en-us/sql/t-sql/functions/openjson-transact-sql
- https://learn.microsoft.com/en-us/sql/t-sql/functions/json-value-transact-sql
