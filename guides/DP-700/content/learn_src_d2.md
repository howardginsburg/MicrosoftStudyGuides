# DP-700 Domain 2 — Learn Source Pack

Ingest and transform data (30–35%). Clean-room research notes paraphrased from Microsoft Learn. All code snippets below are original and illustrative. Verify against the cited pages before publishing.

---

## o-2-1-1 Full and incremental data loads

- **Full load** re-copies the entire dataset every run; **incremental (delta) load** moves only new/changed rows after an initial full seed. Copy job's first run is always a full copy, then subsequent "subsequent loads" carry only changes.
- **Watermark-based incremental copy** tracks a monotonically increasing column (the high-water mark). Each run copies rows whose watermark value exceeds the highest value already copied. Supported watermark types: `ROWVERSION`, `datetime`, `date`, integer, and string-interpreted-as-datetime. Truly alphanumeric IDs can't be watermarks because they aren't reliably comparable.
- NULLs in the watermark column are included on the initial full load but **excluded** on later incremental runs (NULL can't satisfy `> lastWatermark`), so rows updated to NULL after the seed are silently missed.
- **CDC-based incremental copy** (when Change Data Capture is enabled on the source) replicates inserts, updates, **and deletes**, keeps the destination continuously in sync, and supports SCD Type 2 history. Choose watermark when CDC isn't available but a reliable incremental column exists (inserts/updates only).
- Copy job **manages incremental state (watermark/checkpoint) automatically** and resumes from the last successful run after failure. **Reset** clears that state (per job or per table) so the next run behaves like an initial run; Reset does not delete destination data, so appends can create duplicates.
- Classic **pipeline watermark pattern** (Data Warehouse → Lakehouse tutorial): (1) a watermark control table stores the last value; (2) two Lookup activities read old watermark and compute the new max; (3) a Copy activity pulls rows between old and new watermark; (4) a Stored Procedure activity writes the new watermark for next run.
- **Delta MERGE** performs change detection + upsert directly on lakehouse tables: match on a business key, `UPDATE` when matched, `INSERT` when not. `WHEN NOT MATCHED BY SOURCE THEN DELETE` handles hard deletes. Fabric enables **low shuffle merge** by default to skip re-shuffling unmodified rows.
- Only a single source row may match a target row in a MERGE, or the operation fails ambiguously — pre-deduplicate the source first.

```sql
-- Incremental window query used in a pipeline Copy activity (source = Warehouse)
SELECT *
FROM   dbo.orders
WHERE  LastModifytime >  '@{activity('LookupOldWatermark').output.firstRow.WatermarkValue}'
  AND  LastModifytime <= '@{activity('LookupNewWatermark').output.firstRow.NewWatermarkvalue}';
```

```python
# Delta MERGE upsert for incremental load into a lakehouse table
from delta.tables import DeltaTable

target = DeltaTable.forName(spark, "silver_orders")
(target.alias("t")
    .merge(updates_df.alias("s"), "t.order_id = s.order_id")
    .whenMatchedUpdateAll()
    .whenNotMatchedInsertAll()
    .execute())
```

Sources:
- https://learn.microsoft.com/fabric/data-factory/incremental-copy-job
- https://learn.microsoft.com/fabric/data-factory/what-is-copy-job
- https://learn.microsoft.com/fabric/data-factory/tutorial-incremental-copy-data-warehouse-lakehouse
- https://learn.microsoft.com/azure/data-factory/tutorial-incremental-copy-overview
- https://learn.microsoft.com/azure/databricks/delta/merge
- https://learn.microsoft.com/fabric/data-engineering/low-shuffle-merge

---

## o-2-1-2 Prepare data for a dimensional model

- A **star schema** has central fact tables (measures) surrounded by dimension tables (descriptive attributes). Facts join to dimensions on a **surrogate key** — a warehouse-generated, meaningless integer that is unique even when the natural/business key isn't (e.g., an employee ID reused across SCD versions).
- **SCD Type 1** overwrites the dimension row with the latest values (no history) — used for corrections and low-value attributes like email/phone. A non-incremental Power BI dimension refresh effectively yields Type 1.
- **SCD Type 2** versions members: on change, expire the current row (set `EndDate` and `IsCurrent = FALSE`) and insert a new row with a new surrogate key, new `StartDate`, and an open `EndDate` (NULL or `9999-12-31`). Requires surrogate key, effective start/end dates, and an active flag; a hash column over tracked attributes is a common change-detection helper.
- **SCD Type 3** tracks limited history with extra "previous value" columns; rarely used and awkward in semantic models — prefer Type 2.
- Never **truncate-and-reload** a dimension that has generated surrogate keys — it invalidates the surrogate keys already referenced by fact rows and can make historical Type 2 versions unrecoverable.
- **Inferred (late-arriving) dimension members**: a fact load may insert a placeholder dimension row (with an inferred-member flag) when the fact arrives before its dimension. When the real dimension detail arrives, treat it as a late-arriving update (fill attributes, clear the inferred flag) rather than a Type 2 change.
- Consider a **rapidly changing attribute** (changes very often, e.g., stock price) as a fact measure instead of a dimension attribute to avoid dimension bloat.
- **Staging** decouples ingest from transform: land raw source data in a staging area/table first, detect changes there, then load clean dimension/fact rows. Dataflow Gen2 supports query-level staging; the Fabric Warehouse dimensional-modeling guidance builds staging tables for updates before appending to the dimension.
- A Type 2 SCD pipeline (Dataflow Gen2 pattern) uses set operations: `Merge` the dimension against the source on a hash column with a **left-anti** join to isolate rows needing update/expiry, then `Append` new versioned rows.

```sql
-- SCD Type 2 in Fabric Warehouse: expire current, then insert new version
UPDATE dim.SalesRep
SET    EndDate = @ProcessDate, IsCurrent = 0
FROM   dim.SalesRep d
JOIN   stg.SalesRep s ON d.RepSourceID = s.RepSourceID
WHERE  d.IsCurrent = 1 AND d.Hash <> s.Hash;

INSERT INTO dim.SalesRep (RepSourceID, FirstName, LastName, Region, StartDate, EndDate, IsCurrent, Hash)
SELECT s.RepSourceID, s.FirstName, s.LastName, s.Region, @ProcessDate, '9999-12-31', 1, s.Hash
FROM   stg.SalesRep s
LEFT   JOIN dim.SalesRep d ON s.RepSourceID = d.RepSourceID AND d.IsCurrent = 1
WHERE  d.RepSourceID IS NULL OR d.Hash <> s.Hash;
```

Sources:
- https://learn.microsoft.com/power-bi/guidance/star-schema
- https://learn.microsoft.com/fabric/data-warehouse/dimensional-modeling-dimension-tables
- https://learn.microsoft.com/fabric/data-warehouse/dimensional-modeling-load-tables
- https://learn.microsoft.com/fabric/data-factory/slowly-changing-dimension-type-two
- https://learn.microsoft.com/fabric/iq/plan/powertable-concept-slowly-changing-dimensions

---

## o-2-1-3 Loading pattern for streaming data

- **Medallion for streaming** in Real-Time Intelligence (Bronze/Silver/Gold) can run entirely inside an Eventhouse KQL database without extra infrastructure, keeping the real-time aspect end-to-end.
- **Bronze** = raw landing: ingest via Eventstream or a raw Eventhouse table. Optionally output Eventstream to OneLake before any processing (for change capture / replay), or mirror a Bronze table to OneLake.
- **Silver** = validated/enriched/deduplicated. Two mechanisms: Eventstream **event processing** (filter, clean, aggregate) writing to a Silver table, or an Eventhouse **update policy** that transforms Bronze rows into Silver at ingestion time. **Materialized views** deduplicate and pre-aggregate for immediate query.
- **Gold** = enriched aggregates for BI. Serve Silver (high granularity) and Gold (aggregates) to Power BI, Real-Time Dashboards, or KQL querysets; act on any layer with Activator.
- **Lakehouse streaming pattern**: Spark Structured Streaming `readStream` → transform → `writeStream` to Delta (`format("delta")`, `outputMode("append")`, `toTable(...)`), with a durable `checkpointLocation` per query and a medallion of Delta tables (bronze → silver → gold).
- Streaming ingest choices land in **Lakehouse** (Delta, Spark/T-SQL consumption) or **Eventhouse** (KQL, sub-second time-series). Eventstream can fan the same stream to both.
- Design for **exactly-once** where possible: Structured Streaming + Delta sink gives fault-tolerant, exactly-once semantics via checkpoints; custom/`foreachBatch` sinks must be made idempotent.

Sources:
- https://learn.microsoft.com/fabric/real-time-intelligence/architecture-medallion
- https://learn.microsoft.com/fabric/data-engineering/lakehouse-streaming-data
- https://learn.microsoft.com/fabric/data-engineering/structured-streaming-best-practices
- https://learn.microsoft.com/fabric/real-time-intelligence/overview

---

## o-2-2-1 Choose an appropriate data store

- **Lakehouse** — Delta/Parquet on OneLake; write via **Spark** (PySpark, Spark SQL, Scala, R) and Python; read via Spark, T-SQL (SQL analytics endpoint), and KQL (Eventhouse endpoint). Best for large-scale data engineering, structured + semi-structured + **unstructured** data, and Spark/notebook workflows. Single-table transactions only.
- **Warehouse** — relational, **T-SQL** for both read and write, system-managed Delta in OneLake. Best for enterprise SQL analytics, structured/semi-structured, multi-table transactions, and BI with minimal tuning ("no-knobs"). No native Spark/Python write.
- **Eventhouse (KQL database)** — append-oriented time-series store; write and primary read via **KQL** (plus a T-SQL subset). Best for real-time telemetry/logs at millions of events/sec, sub-second selective lookups and large scans; low efficiency for updates/deletes.
- **SQL database in Fabric** — OLTP/operational store, T-SQL, optimized for selective lookups and transactional consistency; small–moderate volumes; auto-mirrors to OneLake.
- **Ingestion tool support** differs: Shortcuts work with Lakehouse/Eventhouse (⚠️ Warehouse); **Eventstreams** target Lakehouse/Eventhouse only; T-SQL commands ingest to SQL DB/Warehouse; KQL commands ingest to Eventhouse.
- **Warehouse vs Lakehouse** rule of thumb: Warehouse for enterprise T-SQL, no-setup performance, mostly structured; Lakehouse for heterogeneous/unstructured data with Spark as primary tool. Both share the same T-SQL engine for the SQL endpoint, and you can add the other later.
- Update/delete efficiency: High (SQL DB), Moderate (Warehouse, Lakehouse), **Low (Eventhouse)** — append-heavy workloads suit Eventhouse.
- Use **OneLake shortcuts** instead of a new store when the data already exists in an accessible location and you want a single source of truth (zero-copy).

Sources:
- https://learn.microsoft.com/azure/architecture/data-guide/technology-choices/fabric-analytical-data-stores
- https://learn.microsoft.com/fabric/fundamentals/store-data
- https://learn.microsoft.com/fabric/data-warehouse/data-warehousing
- https://learn.microsoft.com/fabric/fundamentals/decision-guide-data-store

---

## o-2-2-2 Choose between Dataflows Gen2, notebooks, KQL, and T-SQL for transformation

- **Dataflows Gen2 (Power Query / M)** — low/no-code, 150+ source connectors, 300+ transforms, visual UI; ideal for citizen/analyst-style ingest + transform + profiling with multiple destinations. Persona: data engineer/integrator/business analyst comfortable with Power Query.
- **Notebooks / Spark (PySpark, Spark SQL, Scala, R)** — full code, highest transformation extensibility, hundreds of libraries; best for complex/large-scale engineering, ML, and unstructured data. Persona: data engineer/data scientist writing code.
- **KQL** — best for transforming and analyzing streaming/time-series data inside Eventhouse; **update policies** (per-ingestion transforms) and **materialized views** (aggregations/dedup) run transforms in place.
- **T-SQL** — set-based transforms in Warehouse or lakehouse SQL endpoint (read-only on lakehouse); best for relational SQL users, joins, and stored-procedure-driven ELT.
- Match by skill + workload: no/low-code → Dataflow Gen2 or Eventstream; code → Spark; real-time → Eventstream/KQL; relational SQL → T-SQL/Warehouse.
- **Dataflow Gen2 performance features**: **Fast Copy** (parallel bulk EL for CSV/Parquet, up to ~13× vs Gen1), **staging** (ELT: land raw, then reference), **High-Scale Compute output** (scales staged→lakehouse), **Modern Evaluator** (non-foldable shaping), **Partitioned Compute** (parallel over partitioned datasets). Breaking query folding forfeits Fast Copy gains.

Sources:
- https://learn.microsoft.com/fabric/fundamentals/decision-guide-pipeline-dataflow-spark
- https://learn.microsoft.com/fabric/data-factory/decision-guide-data-transformation
- https://learn.microsoft.com/fabric/data-factory/decision-guide-data-integration
- https://learn.microsoft.com/kusto/management/materialized-views/materialized-view-use-cases?view=microsoft-fabric

---

## o-2-2-3 Create and manage OneLake shortcuts

- A **shortcut** is a zero-copy reference that makes external/other-workspace data appear as a local folder or table in OneLake — no ETL, no duplication; source changes are immediately visible.
- **Internal sources** (authorize with the *calling user's* identity): Lakehouse, Warehouse, KQL database, Mirrored database, Mirrored Azure Databricks Catalog, SQL database, semantic model. Can span items and workspaces; item types need not match (e.g., a lakehouse shortcut pointing at a warehouse).
- **External sources** (authorize via a stored-credential *cloud connection*): ADLS Gen2, Azure Blob, Amazon S3, S3-compatible, Google Cloud Storage (GCS), Dataverse, OneDrive/SharePoint, on-premises (via OPDG), and Iceberg tables. GCS shortcuts are **read-only**.
- **Placement in a lakehouse**: **Tables** section — top level only; if the target is Delta it auto-registers as a table (query via Spark + SQL endpoint). Use **New schema shortcut** to expose a folder of Delta tables as a schema. **Files** section — any folder depth; not auto-registered as a table (Spark reads directly).
- **Caching** reduces cross-cloud egress: OneLake caches files read through external shortcuts (retention 1–28 days, reset on each access; files > 1 GB aren't cached). Currently supported for **GCS, S3, S3-compatible, and on-premises gateway** shortcuts (incl. on-prem S3 with Entra service principal). Enable/clear cache in **Workspace settings → OneLake**.
- **Intelligent cache** (separate feature) auto-caches shortcut/OneLake/ADLS reads on Spark SSD nodes to speed repeat reads (up to ~60% faster), auto-refreshing when files change.
- **Delegated-identity caveat**: Power BI Direct Lake over SQL or T-SQL in delegated mode doesn't pass the caller's identity to the shortcut target (owner's identity is used). Use Direct Lake over OneLake or T-SQL user-identity mode to preserve pass-through security.
- Shortcuts can be created/inspected programmatically via the OneLake Shortcuts REST API (`GET .../items/{itemId}/shortcuts`), and shortcut transformations can convert format or strip PII.

Sources:
- https://learn.microsoft.com/fabric/onelake/onelake-shortcuts
- https://learn.microsoft.com/fabric/data-engineering/lakehouse-shortcuts
- https://learn.microsoft.com/fabric/onelake/onelake-overview
- https://learn.microsoft.com/fabric/data-engineering/intelligent-cache
- https://learn.microsoft.com/fabric/onelake/create-gcs-shortcut

---

## o-2-2-4 Implement mirroring

- **Mirroring** is a fully managed, low-cost, near-real-time replication that continuously lands an operational source into OneLake in **open Delta/Parquet** — no ETL pipelines, no extra compute to manage. Choose whole database or individual tables.
- Supported sources include **Azure SQL Database, Azure SQL Managed Instance, SQL Server, Azure Cosmos DB (NoSQL), Azure Database for PostgreSQL, Snowflake, Azure Databricks (Unity Catalog)**, and **open mirroring** for any app.
- Landed data is **read-only Delta** in OneLake, immediately usable by T-SQL, Spark, KQL, and Power BI **Direct Lake** — you analyze fresh data without querying the production source.
- **Database (data) mirroring** replicates actual data via a change feed. For Azure SQL Database it uses change-feed technology similar to Azure Synapse Link and creates system objects (`changefeed` user/schema and tables) — don't alter them.
- **Metadata mirroring** (e.g., Azure Databricks Unity Catalog) replicates only catalog structure (names/schemas/tables); underlying data is reached via shortcuts, so changes reflect instantly without moving data.
- **Open mirroring** lets any application/data provider write **change data** into a mirrored database's *landing zone*; Fabric's replication engine converts it to Delta and applies CDC processing into Tables. Extensible and open, built on the Delta table format.
- **Cosmos DB in Fabric** databases are auto-mirrored to OneLake in Delta with no configuration; Azure Cosmos DB mirroring (NoSQL) replicates without consuming RUs or impacting the transactional workload, and adds V-Order for fast reads.
- Check replication health in the Fabric portal's replication/mirroring status pane (last sync metadata). Mirrored Delta files are browsable read-only via OneLake/Azure Storage Explorer; never edit them directly.

Sources:
- https://learn.microsoft.com/fabric/mirroring/overview
- https://learn.microsoft.com/fabric/mirroring/open-mirroring
- https://learn.microsoft.com/fabric/mirroring/azure-cosmos-db
- https://learn.microsoft.com/fabric/mirroring/snowflake
- https://learn.microsoft.com/sql/sql-server/fabric-database/fabric-mirrored-databases?view=sql-server-ver17
- https://learn.microsoft.com/fabric/mirroring/explore-data-directly

---

## o-2-2-5 Ingest data by using pipelines

- **Data pipelines** group **activities** into orchestrated workflows: data movement (Copy data, Copy job), data transformation (Dataflow, Notebook, Stored procedure, Script), and control flow (ForEach, If, Lookup, etc.).
- **Copy activity** is the low/no-code workhorse for high-scale ingest: 50+ source and 40+ destination connectors, petabyte-scale movement, ad-hoc or scheduled; supports light transformation and loading bronze raw data or gold to a warehouse. Configure Source (connection, table/query) and Destination (connection, folder/table, file format).
- **Copy job** is a simplified, wizard-driven alternative that manages full vs incremental modes and state automatically (watermark or CDC) without building a pipeline; supports 50+ connectors and reset-to-full.
- **Lookup activity** returns a row/rows for control logic (e.g., reading the stored watermark). **Stored procedure activity** runs T-SQL in a Warehouse (e.g., to persist the new watermark). **ForEach** iterates over a collection for table-by-table copy.
- **Dynamic content / expressions** (`@pipeline().RunId`, `@activity(...).output.firstRow...`, `@CONCAT(...)`) parameterize file names, queries, and connections — the backbone of metadata-driven ingestion.
- **Staging**: pipelines can stage data (e.g., interim files) before loading a final destination; Copy activity supports staged copy for scale and format conversion.
- Choose Copy activity/Copy job for movement, Dataflow Gen2 for transform-heavy ingest, Eventstream for streaming, and Spark notebooks for code-first ingest — often combined in one pipeline.

```
// Pipeline expression to build a per-run incremental file name in the Copy sink
@concat('Incremental-', pipeline().RunId, '.parquet')
```

Sources:
- https://learn.microsoft.com/fabric/data-factory/activity-overview
- https://learn.microsoft.com/fabric/data-factory/tutorial-incremental-copy-data-warehouse-lakehouse
- https://learn.microsoft.com/fabric/data-factory/what-is-copy-job
- https://learn.microsoft.com/fabric/fundamentals/decision-guide-pipeline-dataflow-spark

---

## o-2-2-6 Transform data by using PySpark, SQL, and KQL

- **PySpark DataFrame** transforms: `select`, `filter`/`where` (combine with `&`/`|`), `withColumn` + `cast` for type coercion, `withColumnRenamed`, `join`, `groupBy().agg()`, `distinct`/`dropDuplicates`, `na.drop`/`na.fill`/`na.replace`. Write with `df.write.format("delta").mode("append"|"overwrite").saveAsTable(...)`.
- **Spark SQL** runs the same logic in SQL over temp views or lakehouse tables (`spark.sql("SELECT ...")`), including `MERGE INTO` for upserts and `MERGE WITH SCHEMA EVOLUTION` to add new source columns.
- **T-SQL** (Warehouse / lakehouse SQL endpoint) uses standard set-based `SELECT`, `JOIN`, `GROUP BY`, `MERGE`, views, and stored procedures for relational transforms.
- **KQL** (Eventhouse) transforms with `project`/`extend` (calculated columns), `where`, `parse` (structure free text/JSON), `summarize`/`make-series` (aggregate/time-series), `join`/`lookup` (enrichment), and `render` (visualize). Dynamic JSON columns are queried with `todouble(fields.x)`, `tostring(tags.y)`, etc.
- Push heavy KQL transforms to **update policies** (per-ingestion) or **materialized views** (aggregation/dedup) instead of query time for large volumes; do simple upstream shaping in Eventstream.
- Delta schema enforcement is strict — cast mismatched columns or define an explicit `StructType` schema before writing to avoid MERGE/append failures.

```python
# PySpark: cast, filter, rename, then write a Delta table
from pyspark.sql.functions import col
clean = (raw
    .withColumn("amount", col("amount").cast("double"))
    .where(col("status") == "settled")
    .withColumnRenamed("cust", "customer_id"))
clean.write.format("delta").mode("append").saveAsTable("silver_sales")
```

```kusto
// KQL: parse a free-text column and project structured fields
RawLogs
| parse Message with "user=" User " ip=" ClientIp " status=" StatusCode:int
| project Timestamp, User, ClientIp, StatusCode
```

Sources:
- https://learn.microsoft.com/azure/databricks/pyspark/basics
- https://learn.microsoft.com/fabric/data-engineering/delta-lake-schema-evolution
- https://learn.microsoft.com/kusto/query/kql-quick-reference?view=microsoft-fabric
- https://learn.microsoft.com/fabric/data-engineering/troubleshoot-lakehouse

---

## o-2-2-7 Denormalize data

- **Denormalization** flattens normalized tables into wide tables by joining dimensions/lookups into the fact/detail rows, trading storage for fewer joins and faster reads — common for the Gold layer and reporting.
- In **PySpark**, join then `select` the desired columns; use broadcast joins for small dimensions to avoid shuffles. Choose join type (`inner`, `left`, etc.) to preserve unmatched fact rows.
- In **T-SQL/Spark SQL**, `LEFT JOIN` the fact to each dimension and project all needed attributes into one wide result; persist as a Delta/Warehouse table.
- In **KQL**, `join`/`lookup` enrichment folds dimension attributes into event rows; `lookup` is optimized for enriching a fact stream from a smaller dimension table. Update policies can denormalize at ingestion.
- Watch out: a one-to-many join can multiply fact rows (fan-out) — ensure the join key is unique on the dimension side, and only a single source row may match in a MERGE.

```python
# Denormalize: fold customer + product attributes into an orders wide table
wide = (orders
    .join(customers.select("customer_id", "customer_name", "region"), "customer_id", "left")
    .join(products.select("product_id", "category", "brand"), "product_id", "left"))
wide.write.format("delta").mode("overwrite").saveAsTable("gold_orders_wide")
```

Sources:
- https://learn.microsoft.com/azure/databricks/pyspark/basics
- https://learn.microsoft.com/kusto/query/lookup-operator?view=microsoft-fabric
- https://learn.microsoft.com/fabric/data-warehouse/dimensional-modeling-fact-tables

---

## o-2-2-8 Group and aggregate data

- **PySpark**: `df.groupBy("col").agg(F.sum("x"), F.avg("y"), F.count("*"))`; alias with `.alias()`; filter groups with `.filter()` after aggregation (equivalent to HAVING).
- **Spark SQL / T-SQL**: `GROUP BY` with `SUM`, `AVG`, `COUNT`, `MIN`, `MAX`, `COUNT(DISTINCT ...)`, and `HAVING` to filter aggregates.
- **KQL**: `summarize <Agg> by <GroupCols>` groups rows and computes aggregates (`count()`, `sum()`, `avg()`, `dcount()`, `make_list()`, etc.); use `bin(col, step)` to bucket numeric/`datetime` ranges. Only columns in the `summarize` flow downstream.
- **KQL time-series**: `make-series <Agg> on <TimeCol> from start to end step step by <GroupCols>` builds regularly spaced arrays with a `default` for gaps — ideal for charts and anomaly detection.
- Default aggregate values in KQL: count/sum/dcount → 0; make_list/make_set → empty array; others → null; nulls are ignored in the calculation.
- Streaming aggregations require windowing + often a watermark (see o-2-3-5/o-2-3-7); `complete`/`update` output modes apply.

```python
# PySpark group + aggregate with a post-aggregation filter
from pyspark.sql import functions as F
by_region = (sales
    .groupBy("region")
    .agg(F.sum("amount").alias("total"), F.countDistinct("customer_id").alias("customers"))
    .filter(F.col("total") > 100000))
```

```kusto
// KQL: hourly event counts per state
StormEvents
| summarize Events = count() by State, bin(StartTime, 1h)
```

Sources:
- https://learn.microsoft.com/kusto/query/summarize-operator?view=microsoft-fabric
- https://learn.microsoft.com/kusto/query/make-series-operator?view=microsoft-fabric
- https://learn.microsoft.com/kusto/query/tutorials/use-aggregation-functions?view=microsoft-fabric
- https://learn.microsoft.com/azure/databricks/pyspark/basics

---

## o-2-2-9 Handle duplicate, missing, and late-arriving data

- **Duplicates (batch)**: `df.distinct()` (all columns) or `df.dropDuplicates(["k1","k2"])` (subset). Pre-deduplicate before a MERGE because only one source row may match a target row.
- **Duplicates (streaming)**: `dropDuplicates` keeps state indefinitely without a watermark — include the event-time column in the key and set `withWatermark` so Spark can evict old state. `dropDuplicatesWithinWatermark(["event_id"])` dedupes on a key alone within the watermark horizon (requires a watermark); set the threshold larger than the max timestamp gap between duplicates.
- **Missing values**: `na.drop("any"|"all", subset=[...])` removes null rows; `na.fill(value, subset=[...])` imputes; `na.replace([""], ["UNKNOWN"], subset=[...])` swaps values. In SQL use `COALESCE`/`ISNULL`; in KQL use `coalesce()`/`iif(isnull(...))`.
- **Late-arriving data (streaming)**: a **watermark** (`withWatermark("event_time", "10 minutes")`) tells Spark how long to wait for late events; events later than the threshold are dropped, bounding state for windowed aggregations and dedup. Out-of-order data can jump the watermark forward and cause later records to be dropped as "late."
- **Late-arriving dimensions (batch/dimensional)**: insert an **inferred member** placeholder from the fact load (with an inferred flag), then update its attributes when the dimension detail arrives — don't treat it as an SCD Type 2 change.
- SQL declarative streaming expresses watermarks as `WATERMARK event_time DELAY OF INTERVAL 3 MINUTES` in a `STREAMING TABLE`.

```python
# Streaming dedup + late-data handling with a watermark
deduped = (events
    .withWatermark("event_time", "10 minutes")
    .dropDuplicatesWithinWatermark(["event_id"]))

filled = deduped.na.fill({"region": "UNKNOWN", "amount": 0})
```

Sources:
- https://learn.microsoft.com/fabric/data-engineering/structured-streaming-stateful-processing
- https://learn.microsoft.com/azure/databricks/pyspark/reference/classes/dataframe/dropduplicateswithinwatermark
- https://learn.microsoft.com/azure/databricks/pyspark/basics
- https://learn.microsoft.com/fabric/data-warehouse/dimensional-modeling-load-tables
- https://learn.microsoft.com/azure/databricks/structured-streaming/watermarks

---

## o-2-3-1 Choose an appropriate streaming engine

- **Eventstreams** — no/low-code, drag-and-drop ingestion + transform + routing; medium-to-high volume; connects 30+ sources (CDC databases, Kafka, Event Hubs, IoT, pub/sub) and routes to Eventhouse/Lakehouse/derived streams/custom endpoints. Best when you want minimal code and managed forwarding without scheduling extractions. Supports event-based processing and windowed aggregation.
- **Spark Structured Streaming** — code-first (PySpark/Scala/Spark SQL), deep Delta Lake integration, complex transformations, stateful ops, ML pipelines, custom logic; micro-batch (+ real-time mode). Best for engineering-heavy transforms and lakehouse Delta sinks; can read Eventstream directly from a notebook.
- **KQL (Eventhouse)** — best for storing and analyzing high-velocity time-series after ingest; transforms via update policies/materialized views; native anomaly detection over live data.
- General capability guide: Stream Analytics/Spark/Eventstreams all do micro-batch and stateful processing with checkpointing; only **Eventstreams and Azure Functions** are event-based; Functions is stateless (Durable for stateful).
- Decision drivers: coding comfort (no-code → Eventstream, code → Spark), transformation complexity (light → Eventstream, heavy → Spark/KQL), destination (Delta lakehouse → Spark/Eventstream; time-series/KQL → Eventhouse), and latency needs.

Sources:
- https://learn.microsoft.com/azure/architecture/data-guide/technology-choices/stream-processing
- https://learn.microsoft.com/fabric/real-time-intelligence/event-streams/overview
- https://learn.microsoft.com/fabric/data-engineering/notebook-with-event-stream
- https://learn.microsoft.com/fabric/real-time-intelligence/overview

---

## o-2-3-2 Native tables vs OneLake shortcuts in Real-Time Intelligence

- **Native (managed) Eventhouse tables** ingest data directly into the KQL database: fully indexed and partitioned, cached on SSD (hot cache), giving the fastest KQL query performance and full feature support (update policies, materialized views, streaming ingestion).
- **OneLake shortcuts in a KQL database** expose internal Fabric items (lakehouse/warehouse/KQL DB) or external stores (ADLS/S3/GCS) **without copying**, queried as external tables via the `external_table()` function. One shortcut = one folder/table; you can't rename KQL shortcuts and can create only one at a time; columns with `*` in the name aren't supported.
- Trade-off: standard shortcuts avoid a separate ingestion pipeline but can be slower because they fetch storage data without native indexing. Accelerated external Delta tables have specific update-policy capabilities, including preview support for use as a policy source; see o-2-3-3.
- The **Eventhouse endpoint** for a lakehouse/warehouse auto-attaches each source table as a OneLake shortcut with **query acceleration** applied, giving KQL/SQL over lakehouse data with fast performance and instant schema sync.
- Choose **native tables** for hot streaming data needing full RTI features and lowest latency; choose **shortcuts** for zero-copy access to existing/dimension/historical data you want to join without re-ingesting.

Sources:
- https://learn.microsoft.com/fabric/real-time-intelligence/onelake-shortcuts
- https://learn.microsoft.com/fabric/real-time-intelligence/query-acceleration-overview
- https://learn.microsoft.com/fabric/real-time-intelligence/eventhouse-as-endpoint
- https://learn.microsoft.com/fabric/real-time-intelligence/overview
- https://learn.microsoft.com/kusto/management/update-policy?view=microsoft-fabric

---

## o-2-3-3 Query acceleration for OneLake shortcuts vs standard shortcuts

- **Standard shortcuts** query external delta tables live (`external_table()`), incurring storage network calls and no indexes — slower than native ingestion.
- **Query acceleration** applies a policy over external delta tables that **caches data as it lands in OneLake**, giving performance comparable to ingesting into the Eventhouse — for both existing data and new updates — without managing ingestion pipelines or duplicate copies, while staying in sync.
- Enable via the **Accelerate** toggle when creating a OneLake shortcut, or on an existing shortcut via **Manage → Data policies → Query acceleration**. Control cached volume with the **Hot** property in the query acceleration policy.
- Supported over delta tables from OneLake shortcuts, ADLS Gen1, S3, GCS, Azure Blob external tables, and all OneLake-shortcut destinations. Keep the Eventhouse capacity in the **same region** as the external data for compliance/performance.
- Cost/limits: acceleration uses cache storage and indexing/ingestion compute. An update policy query can reference an accelerated external table if its Hot period covers all data (currently Hot ≥ 100 years). Separately, an accelerated external Delta table can be an update-policy source in preview; consult the update-policy documentation for its specific restrictions.
- Ideal scenarios: high-performance queries over existing OneLake data; combining historical OneLake data with real-time Eventhouse streams; enriching event data with small mirrored dimension tables (SQL/Cosmos DB/Snowflake) at minimal extra cost.

Sources:
- https://learn.microsoft.com/fabric/real-time-intelligence/query-acceleration-overview
- https://learn.microsoft.com/fabric/real-time-intelligence/query-acceleration
- https://learn.microsoft.com/fabric/real-time-intelligence/onelake-shortcuts
- https://learn.microsoft.com/kusto/management/update-policy?view=microsoft-fabric

---

## o-2-3-4 Process data by using Eventstreams

- Flow: add a **source** → optionally add **transformations** on the event processor canvas → route to **destinations** — all no-code. Kafka endpoints let you produce/consume with the Kafka protocol.
- **Sources** include Azure Event Hubs, IoT Hub, Azure/Fabric events (Blob storage events), CDC databases (Azure SQL/MI/PostgreSQL/SQL Server), Confluent Cloud Kafka, Amazon Kinesis, Google Cloud Pub/Sub, and Sample data.
- **Destinations**: Eventhouse (Direct ingestion or Event processing before ingestion), Lakehouse (converted to Delta), Spark Notebook (Preview; Structured Streaming), Derived stream, Activator, and Custom endpoint (external apps).
- **Streams**: every eventstream has a **default stream** (raw events from the source); a **derived stream** is a destination created after transformations (Filter, Manage fields, etc.) and can itself be routed/consumed via Real-Time hub — enabling pub/sub reuse.
- **Event processor transformations**: **Filter**, **Manage fields** (add/remove/rename/retype), **Aggregate** (sum/min/max/avg over a period), **Group by** (aggregations over a time window across grouping fields, richer window options), **Union** (merge streams with shared fields; non-matching fields dropped), **Expand** (one row per array element), **Join**, and a **SQL** operator for SQL-style processing.
- The editor is a drag-and-drop canvas: build nodes, **preview test results per node**, and see **authoring errors** before publishing.
- **DeltaFlow (Preview)** turns raw CDC (Debezium) events into analytics-ready tabular streams with automatic schema registration, destination table management, and schema-evolution handling — so you query with KQL without parsing nested JSON.

Sources:
- https://learn.microsoft.com/fabric/real-time-intelligence/event-streams/overview
- https://learn.microsoft.com/fabric/real-time-intelligence/event-streams/create-default-derived-streams
- https://learn.microsoft.com/fabric/real-time-intelligence/event-streams/process-events-using-event-processor-editor
- https://learn.microsoft.com/fabric/real-time-intelligence/event-streams/add-manage-eventstream-destinations

---

## o-2-3-5 Process data by using Spark Structured Streaming

- Same `readStream`/`writeStream` API serves **always-on streaming** and **scheduled incremental** processing (via an **available-now** trigger + reused checkpoint) — change the trigger, keep the logic.
- **Triggers**: processing-time (`processingTime="1 minute"`, or `"0 seconds"`/omit for as-fast-as-possible), **available-now** (`availableNow=True`, process current data then stop), and **real-time mode** (`Trigger.RealTime(...)`, low-latency long-running batches; **update output mode only**; JVM API, Spark Runtime 2.0/Spark 4.1+).
- **Output modes**: **append** (new final rows — stateless transforms, windowed aggs *with watermark*), **update** (changed rows since last trigger — aggregations), **complete** (whole result table each trigger — only small/bounded aggregations). Aggregations without a watermark generally can't use append.
- **Checkpointing**: set a durable `checkpointLocation` (a lakehouse path, not driver storage) **per query** — never share across queries. Stores offsets/progress/state for fault-tolerant, exactly-once recovery with Delta sinks; custom/`foreachBatch` writes must be idempotent. Treat the checkpoint as part of the deployed query; incompatible logic changes need a new checkpoint.
- **Delta sink**: `format("delta")`, choose output mode, `.toTable("...")`. Reduce small files with **Optimize Write**, larger **trigger intervals**, sensible partitioning, and **Auto Compaction**.
- Read Fabric **Eventstream** directly from a notebook with Structured Streaming (no connection strings/credentials); production streaming should run as a **Spark Job Definition** with a retry policy, monitored in the Structured Streaming tab (Input Rate, Process Rate, Batch Duration).

```python
# Structured Streaming: bronze -> silver Delta with checkpoint + fixed trigger
silver = (spark.readStream.table("bronze_orders")
    .selectExpr("order_id", "event_time", "amount")
    .writeStream
    .format("delta")
    .outputMode("append")
    .option("checkpointLocation", "Files/checkpoints/orders-to-silver")
    .trigger(processingTime="1 minute")
    .toTable("silver_orders"))
```

Sources:
- https://learn.microsoft.com/fabric/data-engineering/structured-streaming-overview
- https://learn.microsoft.com/fabric/data-engineering/structured-streaming-triggers-output-modes
- https://learn.microsoft.com/fabric/data-engineering/structured-streaming-best-practices
- https://learn.microsoft.com/fabric/data-engineering/lakehouse-streaming-data
- https://learn.microsoft.com/fabric/data-engineering/structured-streaming-real-time-mode

---

## o-2-3-6 Process data by using KQL

- **Update policies** are automation triggered when data is written to a source table: they run a query (often a stored function) to transform ingested rows and save results to a **target table** in the *same database*, eliminating orchestration. Multiple policies per table; targets can have different schema/retention. Policy function output schema must match the target schema.
  - `IsTransactional` controls whether a failed transform blocks ingestion; policy runs **at ingestion time**, so source/target data isn't queryable until it completes.
  - Limits: no cross-eventhouse/external queries (except an accelerated external table with Hot ≥ all data), no callouts; to use `join` you must disable the streaming ingestion policy on upstream tables.
- **Materialized views** pre-compute an aggregation or dedup **post-ingestion** in the background; source rows are queryable before materialization. Use materialized views for **aggregations** and deduplication (`take_any`/`arg_max`), update policies for per-ingestion transforms/enrichment.
- Best-fit: simple/fast shaping upstream in Eventstream; complex/specialized transforms via update policies; real-time aggregates/dedup via materialized views.
- Author update policies with `.alter table <Target> policy update` supplying a JSON array (`IsEnabled`, `Source`, `Query`, `IsTransactional`, `PropagateIngestionProperties`).

```kusto
// Update policy: transform RawData into TransformedData at ingestion time
.alter table TransformedData policy update
```[{
    "IsEnabled": true,
    "Source": "RawData",
    "Query": "TransformRawData()",
    "IsTransactional": false,
    "PropagateIngestionProperties": false
}]```
```

```kusto
// Materialized view: latest state per device (deduplicate/upsert semantics)
.create materialized-view DeviceLatest on table DeviceEvents
{
    DeviceEvents | summarize arg_max(event_time, *) by device_id
}
```

Sources:
- https://learn.microsoft.com/kusto/management/update-policy?view=microsoft-fabric
- https://learn.microsoft.com/kusto/management/materialized-views/materialized-view-use-cases?view=microsoft-fabric
- https://learn.microsoft.com/fabric/real-time-intelligence/tutorial-4-transform-kql-database
- https://learn.microsoft.com/fabric/real-time-intelligence/architecture-medallion

---

## o-2-3-7 Create windowing functions

- Windowing aggregates events over time intervals; results are **emitted at the end of the window**, timestamped with the window end (accessible via `System.Timestamp()` in Eventstream SQL / Stream Analytics). Windows must appear in a `GROUP BY`.
- **Tumbling** — fixed-size, non-overlapping, contiguous intervals (a partition of time). Syntax `TumblingWindow(timeunit, size[, offset])`; max size 7 days; end-inclusive by default.
- **Hopping** — fixed-size windows that advance by a **hop** (`HoppingWindow(timeunit, size, hop[, offset])`); overlapping when hop < size; a tumbling window is a hop where hop = size.
- **Sliding** — outputs only when an event enters or leaves the window; `SlidingWindow(timeunit, size)`.
- **Session** — grows while events keep arriving, closes after an inactivity gap or at max duration; `SessionWindow(timeunit, gap, maxDuration) OVER (PARTITION BY key)`; ideal for user-interaction/session analysis.
- **Snapshot** — groups events with identical timestamps (Stream Analytics extra type). The `Windows()` function computes multiple window definitions at once (distinguish via `System.Window().Id`).
- **Spark Structured Streaming** windows use event time + watermark: `F.window("event_time","5 minutes")` (tumbling), `F.window("event_time","10 minutes","1 minute")` (sliding), `session_window("event_time","15 minutes")` (session; not valid with `update` output mode).
- **KQL** approximates windowing with `bin()`/`summarize` (fixed buckets) and `make-series` for evenly spaced time series.

```sql
-- Eventstream SQL operator: per-minute sales per city (tumbling)
SELECT System.Timestamp AS WindowEnd, city, SUM(salesAmount) AS TotalSales
INTO output
FROM input
GROUP BY city, TumblingWindow(minute, 1)
```

```python
# Spark: 5-minute tumbling counts with a 10-minute watermark
from pyspark.sql import functions as F
windowed = (events
    .withWatermark("event_time", "10 minutes")
    .groupBy(F.window("event_time", "5 minutes"), F.col("device_id"))
    .count())
```

Sources:
- https://learn.microsoft.com/azure/stream-analytics/stream-analytics-window-functions
- https://learn.microsoft.com/stream-analytics-query/tumbling-window-azure-stream-analytics
- https://learn.microsoft.com/stream-analytics-query/hopping-window-azure-stream-analytics
- https://learn.microsoft.com/azure/stream-analytics/stream-analytics-stream-analytics-query-patterns
- https://learn.microsoft.com/fabric/real-time-intelligence/event-streams/process-events-using-sql-code-editor
- https://learn.microsoft.com/fabric/data-engineering/structured-streaming-stateful-processing
