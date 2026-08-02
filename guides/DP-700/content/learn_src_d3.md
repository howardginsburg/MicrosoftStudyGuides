# DP-700 Domain 3 — Learn Source Pack

Clean-room research notes for **Domain 3: Monitor and optimize an analytics solution (30–35%)**.
All facts paraphrased from `learn.microsoft.com` articles retrieved via Microsoft Learn tools. URLs under each objective are the actual pages consulted.

---

## o-3-1-1 Monitor data ingestion
- The **Monitoring hub** (left nav → **Monitor**) is the single place to see all item runs — pipelines, Copy jobs, Dataflows, notebooks, Spark apps — with status, start time, duration, submitter, workspace, and capacity used.
- **Copy job** monitoring is available two ways: the item's **Copy job panel** (Status, Rows read, Rows written, Throughput on the most recent runs) and the Monitoring hub (list of all Copy jobs and their runs). Select a run to see source, destination, duration, and data read/written; **More** reveals the Copy Job Run ID for support tickets.
- **Copy activity** (inside a pipeline) is monitored on the **Monitor** tab: drill into a pipeline run → activity runs → select the Copy activity to see data read/written, files/rows copied, throughput, and per-stage durations. "Performance tuning tips" can surface at the top of the copy monitoring view.
- **Pipeline run** monitoring: real-time visual indicators per activity, plus **Run history** (**View run history** under the Run tab). Each activity exposes input, output, and error links plus duration/status statistics.
- **Workspace monitoring** gives log-level visibility for all items by writing execution logs to an auto-created **monitoring Eventhouse (KQL database)**. Enable via **Workspace settings → Monitoring → Log workspace activity**. Copy jobs write the **CopyJobActivityRunDetailsLogs** table (one record per source-to-destination mapping) queryable in KQL.
- Example KQL to find failed Copy job activities and error codes:
```kql
CopyJobActivityRunDetailsLogs
| where Status == "Failed"
| project Timestamp, ItemName, SourceName, DestinationName, ErrorCode, FailureType
| order by Timestamp desc
```
- Pipeline-level failures land in the **ItemJobEventLogs** platform table (JobType, JobStatus) in the monitoring Eventhouse — the basis for workspace-wide failure alerts.
- Copy activity programmatic metrics include `rowsRead`, `rowsCopied`, `rowsSkipped`, `copyDuration`, `throughput`, `usedDataIntegrationUnits`, `usedParallelCopies`, and `sourcePeakConnections`/`sinkPeakConnections`.

Sources:
- https://learn.microsoft.com/fabric/data-factory/monitor-copy-job
- https://learn.microsoft.com/fabric/data-factory/copy-job-workspace-monitoring
- https://learn.microsoft.com/fabric/data-factory/monitor-copy-activity
- https://learn.microsoft.com/fabric/data-factory/pipeline-overview
- https://learn.microsoft.com/fabric/data-factory/create-alerts-for-pipeline-runs

---

## o-3-1-2 Monitor data transformation
- **Dataflow Gen2 refresh history**: open from the workspace via **Recent runs**. First screen lists each refresh with Start time, Status, Duration, and Type; Fabric shows up to 50 refreshes (or 6 months) and stores up to 250 (or 6 months) in OneLake. You can download a **CSV** of a refresh.
- Drill into a refresh (select the Start time) for Status, Type, Start/End, Duration, Request ID, Session ID, Dataflow ID, and a **Tables** section listing each staged entity plus **Activity statistics** (endpoints contacted, bytes/rows read, bytes/rows written).
- **Detailed mashup logs** (zip of mashup-engine logs) can be downloaded a few minutes after refresh completes, up to 28 days later; requires at least Viewer permission. For gateway refreshes, enable **Admin consent for gateway diagnostics**.
- **Workspace status column** in the workspace view shows the last-refresh status and last save/validate; a red exclamation mark indicates a failure — hover for details.
- Dataflow Gen2 is integrated with the **Monitoring hub** (dashboard shows status, start time, duration, submitter, workspace, capacity, average duration, refreshes/day, refresh type).
- **Spark application / notebook run** monitoring: from Monitoring hub, filter by **Item type** (e.g., Notebook) and open an activity's detail page. The **Jobs** tab links to the **Spark UI** (Jobs, Stages, Storage, Environment, Executors tabs); the **Logs** tab exposes Driver/Livy/Prelaunch logs.
- **Monitor run series** (Monitoring hub historical view / Recent runs) auto-classifies recurring Spark applications from the same notebook or Spark job definition into a run series, plotting a duration trend plus data input/output trendlines and auto-detecting anomalous runs.
- The **extended Spark History Server** provides deep diagnostics for completed apps (Diagnosis tab: data skew, time skew, executor usage); long-running jobs (>1 hr or executor logs >16 MB) auto-split logs into hourly segments.

Sources:
- https://learn.microsoft.com/fabric/data-factory/dataflows-gen2-monitor
- https://learn.microsoft.com/fabric/data-engineering/apache-spark-monitor-run-series
- https://learn.microsoft.com/fabric/data-engineering/troubleshoot-spark
- https://learn.microsoft.com/fabric/data-engineering/spark-monitoring-best-practices
- https://learn.microsoft.com/fabric/data-engineering/apache-spark-history-server

---

## o-3-1-3 Monitor semantic model refresh
- A **Direct Lake refresh = framing**: a low-cost metadata operation (usually seconds) that analyzes the latest Delta table metadata and re-points the model to the newest Parquet files in OneLake. Import mode, by contrast, copies a full cached data copy.
- **Framing** sets a point-in-time baseline: Direct Lake queries return data as of the most recent successful framing, not necessarily the latest Delta state. Framing can occur automatically, manually, on schedule, or programmatically (TOM/TMSL). Incremental framing usually keeps existing dictionaries and adds new values, reducing reload cost.
- In the Fabric portal, the **Direct Lake** tab of refresh history lists Direct Lake-related **refresh failures**; successful framing operations aren't typically listed unless status changes (e.g., from failure to success).
- **Framing can fail** if a Delta table exceeds capacity guardrails (e.g., a table with more than 10,000 Parquet files). Fix by running `OPTIMIZE`/`VACUUM` to reduce file/row-group counts, or scale to a higher SKU.
- Import/XMLA refreshes: a refresh via the public **XMLA endpoint** appears in Refresh history only if it completes all stages and retrieves new data. Refreshes can complete **with warnings** (status "Completed" + callout) — e.g., a DAX measure referencing an invalid table/column, outdated gateway, or memory-limit warnings.
- **DirectQuery fallback** (Direct Lake on SQL) happens when a table isn't framed, is based on a SQL view, exceeds guardrails, or under memory pressure; **Direct Lake on OneLake** instead fails refresh / can't query until Delta tables are optimized within guardrails.
- **Workspace monitoring** enhances semantic-model refresh visibility beyond the built-in Refresh history window.

Sources:
- https://learn.microsoft.com/fabric/fundamentals/direct-lake-how-it-works
- https://learn.microsoft.com/fabric/fundamentals/direct-lake-overview
- https://learn.microsoft.com/power-bi/connect-data/refresh-data
- https://learn.microsoft.com/fabric/fundamentals/direct-lake-power-bi-desktop

---

## o-3-1-4 Configure alerts
- **Fabric Activator** (Reflex/Data Activator) is the alerting engine. An alert rule = Events to monitor + Conditions + Action (Send email, Send a Teams message, or Run a Fabric item such as a pipeline/notebook/Power Automate flow).
- **Alerts on Fabric events** (Real-Time hub): subscribe to **Fabric workspace item events**, **Job events**, **OneLake events**, **Capacity overview events**, or **Azure Blob Storage events**; configure Event types, workspace filters, and a Save location (workspace + new/existing Activator item).
- **Alerts on pipeline runs**: set an alert directly on a pipeline (per-pipeline) or use a **workspace-level alert** — with workspace monitoring on, one Activator rule queries a **KQL Queryset** over `ItemJobEventLogs` to catch failures across all pipelines. Example:
```kql
ItemJobEventLogs
| extend SecondsAgo = datetime_diff('second', now(), ingestion_time())
| where JobType == 'Pipeline' and JobStatus == 'Failed'
| where SecondsAgo <= 540
| order by Timestamp desc
| project Timestamp, ItemName, WorkspaceName, JobStartTime, JobEndTime, JobStatus
```
- Activator must **poll more frequently than the KQL query window**; if paused/disabled, expected alerts are missed. Shorter windows reduce duplicates; longer windows capture more failures.
- **Alerts on Power BI** items: set data alerts on report visuals (public preview; needs write access + F64/Premium capacity) or on dashboard tiles (gauges, KPIs, cards).
- Capacity alerts: for **Capacity overview events** (`Microsoft.Fabric.Capacity.Summary`), don't filter in the connection — configure a numeric threshold condition in the rule instead.
- Note: `Microsoft.Fabric.ItemReadSucceeded`/`ItemReadFailed` event types were deprecated (March 21, 2025). Workspace outbound access protection / private links can block cross-workspace event consumption.

Sources:
- https://learn.microsoft.com/fabric/real-time-hub/set-alerts-fabric-workspace-item-events
- https://learn.microsoft.com/fabric/data-factory/create-alerts-for-pipeline-runs
- https://learn.microsoft.com/fabric/real-time-hub/set-alerts-fabric-capacity-overview-events
- https://learn.microsoft.com/power-bi/explore-reports/business-user-set-alerts
- https://learn.microsoft.com/fabric/real-time-intelligence/user-flow-5

---

## o-3-2-1 Identify and resolve pipeline errors
- **Conditional paths** out of an activity: **Upon Success** (default), **Upon Failure**, **Upon Completion**, and **Upon Skip**. *Upon Completion* can't coexist with *Upon Success* or *Upon Failure* on the same activity; use these to build error-handling/ETL branches.
- **Retry**: enable per-activity (General tab). Retry count 1–1000 (default 1); Retry interval default 30 s. **Retry conditions (preview)** match on Error message, Failure type, or Error code (e.g., 429) so you retry only transient errors and skip non-recoverable ones (e.g., auth failures). Conditional retries supported on Copy, Notebook, Dataflow, and Stored procedure activities.
- The retry **interval runs before** the condition is evaluated (a long interval delays the whole run even when the condition ends up false).
- **Fail activity**: intentionally fails a pipeline with a **custom error message and error code** (shown in run history/logs). Common pattern: If Condition → True branch → Fail activity for data-validation or business-rule violations.
- Read activity errors on the run's activity list: input, output, and **Errors** links plus duration/status. Detailed activity error messages help pinpoint the failing step.
- Common pipeline errors (troubleshoot guide): **Payload too large** (activity config + data + connections exceed ~896 KB — reduce large parameter values); **Activity stuck** (cancel and retry; for Copy see copy performance troubleshooting); Databricks error codes (e.g., 3202 not authorized, 3203 terminated cluster — use job clusters, 3204 job execution failed, 3208 network interruption — retry).
- For paginated run queries, keep calling the query API with the non-null `continuationToken` until it becomes null (ignore empty pages).

Sources:
- https://learn.microsoft.com/fabric/data-factory/activity-overview
- https://learn.microsoft.com/azure/data-factory/tutorial-pipeline-failure-error-handling
- https://learn.microsoft.com/fabric/data-factory/fail-activity
- https://learn.microsoft.com/fabric/data-factory/pipeline-troubleshoot-guide

---

## o-3-2-2 Identify and resolve Dataflow Gen2 errors
- Start in **Refresh history** — a failed refresh shows a red status; drill into the run to see general error info plus the **Tables/activities** list and where the failure occurred.
- Download the **detailed mashup logs** (zip) for deep troubleshooting or Microsoft support (available minutes after refresh, up to 28 days; Viewer permission; gateway needs diagnostics consent).
- The **workspace Status column** distinguishes **refresh** failures from **save/validate** failures (hover for details) — a validate failure means the dataflow definition itself is invalid and must be fixed before it can run.
- **Staging**: Dataflow Gen2 loads entities enabled for loading into a **staging** area (Fabric SQL/Lakehouse compute) — the Tables section of refresh history reflects staged entities; staging behavior affects both cost and troubleshooting. Staging is **required** when a downstream Copy destination is Fabric Warehouse.
- With **CI/CD/Git** dataflows, **Save automatically publishes**; **Discard changes** rolls back. Validation runs on save and reports authoring errors.
- Per-connector activity statistics (bytes/rows read/written, endpoints contacted) help identify which query or output destination failed.

Sources:
- https://learn.microsoft.com/fabric/data-factory/dataflows-gen2-monitor
- https://learn.microsoft.com/fabric/data-factory/dataflow-gen2-cicd-and-git-integration
- https://learn.microsoft.com/fabric/data-factory/dataflows-gen2-overview

---

## o-3-2-3 Identify and resolve notebook errors
- **Investigation workflow**: (1) start in Monitoring hub, filter by Status=Failed; (2) check the **Properties** panel for the high-level error + failure stage (pipeline-triggered failures surface inline in the Pipeline activity view); (3) drill into the **Logs** tab (Driver logs, search ERROR/Exception/OOM); (4) inspect the **Jobs** tab for the failed stage → Spark UI for task-level stacktrace; (5) compare against a known-good run via **Item Snapshots**.
- **Spark UI tabs**: Jobs (active/completed), Stages (task duration/data size — skew detection), Storage (cached DataFrames/memory), Environment (active Spark configs), Executors (status, memory, exit codes).
- **Failure patterns**: Driver OOM (`collect()`/`toPandas()` pulling too much to the driver); Executor OOM (wide joins, heavy aggregations, oversized cache — exit code 137/143); Data skew (large median-vs-max task-time gap); Schema mismatch (`AnalysisException`); Throttling (HTTP 430 — too many concurrent sessions/insufficient CU); Cluster creation failed (capacity exhausted / VNet misconfig).
- **Spark Advisor** (Diagnostics panel + per-cell advice icons) auto-detects skew, caching misuse (e.g., missing cache before `randomSplit`), and code mistakes — check it before manual log digging. Don't ignore "Warning" advice just because the job succeeded.
- **Session/config errors** (`troubleshoot-spark-session-configuration-errors`): `SparkContextInitializationTimedOut` (insufficient resources / slow library install), `ClassNotFoundException` (JAR built for wrong Spark/Scala version), `IllegalArgumentException`/`requirement failed` (bad `%%configure` value), `Cannot modify the value of` (read-only config in Fabric — remove the key).
- **Timeouts**: notebook sessions shut down after inactivity (default 20 min) — rerun to restart, or raise the session timeout at notebook or workspace level (Data Engineering/Science Spark settings → Jobs).
- **Fix with Copilot** appears under a failed cell/Spark job (error summary, root-cause, recommended fix, optional auto-apply diff); `/fix` in Copilot chat runs targeted diagnostics.
- **Delta/streaming code errors**: validate schema (`df.printSchema()` vs `DESCRIBE EXTENDED`), filter nulls / cast types before writes; corrupted streaming checkpoints may require restarting the stream.

Sources:
- https://learn.microsoft.com/fabric/data-engineering/spark-monitoring-best-practices
- https://learn.microsoft.com/fabric/data-engineering/troubleshoot-spark
- https://learn.microsoft.com/fabric/data-engineering/troubleshoot-spark-session-configuration-errors
- https://learn.microsoft.com/fabric/data-engineering/troubleshoot-spark-code-runtime-errors
- https://learn.microsoft.com/fabric/data-science/fabric-notebooks-troubleshooting-guide

---

## o-3-2-4 Identify and resolve Eventhouse errors
- **`.show ingestion failures`** returns failures from data-ingestion **management commands** (columns: OperationId, Database, Table, FailedOn, IngestionSourcePath, Details, **FailureKind** Permanent/Transient, **ErrorCode**, OperationKind, OriginatesFromUpdatePolicy). It excludes failures from other ingestion stages, so it's not recommended as the sole monitoring method.
- **`.show streamingingestion failures`** returns aggregated **streaming** ingestion failures, bucketed and grouped by database/table/principal/properties/failure kind/error code; retention is 14 days; gateway throttling failures aren't shown. Permissions: Database Admin/Monitor sees all; otherwise only your own.
- **EventhouseIngestionResultsLogs** (workspace monitoring table) records one event per queued ingestion result — used to count successful/failed ingestions and troubleshoot. Key columns: `IngestionErrorDetails`, `IngestionFailureStatus` (Permanent or **RetryAttemptsExceeded** = exceeded max retries/time after recurring transient errors), `IngestionResultDetails`.
- **Ingestion error codes** are organized by category; the **Ingestion result** metric shows category but not the specific code — combine with diagnostic logs/metrics for a comprehensive view. For **transient / `General_RetryAttemptsExceeded`** errors, retrying may succeed.
- Common permanent errors: malformed CSV (`Stream_ClosingQuoteMissing`), `Download_Forbidden` (storage access forbidden), and database metadata unavailable.
- **KQL query errors** are diagnosed by reading the query error message and validating the referenced tables/columns; the Kusto best-practices guide covers structuring queries to avoid semantic/runtime issues.

Sources:
- https://learn.microsoft.com/kusto/management/ingestion-failures?view=microsoft-fabric
- https://learn.microsoft.com/kusto/management/streaming-ingestion-failures?view=microsoft-fabric
- https://learn.microsoft.com/fabric/real-time-intelligence/monitor-logs-ingestion-results
- https://learn.microsoft.com/azure/data-explorer/error-codes
- https://learn.microsoft.com/azure/data-explorer/ingestion-faq

---

## o-3-2-5 Identify and resolve Eventstream errors
- Each node exposes a **Runtime logs** tab (severity: Warning, Error, Information) — select a source/destination node (Event Hub, IoT Hub, streaming connector, Lakehouse, Eventhouse, Activator) → lower pane → Runtime logs; filter by keyword/severity and Refresh for latest.
- The **Data insights** tab shows per-node metrics: **Source Incoming/Outgoing Events**, **Connector Errors Logged**, **Connector Processing Errors**, **Connector Processing Failures** (including retry failures), and **Connector Events Skipped** — the primary way to spot source/destination connection and processing problems.
- **Publish gating**: an eventstream can't be published while authoring errors exist (e.g., a Filter operation without a destination). Both a valid **source and destination** are required.
- **Eventstream workspace monitoring** (preview) writes three KQL tables to the monitoring Eventhouse: `EventStreamNodeStatus` (running/paused/failed per node), `EventStreamMetrics` (incoming/outgoing counts, bytes, **watermark delay**, backlogged events), and `EventStreamErrorMetrics` (runtime/data errors by type). (Feature was temporarily disabled pending a fix.)
- **Connection errors** for CDC/streaming connectors (SQL/PostgreSQL/MySQL/Oracle CDC, Kafka, Kinesis, Service Bus, Cosmos DB) map to specific connection types; private-network sources need VNet/on-premises data gateway support.
- **Known limitations**: for discrete-event sources (Fabric job/workspace item events), error messages aren't surfaced when an error occurs, and Data Preview isn't available — verify events are actually flowing before adding transformations/destinations.

Sources:
- https://learn.microsoft.com/fabric/real-time-intelligence/event-streams/monitor
- https://learn.microsoft.com/fabric/real-time-intelligence/event-streams/fabric-workspace-monitoring
- https://learn.microsoft.com/fabric/real-time-intelligence/event-streams/edit-publish
- https://learn.microsoft.com/fabric/real-time-intelligence/event-streams/streaming-connector-private-network-support-guide

---

## o-3-2-6 Identify and resolve T-SQL errors
- **Write-write conflicts**: two concurrent transactions updating the same table are evaluated at commit — first to commit wins, others roll back with an error. Conflicts are evaluated at **table level**, not per Parquet file. INSERTs create new Parquet files (fewer conflicts except with DDL). Mitigate with **retry logic + exponential backoff**.
- **Snapshot isolation**: Fabric Warehouse uses snapshot isolation for transactional consistency. **Unsupported**: distributed transactions (`BEGIN DISTRIBUTED TRANSACTION`), save points, named transactions, marked transactions. Limited T-SQL surface area — check the supported-command list.
- **Query degrades over time** troubleshooting: compare all performance factors between good/bad runs; verify **column statistics** exist and are updated after large DML; check **data skew**; pause/resume and rerun in isolation; **monitor via DMVs** (`sys.dm_exec_requests`, `queryinsights.exec_requests_history`).
- **Query completes but no data returns to client**: could succeed in the backend and fail returning the result set — retry from different client tools (SSMS, VS Code MSSQL extension, SQL query editor, Visual Query editor, SQLCMD) to isolate a client vs engine issue.
- **String data types**: uncapped Spark string columns are seen as `varchar(8000)` by Warehouse; declare `varchar(n)` with the smallest fitting length (e.g., `varchar(100)`) for accurate statistics/costing and better performance — avoid `varchar(max)`/LOBs where possible.
- Uncommitted data can skew auto-generated statistics if a transaction inserts into an empty table then runs SELECT before rollback.

Sources:
- https://learn.microsoft.com/fabric/data-warehouse/transactions
- https://learn.microsoft.com/fabric/data-warehouse/troubleshoot-fabric-data-warehouse
- https://learn.microsoft.com/fabric/data-warehouse/guidelines-warehouse-performance
- https://learn.microsoft.com/fabric/data-warehouse/statistics

---

## o-3-2-7 Identify and resolve OneLake shortcut errors
- **Broken/permission errors**: to create a shortcut you need **Write** on the item where it's created plus **Read** on the target; external targets (ADLS Gen2, S3) may need extra permissions. Update credentials in **Manage shortcut** (Service Principal / Account Key / SAS) and confirm network access; clear cached credentials and re-authenticate if tokens expire.
- **Shortcut caching**: for GCS/S3/S3-compatible/on-prem gateway shortcuts, OneLake caches files (retention 1–28 days, reset on each access; files >1 GB not cached). Enable/clear via **Workspace settings → OneLake** (**Reset cache** removes all cached files). Stale reads resolve when the remote has a newer version.
- **Delegated-mode SQL-endpoint failures**: a shortcut is blocked if the **source table has OneLake RLS/CLS/OLS**. Resolutions: switch the consumer to **user identity mode** (passes end-user identity to OneLake), or remove OneLake rules and reimplement filtering in SQL (RLS/CLS/DDM). Also verify the SQL-endpoint **item owner** has Read on both source and destination and is **not a service principal**.
- **Propagation delays**: producer-side OneLake permission/role changes on shortcut-backed tables may take **30–60 minutes** to take effect at the consumer because the item-owner storage token is cached. SQL GRANT/REVOKE at the consumer applies on next query.
- **Rename/target change**: when a shortcut target is renamed/updated the DB briefly enters single-user mode and queries are blocked during validation (up to ~5 min); active queries during a shortcut change can be auto-canceled — retry after it completes. Avoid target changes during peak periods.
- Warehouse SQL RLS/CLS/OLS is **not** translated to OneLake — data accessed through a shortcut can bypass those SQL policies; apply equivalent OneLake security at the source.
- **Sync behavior**: shortcuts sync automatically (propagation varies); it can take up to a minute for the Table API to recognize a new shortcut. Limits: 100,000 shortcuts per item, ≤10 shortcuts per OneLake path, max 5 direct shortcut-to-shortcut links; names/paths can't contain `%` or `+` or non-Latin characters; schema shortcuts require schema-enabled lakehouses.
- **Shortcut transformations** (files→Delta) poll the target **every 2 minutes**; monitor via **Manage shortcut → Status / Refresh history** and view logs to troubleshoot.

Sources:
- https://learn.microsoft.com/fabric/onelake/onelake-shortcuts
- https://learn.microsoft.com/fabric/onelake/onelake-shortcut-security
- https://learn.microsoft.com/fabric/onelake/security/troubleshoot-onelake-security-for-sql-analytics-endpoints
- https://learn.microsoft.com/fabric/onelake/shortcuts/transformations
- https://learn.microsoft.com/fabric/data-engineering/troubleshoot-permissions-capacity

---

## o-3-3-1 Optimize a lakehouse table
- **OPTIMIZE** performs **bin-compaction** (merges many small files into fewer larger ones), improving scan efficiency. Run via Spark SQL/PySpark/Scala, the Lakehouse **Maintenance** UI, or a Data Factory **Lakehouse Maintenance activity**. Not runnable from the SQL analytics endpoint/Warehouse editor.
```sql
OPTIMIZE table_name
OPTIMIZE dbo.table_name WHERE date >= '2025-01-01' ZORDER BY (customer_id) VORDER
```
- **V-Order** is a write-time Parquet layout optimization (row-group/encoding/compression) that speeds reads across engines — biggest wins for **Direct Lake** (40–60% cold-cache) and SQL endpoint/Warehouse (~10%); Spark-only reads see no benefit and ~15–33% slower writes. Disabled by default on new workspaces. Control at session, table property (`delta.parquet.vorder.enabled`), or write/OPTIMIZE level (session precedence highest; explicit `VORDER` keyword forces it).
- **Z-Order** clusters related values to improve data skipping for selective filters (combine with V-Order in one OPTIMIZE; Spark applies bin-compaction → Z-Order → V-Order).
- **Liquid clustering** replaces static partitioning and manual Z-Order with declarative, changeable clustering keys; **incompatible with partitioning and Z-Order**; data is only clustered when **OPTIMIZE** runs (regular writes don't cluster). Use `OPTIMIZE FULL` to force a table-wide re-cluster after changing keys/provider (Runtime 2.0+). Runtime 1.3 caution: full Z-Cube rewrite causes severe write amplification — don't use auto-compaction and avoid OPTIMIZE after every write.
- **VACUUM** removes dereferenced (unreferenced) files to reclaim storage; respect the retention threshold to preserve time-travel. Small-file / stale-statistics accumulation is the core "small-file problem" that maintenance addresses.
- **Optimize Write** does pre-write bin-packing (shuffle cost — use selectively); **Auto Compaction** (`spark.databricks.delta.autoCompact.enabled`) is better for frequent small writes. Prefer **table properties** over session configs for consistency:
```python
TBLPROPERTIES ('delta.autoOptimize.optimizeWrite'='true',
               'delta.autoOptimize.autoCompact'='true',
               'delta.parquet.vorder.enabled'='true')
```
- **File-size tuning**: target ~128 MB–1 GB per file (row groups ~1–2M rows). **Adaptive target file size** (`spark.microsoft.delta.targetFileSize.adaptive.enabled`) starts at 128 MB for small tables and scales to 1 GB for tables >10 TB. Medallion guidance: Bronze (optimize-write on, V-Order off), Silver/Gold (auto-compact + aggressive OPTIMIZE + liquid clustering; V-Order on for Gold).

Sources:
- https://learn.microsoft.com/fabric/data-engineering/delta-optimization-and-v-order
- https://learn.microsoft.com/fabric/data-engineering/table-compaction
- https://learn.microsoft.com/fabric/data-engineering/liquid-clustering
- https://learn.microsoft.com/fabric/data-engineering/delta-lake-table-maintenance
- https://learn.microsoft.com/fabric/fundamentals/table-maintenance-optimization
- https://learn.microsoft.com/fabric/data-engineering/lakehouse-table-maintenance

---

## o-3-3-2 Optimize a pipeline
- **Intelligent throughput optimization (ITO)** (JSON `dataIntegrationUnits`) sets the max CPU/memory/network a Copy activity may use — options **Auto, Standard (64), Balanced (128), Maximum (256)** or a custom value **4–256**; higher = more throughput (and more capacity units). Actual used value appears in the Copy output `usedDataIntegrationUnits`.
- **Degree of copy parallelism** (`parallelCopies`) is the max number of threads reading source / writing sink in parallel; it's orthogonal to DIUs (counted across all DIUs). Default **Auto** is usually optimal but can over-parallelize (e.g., 251 sessions) — set an explicit value to cap concurrent source sessions and avoid overloading the source DB.
- **Partitioned reads** for relational sources: **Physical partitions** or **Dynamic range** (Advanced tab). Dynamic range generates one query per used parallel copy (e.g., `WHERE [key] > x AND [key] <= y`); specify partition column + upper/lower bounds to avoid extra range-scan overhead. Recommended parallelism ≈ (DIU or IR node count) × 2–4.
- **Fabric Warehouse throttling**: a Warehouse runs max **32 concurrent queries** — too-high parallelism causes throttling. **Staging is required** when the Copy sink is Fabric Warehouse (parallelism/ITO then apply source→staging only).
- **Tuning workflow**: pick a representative test dataset (≥10 min copy), establish a baseline with default DIU/parallel copies, then iterate; check `usedDataIntegrationUnits`/`usedParallelCopies` and "Performance tuning tips" in copy monitoring.
- When writing to file stores, write a **folder of multiple files** (specify folder only) rather than a single merged file for better parallelism (`mergeFile` disables file-level parallelism).
- Use **retry + failure paths** (o-3-2-1) and orchestrate independent activities in parallel; parameterize connections/paths for reusable, efficient pipelines.

Sources:
- https://learn.microsoft.com/fabric/data-factory/copy-activity-performance-and-scalability-guide
- https://learn.microsoft.com/fabric/data-factory/copy-data-activity
- https://learn.microsoft.com/fabric/data-factory/copy-performance-sql-databases
- https://learn.microsoft.com/azure/data-factory/copy-activity-performance-features
- https://learn.microsoft.com/azure/data-factory/connector-microsoft-fabric-warehouse

---

## o-3-3-3 Optimize a data warehouse
- **Statistics** drive plan costing (the optimizer estimates rows/work per operator). Fabric supports **user-defined** statistics (manual CREATE/UPDATE/DROP) and **automatic** statistics (created/refreshed at query time). Auto types: histogram (`_WA_Sys_`, viewable via `DBCC SHOW_STATISTICS`), average-column-length (`ACE-AverageColumnLength_`, for varchar >100), and table cardinality. Update statistics after large DML for stable performance.
- **Cold start**: the first execution can be slow due to loading data from OneLake, auto-generating statistics, or resuming/adding autoscaled nodes. Judge performance on subsequent runs — check **`data_scanned_remote_storage_mb`** in `queryinsights.exec_requests_history`: nonzero = cold (fetched from OneLake), zero = fully cached (ideal).
- **Caching** is automatic and always on: in-memory cache backed by an **SSD/disk cache** (data evicted from memory stays on SSD longer). Users can't disable or manually clear it; full transactional consistency after DML; LRU eviction at capacity.
- **Result set caching** (dedicated SQL pool concept; OFF by default at DB/session): caches query results for exact-match reuse; cached-result queries don't consume concurrency slots. Reused only if the user has access to all referenced tables, the query matches exactly, and no data/schema change occurred. Max 1 TB/DB; evicted every 48 h if unused/invalidated; clear via `DBCC DROPRESULTSETCACHE`. Check `result_cache_hit` in `sys.dm_pdw_exec_requests`.
- **String columns**: use the smallest `varchar(n)` that fits — large `varchar(max)`/LOBs hurt statistics accuracy and performance; define lengths in `CREATE TABLE` (even in SparkSQL) so Warehouse doesn't default lakehouse strings to `varchar(8000)`.
- **Rowgroup elimination / data skipping**: Spark <3.5.0 doesn't generate rowgroup stats for timestamp columns, forcing larger scans on timestamp filters — upgrade the Spark runtime (3.5.0+) and recreate/reingest the table to regenerate stats.
- Monitor via **DMVs** (`sys.dm_exec_requests`, `sys.dm_pdw_exec_requests`) and `queryinsights`. **Data compaction preemption** helps avoid write-write conflicts with the background compaction service.

Sources:
- https://learn.microsoft.com/fabric/data-warehouse/statistics
- https://learn.microsoft.com/fabric/data-warehouse/guidelines-warehouse-performance
- https://learn.microsoft.com/fabric/data-warehouse/caching
- https://learn.microsoft.com/azure/synapse-analytics/sql-data-warehouse/performance-tuning-result-set-caching
- https://learn.microsoft.com/fabric/data-warehouse/troubleshoot-fabric-data-warehouse

---

## o-3-3-4 Optimize Eventstreams and Eventhouses
- **Caching (hot cache) policy**: controls how much data is on local SSD; more cache = faster queries but higher cost. Set via KQL DB **Manage → Data policies → Caching**; the caching period **must be ≤ the retention period**. Cached ("hot") data queries fast; cold-data reads trigger extra read transactions and cost.
- **Retention policy**: auto-removes age-based data (default 3,650 days; min 1 day, max 36,500). Configurable at database or table/materialized-view level (table overrides DB). Setting retention is key to controlling cost during continuous ingestion.
- **Partitioning policy**: optional background process that reingests extents into **homogeneous** extents keyed by a partition column to boost query performance in supported scenarios; by default extents are partitioned by ingestion time and most tables don't need a custom policy (it consumes extra CPU).
- **Materialized views**: precompute aggregations/deduplication for fast reads. A view combines a **materialized part** + **delta** (unmaterialized records) at query time. Query patterns: query the whole view (freshest, may be slower) vs. **`materialized_view()`** function (materialized part only — always faster, tunable staleness). Views have their own retention/caching policies (applied to the materialized part only). Recommended source ingestion ≤ 1–2 GB/s; performance is best when each cycle updates a small subset (e.g., `arg_max`).
- **Update policies** transform/enrich data at ingestion (Bronze→Silver) — CPU cost but reduces downstream query work; a medallion RTI pattern uses update policies + materialized views + functions.
- **Compute/autoscale**: Eventhouse autoscale adjusts core count to CPU usage and to fit cached data in SSD; CPU-heavy features (materialized views, update policies, partitioning) can scale the cluster up. **Streaming vs. queued** ingestion have different cost/latency profiles; batch ingestion improves efficiency at higher volumes.
- **Eventstream** optimization: use **derived streams** to route curated/transformed subsets; choose ingestion mode (**Direct Ingestion** vs **Event processing before ingestion**) per destination.

Sources:
- https://learn.microsoft.com/fabric/real-time-intelligence/data-policies
- https://learn.microsoft.com/kusto/management/partitioning-policy?view=microsoft-fabric
- https://learn.microsoft.com/kusto/management/materialized-views/materialized-view-policies?view=microsoft-fabric
- https://learn.microsoft.com/fabric/real-time-intelligence/pricing-cost-drivers
- https://learn.microsoft.com/fabric/real-time-intelligence/architecture-medallion

---

## o-3-3-5 Optimize Spark performance
- **Node sizes**: Small (4 vCore/32 GB) → XX-Large (64 vCore/512 GB); node:executor ratio is 1:1 (one node = driver, rest = executors; single-node halves resources for both). X-Large/XX-Large need non-trial SKUs.
- **Starter pools** are pre-warmed for fast startup (good for dev; start Medium 8 vCore/64 GB); **custom pools** are required for Managed Private Endpoint/Private Link.
- **Autoscale** sets min/max nodes and scales with activity; **dynamic allocation** of executors scales within capacity. `spark.yarn.executor.decommission.enabled=true` shuts down underutilized nodes (set false for less aggressive scale-down). Fabric autopause is non-customizable at 2 minutes.
- **High concurrency mode** lets multiple notebooks (or pipeline notebook steps) share one Spark session when they share the same Lakehouse/environment/Spark configs — eliminates startup overhead. Enable in **Workspace settings → Data Engineering/Science → Spark settings → High concurrency**. Sessions accrue CU while active (default 20-min timeout) — stop when idle.
- **Native Execution Engine (NEE)**: vectorized C++ engine (Velox + Apache Gluten) offloading supported operators from JVM Spark; columnar SIMD processing for Parquet/Delta/CSV. No code changes; auto-falls back to JVM for unsupported operators. Up to ~6× faster on TPC-DS SF1000 (Delta). Best for compute-intensive transformations/aggregations (not simple I/O-bound). Enable at environment level (**Spark compute → Acceleration → Enable native execution engine → Publish**). Requires Runtime 1.3 (Spark 3.5) or 2.0 (Spark 4.1).
- **Intelligent cache**: automatic per-node SSD cache for OneLake/ADLS reads (including via shortcuts); auto-detects file changes and refreshes, LRU eviction — up to ~60% faster subsequent reads with no manual cache/unpersist.
- **AQE (Adaptive Query Execution)** and **Spark autotune** are Fabric-supported; right-size by workload: transform-heavy/shuffles → larger nodes (16–64 cores); bursty → autoscale + dynamic allocation; many small parallel jobs → small/medium nodes with a min-node floor and `notebookutils.notebook.runMultiple()`; small/serial/dev → single-node mode.
- **Billing**: Reservations (~40% discount, best at >75% utilization); **Autoscale Billing** removes throttling risk; hybrid = reservation baseline + autoscale burst.

Sources:
- https://learn.microsoft.com/fabric/data-engineering/spark-compute
- https://learn.microsoft.com/fabric/data-engineering/native-execution-engine-overview
- https://learn.microsoft.com/fabric/data-engineering/intelligent-cache
- https://learn.microsoft.com/fabric/data-engineering/spark-monitoring-best-practices
- https://learn.microsoft.com/fabric/data-engineering/spark-best-practices-capacity-planning
- https://learn.microsoft.com/fabric/data-engineering/comparison-between-fabric-and-azure-synapse-spark

---

## o-3-3-6 Optimize query performance
- **SQL analytics endpoint / Warehouse**: rely on accurate statistics, automatic caching (in-memory + SSD), and V-Order-optimized Delta tables. Ignore first-run (cold) timings; verify caching via `data_scanned_remote_storage_mb`. Use precise `varchar(n)` lengths and keep statistics fresh after large DML for good plans.
- **Direct Lake**: keep tables **framed** and within guardrails (run OPTIMIZE/VACUUM, enable V-Order) to avoid DirectQuery fallback and slow paging; a higher SKU raises the max memory per model. Analyze query processing with Performance Analyzer / SQL Profiler.
- **KQL best practices — reduce data processed first** (query cost ∝ data scanned):
  - Only reference needed tables (avoid `union *` wildcards); scope with the `table()` DataScope (caching) parameter.
  - Apply `where` immediately after the table reference; put single-column predicates first; filter on real columns, not calculated ones (`T | where predicate(Expression)`).
  - Case-insensitive compare with `Col =~ "x"` (not `tolower(Col) == "x"`); compare pre-cased data with `==`.
  - `summarize`/`join` with high-cardinality keys (>1M): use `hint.shufflekey=<key>`; small-left/large-right join: `hint.strategy=broadcast` (≤100 MB); large-left/small-right: use `lookup` instead of `join`.
  - Use `materialize()` for a `let` value reused more than once (push filters/projections before materializing); use `parse` over multiple `extract()`; end new/ad-hoc queries with `limit`/`count`.
- **Materialized views** speed repeated aggregations; prefer the `materialized_view()` function when you can tolerate slight staleness. Cost-based summarize/join optimization is controllable via `materialized_view_query_optimization_costbased_enabled` and `materialized_view_shuffle` request properties.
- **Power BI over KQL**: connect via DirectQuery (ADX/Kusto connector) and use **dynamic M query parameters** so filters/aggregations fold into KQL (`summarize`/`make-series`) rather than importing raw high-volume events; run anomaly detection (`series_decompose_anomalies`) in KQL.

Sources:
- https://learn.microsoft.com/fabric/data-warehouse/guidelines-warehouse-performance
- https://learn.microsoft.com/fabric/fundamentals/direct-lake-how-it-works
- https://learn.microsoft.com/kusto/query/best-practices?view=microsoft-fabric
- https://learn.microsoft.com/kusto/management/materialized-views/materialized-view-overview?view=microsoft-fabric
- https://learn.microsoft.com/power-bi/connect-data/real-time-intelligence-sample
