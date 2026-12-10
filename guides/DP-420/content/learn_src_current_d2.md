# DP-420 domain 2 — Microsoft Learn research notes


## 2.1.1
<!-- staged:2-1-1 -->
# 2.1.1 Configure authentication mechanisms
- Prefer Entra ID + managed identity (DefaultAzureCredential); token needs data-plane role to do anything.
- disableLocalAuth=true via `az resource update --set properties.disableLocalAuth=true`; Azure Policy can audit/deny accounts with local auth.
- Safe key rotation: regeneration blocked if key used in last 12h; can force by skipping last-usage check.
- WAF: move clients to alternate key or Entra ID first; account for infrequent jobs before disabling keys.
- Resource tokens: scoped, default 1h validity, minted by trusted tier.
- https://learn.microsoft.com/azure/cosmos-db/how-to-connect-role-based-access-control
- https://learn.microsoft.com/azure/cosmos-db/how-to-rotate-keys
- https://learn.microsoft.com/azure/well-architected/service-guides/cosmos-db


## 2.1.2
<!-- staged:2-1-2 -->
# 2.1.2 Configure authorization controls
- Data plane access: read metadata, CRUD items, queries, change feed, stored procedures, conflict feed; built-in Data Reader/Data Contributor (IDs ...0001/...0002).
- Custom role via `az cosmosdb sql role definition create --body @role.json` with DataActions (readMetadata, containers/*, containers/items/*).
- Scopes: account /, database /dbs/x, container /dbs/x/colls/y; assignment via `az cosmosdb sql role assignment create`.
- Creating/reading role definitions and assignments requires control-plane permissions (sqlRoleDefinitions/read|write, sqlRoleAssignments/write).
- Control plane: Cosmos DB Operator (no keys/data), DocumentDB Account Contributor (can list keys).
- https://learn.microsoft.com/azure/cosmos-db/how-to-connect-role-based-access-control
- https://learn.microsoft.com/en-us/azure/cosmos-db/reference-data-plane-security


## 2.1.3
<!-- staged:2-1-3 -->
# 2.1.3 Configure network security
- IP firewall: CIDR allow list; others get 403 with no details; portal exception for Data Explorer; "Accept connections from within public Azure datacenters" for Functions/Stream Analytics.
- Changing public network access setting in portal removes existing firewall IPs.
- publicNetworkAccess=Disabled takes precedence over IP/VNet rules; set at creation to avoid exposure window.
- Private endpoint: DNS resolution decides private vs public path; private DNS zone or custom DNS records for all private IPs (global + regional).
- Network Security Perimeter is public preview.
- https://learn.microsoft.com/azure/cosmos-db/how-to-configure-firewall
- https://learn.microsoft.com/azure/cosmos-db/how-to-configure-private-endpoints
- https://learn.microsoft.com/azure/cosmos-db/how-to-configure-nsp


## 2.1.4
<!-- staged:2-1-4 -->
# 2.1.4 Configure dynamic data masking
- Server-side policy-based masking at query time; stored data unchanged. Learn page shows no preview banner (Dec 2026 fetch).
- Enable in Settings > Features; up to ~15 min; cannot be turned off; NoSQL only; Entra ID required (no account keys).
- unmask DataAction `.../containers/items/unmask`; Data Contributor has it, Data Reader doesn't.
- Strategies: Default (XXXX / 0 / false), MaskSubstring(startPosition,length), Email. Paths: nested + [] arrays; no trailing [] or index; excludedPaths only when "/" included.
- Limits: change feed unavailable without unmask; backups/materialized views use original data; writes may return unmasked; Fabric mirroring/analytical store not supported by default; slight RU increase; not a substitute for restricting access.
- https://learn.microsoft.com/en-us/azure/cosmos-db/dynamic-data-masking


## 2.2.1
<!-- staged:2-2-1 -->
# 2.2.1 Configure backup and restore solutions
- Periodic is default; interval/retention configurable (min interval 1 h, retention up to ~1 month); restore via support request; RPO up to interval (default 4 h, up to 24 h).
- Continuous tiers: Continuous7Days (no backup storage charge), Continuous30Days and Continuous35Days (charged, same rate); every restore charged per GB.
- PITR restores to new account or in-account (deleted database/container); same subscription; region must have had backups; analytical store not backed up.
- Migration periodic -> continuous is one-way; tier switching allowed (shorter window loses older points).
- Continuous backups stored per region, LRS by default, ZRS where region has AZs.
- https://learn.microsoft.com/azure/cosmos-db/online-backup-and-restore
- https://learn.microsoft.com/azure/cosmos-db/continuous-backup-restore-introduction
- https://learn.microsoft.com/azure/cosmos-db/migrate-continuous-backup
- https://learn.microsoft.com/azure/cosmos-db/restore-account-continuous-backup


## 2.2.2
<!-- staged:2-2-2 -->
# 2.2.2 Implement multi-region read and write configurations
- LWW default on _ts; NoSQL may use custom numeric path; highest wins; delete always wins; LWW-resolved conflicts not in conflict feed.
- Custom policy: merge stored procedure runs exactly once per conflict; unresolved conflicts go to conflict feed. Policy set only at container creation.
- Strong consistency only with single write region; patch merges non-conflicting paths at path level.
- Service-managed failover promotes by priority; forced failover for DR drills (disable service-managed first).
- SLA figures (99.99 / 99.995 AZ / 99.999) from reliability doc knowledge.
- https://learn.microsoft.com/azure/cosmos-db/conflict-resolution-policies
- https://learn.microsoft.com/azure/cosmos-db/how-to-manage-conflicts
- https://learn.microsoft.com/azure/reliability/reliability-cosmos-db
- https://learn.microsoft.com/azure/cosmos-db/global-distribution


## 2.2.3
<!-- staged:2-2-3 -->
# 2.2.3 Configure partition failover solutions
- PPAF prereqs: single-write account + >=1 read region; NoSQL; global Azure region; strong/session/consistent prefix/eventual (bounded staleness future); SDKs .NET 3.62.0, Java 4.79.0, Python 4.16.0, Node 4.7.0, Rust 1.0.0. Business Critical tier pricing. Enable in Features blade.
- Unsupported SDKs can cause failed writes during partition failover; upgrade all clients first.
- Fault simulation via REST/PowerShell script: 10% of partitions (1-10), up to 15 min to start/stop; metric PartitionWriteGlobalStatus.
- PPAF RTO < 3 min P99 vs 15-30 min account-level; SDK enables PPCB + read hedging by default with PPAF.
- PPCB: client-side, 408/5xx thresholds; reads in single-write, reads+writes in multi-write accounts; off by default; .NET env var AZURE_COSMOS_CIRCUIT_BREAKER_ENABLED.
- https://learn.microsoft.com/azure/cosmos-db/how-to-configure-per-partition-automatic-failover
- https://learn.microsoft.com/azure/cosmos-db/per-partition-automatic-failover
- https://learn.microsoft.com/azure/cosmos-db/performance-tips-dotnet-sdk-v3
- https://learn.microsoft.com/azure/reliability/reliability-cosmos-db


## 2.3.1
<!-- staged:2-3-1 -->
# 2.3.1 Optimize query performance — research notes
- Compare Retrieved vs Output Document Count first; composite index helps multi-filter / filter+ORDER BY; one non-equality filter per composite index, last position.
- System functions UPPER/LOWER, GetCurrentDateTime can't use index — normalize on write.
- SDK tips: query plan calls avoided when partition key set; MaxItemCount, MaxConcurrency, continuation tokens; OFFSET cost grows.
- Integrated cache: dedicated gateway, gateway mode, session/eventual only; MaxIntegratedCacheStaleness per request, 0 = bypass; hits 0 RU.
- https://learn.microsoft.com/azure/cosmos-db/troubleshoot-query-performance
- https://learn.microsoft.com/azure/cosmos-db/performance-tips-query-sdk
- https://learn.microsoft.com/azure/cosmos-db/index-policy
- https://learn.microsoft.com/azure/cosmos-db/integrated-cache ; https://learn.microsoft.com/azure/cosmos-db/how-to-configure-integrated-cache


## 2.3.2
<!-- staged:2-3-2 -->
# 2.3.2 Analyze query performance metrics — research notes
- .NET 3.36.0+: FeedResponse.Diagnostics.GetQueryMetrics() -> ServerSideCumulativeMetrics (CumulativeMetrics, PartitionedMetrics, TotalRequestCharge); null for non-query ops.
- Python: populate_query_metrics=True; header x-ms-documentdb-query-metrics via container.client_connection.last_response_headers.
- Compare Retrieved vs Output Document Count first; UPPER() example loaded 60,951 docs / 4.5 s for one continuation.
- Metrics/charge are per page; sum across continuations.
- https://learn.microsoft.com/azure/cosmos-db/query-metrics-performance
- https://learn.microsoft.com/azure/cosmos-db/query-metrics-performance-python
- https://learn.microsoft.com/azure/cosmos-db/query-metrics
- https://learn.microsoft.com/azure/cosmos-db/troubleshoot-query-performance


## 2.3.3
<!-- staged:2-3-3 -->
# 2.3.3 Analyze index performance metrics — research notes
- Index metrics: .NET ≥3.21.0 PopulateIndexMetrics (default false) -> FeedResponse.IndexMetrics; Python ≥4.6.0 populate_index_metrics -> header x-ms-cosmos-index-utilization (only when items returned); Java ≥4.19.0.
- Output: Utilized/Potential Single and Composite indexes; impact score High/Low based on query shape only.
- Utilized = evidence; potential = recommendation; not listed utilized => removing won't affect that query.
- Enable only for troubleshooting (overhead); monitor RU/latency via diagnostic logs.
- Indexing modes consistent/none; lazy legacy. Index transformation online; IndexTransformationProgress via PopulateQuotaInfo.
- https://learn.microsoft.com/azure/cosmos-db/index-metrics
- https://learn.microsoft.com/azure/cosmos-db/index-policy
- https://learn.microsoft.com/azure/cosmos-db/query-metrics-performance-python


## 2.3.4
<!-- staged:2-3-4 -->
# 2.3.4 sources
- Server Side Latency Direct (direct mode) / Gateway (gateway mode) metrics collected by default; filters DatabaseName, CollectionName, OperationType, Region, PublicAPIType; stored procs not logged.
- Insights Latency tab = server-observed, not end-to-end.
- .NET CosmosThresholdOptions via CosmosClientTelemetryOptions; PointOperationLatencyThreshold default 1 s; emits detailed diagnostics when exceeded.
- Python SDK uses std logging; INFO basic; logging_enable=True DEBUG incl. bodies/unredacted headers.
- https://learn.microsoft.com/azure/cosmos-db/monitor-server-side-latency
- https://learn.microsoft.com/dotnet/api/microsoft.azure.cosmos.cosmosthresholdoptions?view=azure-dotnet
- https://learn.microsoft.com/azure/cosmos-db/troubleshoot-python-sdk
- https://learn.microsoft.com/azure/cosmos-db/insights-overview


## 2.3.5
<!-- staged:2-3-5 -->
# 2.3.5 sources
- Alerts on metrics, activity log events, or Log Analytics logs; metric alerts fire when met and again when resolved; active within ~10 min.
- Learn 429 walkthrough: StatusCode dimension, custom value 429, static vs dynamic threshold; 1-5% 429s acceptable if latency OK.
- Common scenarios: key updates (activity log), throughput changes, region failover.
- Dynamic thresholds: avoid Maximum aggregation, Medium/Low sensitivity to reduce noise; also available for log search alerts.
- https://learn.microsoft.com/azure/cosmos-db/create-alerts
- https://learn.microsoft.com/azure/cosmos-db/monitor
- https://learn.microsoft.com/azure/azure-monitor/alerts/alerts-dynamic-thresholds


## 2.3.6
<!-- staged:2-3-6 -->
# 2.3.6 sources
- Resource-specific tables: CDBDataPlaneRequests, CDBQueryRuntimeStatistics, CDBPartitionKeyRUConsumption, CDBPartitionKeyStatistics, CDBControlPlaneRequests; legacy AzureDiagnostics with ResourceProvider/Category filters and _s columns.
- Sample KQL: join on ActivityId; top partition keys by sum(todouble(RequestCharge)); 429 via StatusCode == "429".
- Resource-specific recommended (cost savings); full-text diagnostics logs parameter values (PII).
- https://learn.microsoft.com/azure/cosmos-db/monitor
- https://learn.microsoft.com/azure/cosmos-db/monitor-logs-basic-queries
- https://learn.microsoft.com/azure/cosmos-db/diagnostic-queries
- https://learn.microsoft.com/azure/cosmos-db/monitor-resource-logs


## 2.4.1
<!-- staged:2-4-1 -->
# 2.4.1 Fleet throughput management
- Hierarchy fleet > fleetspace > fleetspace account; accounts across subs/RGs; one account in one fleetspace/fleet. Fleet region doesn't affect account regions.
- Pool optional per fleetspace; dedicated RU/s consumed first, then pool. Autoscale pool: max <= 10x min; min >= 100,000, multiples of 1,000.
- Billing: hourly peak per pool region; idle = minimum. Tier (GeneralPurpose/BusinessCritical) + dataRegions fixed at creation; min/max changeable.
- Same regions + same write tier required; pool not shared across regions. Partition: +5,000 pool, 10,000 total cap.
- Limits: 3,000 accounts/fleetspace, 1,000,000 pool RU/s. Metric FleetspaceAutoscaledThroughput; Capacity Type split.
- https://learn.microsoft.com/en-us/azure/cosmos-db/fleet
- https://learn.microsoft.com/en-us/azure/cosmos-db/fleet-pools
- https://learn.microsoft.com/azure/cosmos-db/how-to-create-fleet
- https://learn.microsoft.com/cli/azure/cosmosdb/fleetspace?view=azure-cli-latest


## 2.4.2
<!-- staged:2-4-2 -->
# 2.4.2 Fleet analytics (preview)
- Preview; NoSQL accounts in the fleet only. Hourly grain; Delta Lake/Parquet star schema (FactRequestHourly, FactResourceUsageHourly, FactAccountHourly, DimResource).
- Destinations: Fabric workspace lakehouse (OneLake default storage, licensed/trial capacity; dedicated workspace recommended) or ADLS Gen2 container (hierarchical namespace).
- Enable: fleet > Monitoring > Fleet analytics > Add destination; then grant shared "Cosmos DB Fleet Analytics" SP Contributor (Fabric workspace) or blob write role via IAM (doc text says "Storage Blob Contributor"). Without grant, no data. First data up to ~1 hour.
- Compare: metrics 1-min/90 days/per account; logs per-request; fleet analytics hourly, fleet-wide, user-defined retention, Fabric SQL/KQL, Power BI/Spark, Fabric alerts.
- https://learn.microsoft.com/azure/cosmos-db/fleet-analytics
- https://learn.microsoft.com/azure/cosmos-db/how-to-enable-fleet-analytics
- https://learn.microsoft.com/azure/cosmos-db/fleet-faq
