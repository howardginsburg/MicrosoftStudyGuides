# DP-800 Domain 2: public research notes

Research date: 2026-12-10. Facts below are paraphrased from the linked Microsoft Learn pages; support and configuration vary by SQL product and version.

## o-2-1-1 - Encryption
- Always Encrypted encrypts selected values in an enabled client; a column encryption key protects data and a column master key in an external trusted store protects that key. Deterministic encryption permits equality operations but leaks equality patterns; randomized encryption offers stronger pattern protection. Secure enclaves add supported confidential operations. It differs from engine-side column encryption and database-at-rest TDE.
- Source: https://learn.microsoft.com/en-us/sql/relational-databases/security/encryption/always-encrypted-database-engine

## o-2-1-2 - Dynamic Data Masking
- Masks change result presentation for readers without UNMASK, not stored data. SELECT and UNMASK are distinct permissions. Masks are not a defense against inference by unrestricted ad hoc query users.
- Source: https://learn.microsoft.com/en-us/sql/relational-databases/security/dynamic-data-masking

## o-2-1-3 - Row-Level Security
- An inline table-valued predicate function and security policy filter rows or block writes. Filter predicates alone do not prevent insertion of a row that subsequently becomes invisible. Check product-specific support for block predicates.
- Source: https://learn.microsoft.com/en-us/sql/relational-databases/security/row-level-security

## o-2-1-4 - Object permissions
- Database principals can receive SELECT and EXECUTE at suitable securable scopes. Test effective permissions and ownership chains; DENY has important exceptions, including column grants overriding object-level DENY.
- Source: https://learn.microsoft.com/en-us/sql/relational-databases/security/permissions-database-engine

## o-2-1-5 - Secure access
- Use Microsoft Entra identities and managed identity where supported instead of embedded passwords. Authentication alone does not grant data access; configure a database user and minimum permissions, and protect the network path.
- Sources: https://learn.microsoft.com/en-us/azure/azure-functions/functions-bindings-azure-sql-trigger ; https://learn.microsoft.com/en-us/sql/relational-databases/security/permissions-database-engine

## o-2-1-6 - Auditing
- Azure SQL auditing sends configured events to Storage, Log Analytics, or Event Hubs. Restrict log access; statement text can contain sensitive data. Failed Entra authentication occurs before database access and is recorded in Entra sign-in logs instead.
- Source: https://learn.microsoft.com/en-us/azure/azure-sql/database/auditing-overview

## o-2-1-7 - Secure model endpoints
- Prefer a managed identity instead of an embedded endpoint secret when the model service supports it; authorize that identity on the target resource and restrict connectivity. Validate supported authentication for the particular model endpoint.
- Azure SQL's external REST procedure can use a managed-identity database-scoped credential; the cited Azure OpenAI example grants the identity Cognitive Services OpenAI User. Restrict execution and credential REFERENCES, trusted destinations and outbound access.
- Source: https://learn.microsoft.com/en-us/sql/relational-databases/system-stored-procedures/sp-invoke-external-rest-endpoint-transact-sql

## o-2-1-8 - Secure API endpoints
- DAB maps entities and role-based actions to a data source; authenticate callers and apply least privilege to actions and fields. API permissions and database access are separate layers. Version 2.0 role inheritance changes effective permissions and must be checked.
- Sources: https://learn.microsoft.com/en-us/azure/data-api-builder/concept/security/authorization ; https://learn.microsoft.com/en-us/azure/data-api-builder/mcp/overview ; https://learn.microsoft.com/en-us/azure/data-api-builder/configuration/runtime

## o-2-2-1 - Database configurations
- Measure CPU, IO and query behavior before sizing; choose compute and storage for the workload, and tune queries and indexes instead of assuming more compute fixes bad access patterns.
- Source: https://learn.microsoft.com/en-us/azure/azure-sql/database/performance-guidance

## o-2-2-2 - Isolation and concurrency
- READ COMMITTED prevents dirty reads; with READ_COMMITTED_SNAPSHOT it provides a statement-level versioned view. SNAPSHOT provides a transaction-level versioned view and needs ALLOW_SNAPSHOT_ISOLATION. SERIALIZABLE prevents phantoms with range protection but reduces concurrency.
- Source: https://learn.microsoft.com/en-us/sql/t-sql/statements/set-transaction-isolation-level-transact-sql

## o-2-2-3 - Query evaluation
- Actual execution plans show runtime behavior; DMVs provide live or cached views. Query Store retains query, plan and runtime history. Azure SQL Query Performance Insight uses Query Store and presents leading resource-consuming queries, not every query.
- Sources: https://learn.microsoft.com/en-us/sql/relational-databases/performance/monitoring-performance-by-using-the-query-store ; https://learn.microsoft.com/en-us/azure/azure-sql/database/query-performance-insight-use

## o-2-2-4 - Blocking and deadlocks
- Follow blocking_session_id to a head blocker and inspect its transaction, including sleeping sessions. A deadlock is a cycle; SQL Server chooses a victim and returns error 1205. Inspect deadlock events, shorten transactions, standardize access order, and retry appropriately.
- Sources: https://learn.microsoft.com/en-us/troubleshoot/sql/database-engine/performance/understand-resolve-blocking ; https://learn.microsoft.com/en-us/sql/relational-databases/sql-server-deadlocks-guide

## o-2-3-1 - Testing
- Build validates model syntax and references for a target platform; it does not prove runtime business behavior. Deploy to an isolated test database and exercise procedures, permissions and integration paths, including failure cases.
- Source: https://learn.microsoft.com/en-us/sql/tools/sql-database-projects/sql-database-projects

## o-2-3-2 - Reference data
- Version small static-data scripts alongside schema and run repeatable, idempotent post-deployment scripts. Pre/post scripts are packaged in the dacpac but aren't validated as part of the database object model.
- Source: https://learn.microsoft.com/en-us/sql/tools/sql-database-projects/concepts/pre-post-deployment-scripts

## o-2-3-3 - SQL project model
- SDK-style projects use Microsoft.Build.Sql; dotnet build validates the model and produces a dacpac. Target platform controls valid syntax and feature availability. SDK-style projects use default SQL file globbing.
- Source: https://learn.microsoft.com/en-us/sql/tools/sql-database-projects/sql-database-projects

## o-2-3-4 - Source control
- Track the SQL project and object definitions in source control; use a reproducible build artifact and pull request validation for reviewed schema changes.
- Sources: https://learn.microsoft.com/en-us/sql/tools/sql-database-projects/sql-database-projects ; https://learn.microsoft.com/en-us/azure/devops/repos/git/branch-policies ; https://learn.microsoft.com/en-us/azure/devops/pipelines/security/secrets

## o-2-3-5 - Branches and conflicts
- Feature branches isolate changes; pull requests enable review and build validation. Resolve conflicting object definitions against the intended model, then rebuild and retest.
- Source: https://learn.microsoft.com/en-us/azure/devops/repos/git/branch-policies

## o-2-3-6 - Secrets
- Prefer managed identity or a suitable service connection; otherwise use protected secrets such as Key Vault-backed variables. Do not commit credentials, echo them, or rely on log masking as a guarantee.
- Source: https://learn.microsoft.com/en-us/azure/devops/pipelines/security/secrets

## o-2-3-7 - Schema drift
- Compare the intended dacpac model with the live target and review differences before publishing. A project models desired state; a deployment compares source and target and may generate destructive changes depending on options.
- DriftReport compares a registered database to its registered baseline, while DeployReport describes the changes a publish would make.
- Source: https://learn.microsoft.com/en-us/sql/tools/sqlpackage/sqlpackage-deploy-drift-report

## o-2-3-8 - Update and deploy
- Change the declarative object definition, build, review the publish plan and deploy the dacpac using SqlPackage. The publish operation computes an update for the existing target rather than blindly executing all CREATE statements.
- Sources: https://learn.microsoft.com/en-us/sql/tools/sql-database-projects/sql-database-projects ; https://learn.microsoft.com/en-us/sql/tools/sqlpackage/sqlpackage-deploy-drift-report

## o-2-3-9 - Pipeline controls
- Require branch policies and build validation, and place approvals and checks on protected deployment resources. Reviewers can be assigned by path. Keep application authorization tables and deployment identities under reviewed least-privilege control; the blueprint's phrase 'authentication tables' is ambiguous.
- Sources: https://learn.microsoft.com/en-us/azure/devops/repos/git/branch-policies ; https://learn.microsoft.com/en-us/azure/devops/pipelines/process/approvals

## o-2-4-1 - DAB configuration
- DAB uses JSON configuration for data source, runtime and entities. Expose only intended objects; keep connection credentials outside source control.
- Sources: https://learn.microsoft.com/en-us/azure/data-api-builder/overview ; https://learn.microsoft.com/en-us/azure/data-api-builder/configuration/entities ; https://learn.microsoft.com/en-us/azure/data-api-builder/mcp/overview ; https://learn.microsoft.com/en-us/azure/devops/pipelines/security/secrets

## o-2-4-2 - DAB entities and query behavior
- DAB supports filtering, ordering, pagination and field selection; REST supports in-memory caching. GraphQL uses first and after for cursor paging and filter expressions. Evaluate cache staleness and access boundaries.
- DAB also documents caching at two levels in newer versions; SQL session-context enabled sources bypass response caching. Global and entity cache settings both matter.
- Sources: https://learn.microsoft.com/en-us/azure/data-api-builder/configuration/runtime ; https://learn.microsoft.com/en-us/azure/data-api-builder/concept/api/graphql

## o-2-4-3 - REST and GraphQL endpoints
- DAB can expose REST and GraphQL simultaneously. GraphQL uses a POST to the GraphQL endpoint with a selection set; entity permissions determine available operations.
- Sources: https://learn.microsoft.com/en-us/azure/data-api-builder/overview ; https://learn.microsoft.com/en-us/azure/data-api-builder/concept/api/graphql ; https://learn.microsoft.com/en-us/azure/data-api-builder/concept/api/rest ; https://learn.microsoft.com/en-us/azure/data-api-builder/configuration/runtime

## o-2-4-4 - Database objects and relationships
- Configure entities for tables, views or stored procedures. Relationships are declared or inferred as supported to permit GraphQL navigation; role permissions still apply. Stored procedure actions use execute rather than table CRUD.
- Sources: https://learn.microsoft.com/en-us/azure/data-api-builder/configuration/entities ; https://learn.microsoft.com/en-us/azure/data-api-builder/concept/api/relationships

## o-2-4-5 - DAB deployment
- DAB is stateless and can run in containers or other hosts, including Azure Container Apps and App Service. Deliver configuration and identity separately from secrets; test connectivity, health and authorization on the target host.
- Sources: https://learn.microsoft.com/en-us/azure/data-api-builder/overview ; https://learn.microsoft.com/en-us/azure/devops/pipelines/security/secrets

## o-2-4-6 - Azure Monitor
- Application Insights collects application telemetry using supported instrumentation, including OpenTelemetry; Log Analytics queries collected logs. Diagnostic settings route supported resource data to destinations; configure alerts, access and retention.
- Sources: https://learn.microsoft.com/en-us/azure/azure-monitor/app/app-insights-overview ; https://learn.microsoft.com/en-us/azure/data-api-builder/configuration/runtime

## o-2-4-7 - Change handling
- CDC captures row changes asynchronously for downstream consumers; Change Tracking records changed keys and operations for synchronization, not each intermediate value. Azure SQL Functions trigger polls Change Tracking, batches changes per row and requires retention and retry planning.
- CES streams change CloudEvents to Event Hubs or Fabric Eventstream; it is in preview and platform prerequisites vary. Logic Apps SQL connector triggers can orchestrate workflows; Standard built-in SQL triggers require Change Tracking.
- Sources: https://learn.microsoft.com/en-us/azure/azure-sql/database/change-data-capture-overview ; https://learn.microsoft.com/en-us/sql/relational-databases/track-changes/about-change-tracking-sql-server ; https://learn.microsoft.com/en-us/azure/azure-functions/functions-bindings-azure-sql-trigger ; https://learn.microsoft.com/en-us/sql/relational-databases/track-changes/change-event-streaming/overview ; https://learn.microsoft.com/en-us/azure/connectors/connectors-create-api-sqlazure

## 2.3.1
<!-- staged:2-3-1 -->
# 2.3.1 Testing strategy
- SQL project build validates references + target-platform syntax, outputs .dacpac; optional code analysis during build. Pipeline: build once, publish artifact, deploy same artifact.
- SSDT SQL Server unit tests: own test project, test conditions, negative tests (expected failure), auto-generated stubs for procs/functions/triggers.
- Azure SQL Database container (preview) runs the Azure SQL DB engine locally for dev/test/CI; not for production.
- SQL Database Projects extension can publish to a new local dev container (Docker).
- https://learn.microsoft.com/sql/tools/sql-database-projects/sql-projects-automation
- https://learn.microsoft.com/sql/ssdt/verifying-database-code-by-using-sql-server-unit-tests
- https://learn.microsoft.com/azure/azure-sql/database/azure-sql-database-container-quickstart
- https://learn.microsoft.com/sql/tools/sql-database-projects/get-started


## 2.3.2
<!-- staged:2-3-2 -->
# 2.3.2 Reference/static data
- One PreDeploy and one PostDeploy item per .sqlproj; chain additional files with SQLCMD :r; exclude included files via Build Remove (+ None Include in SDK-style to keep visible).
- Scripts are in the dacpac but not compiled/validated with the model; plan computed before pre-deploy runs; post-deploy runs after plan; both run every deployment.
- Rename .dacpac to .zip to inspect combined scripts.
- Idempotent MERGE from VALUES keyed on stable ids (general T-SQL practice).
- https://learn.microsoft.com/sql/tools/sql-database-projects/concepts/pre-post-deployment-scripts
- https://learn.microsoft.com/sql/tools/sql-database-projects/sql-database-projects


## 2.3.3
<!-- staged:2-3-3 -->
# 2.3.3 Build/validate SQL projects
- Build validates object references + syntax vs target platform (DSP); outputs .dacpac (bin/Debug default); warnings don't fail build.
- DSP values: Sql160 (2022), Sql170 (2025), SqlAzureV12 (Azure SQL DB), SqlDbFabric (Fabric SQL DB, preview). Target platform checked at publish; AllowIncompatiblePlatform overrides. /p:DSP= on dotnet build. No separate Managed Instance value is listed.
- SDK-style Microsoft.Build.Sql: .NET 8 cross-platform, NuGet package references, default .sql globbing; VS Code extension format; VS 2022 SDK-style preview; VS 2026 original format only.
- Code analysis: RunSqlCodeAnalysis, SqlCodeAnalysisRules (+! = error), StaticCodeAnalysis.SuppressMessages.xml, custom rule packages via PackageReference.
- Properties: DacVersion default 1.0.0.0, DefaultSchema dbo, TreatTSqlWarningsAsErrors.
- https://learn.microsoft.com/sql/tools/sql-database-projects/concepts/target-platform
- https://learn.microsoft.com/sql/tools/sql-database-projects/concepts/project-properties
- https://learn.microsoft.com/sql/tools/sql-database-projects/concepts/sql-code-analysis/sql-code-analysis
- https://learn.microsoft.com/sql/tools/sql-database-projects/concepts/package-references
- https://learn.microsoft.com/sql/ssdt/sql-server-data-tools-sdk-style


## 2.3.4
<!-- staged:2-3-4 -->
# 2.3.4 Source control for SQL projects
- Declarative: each object created once in its own file; dacpac output in bin/Debug (build artifact, exclude bin/obj).
- VS Code SQL Database Projects extension: build, publish, Publish to GitHub via Source Control view.
- Fabric SQL database Git integration: workspace-level, one branch per workspace, Azure DevOps or GitHub; tenant setting required. Commit = live DB -> SQL project in repo; Update = project build + SqlPackage publish (fails on syntax/unsupported features). Fabric generates/overwrites project file. Branch out to new workspace; "Uncommitted" after update -> commit back.
- One-object-per-file and schema/object-type folder layout = common practice (default globbing in SDK-style).
- https://learn.microsoft.com/fabric/database/sql/source-control
- https://learn.microsoft.com/sql/tools/sql-database-projects/tutorials/create-deploy-sql-project
- https://learn.microsoft.com/sql/tools/sql-database-projects/sql-database-projects


## 2.3.5
<!-- staged:2-3-5 -->
# 2.3.5 sources
- Refactor log (.refactorlog XML, <RefactorLog Include> in .sqlproj) records rename/move-schema intent; packaged into dacpac as refactor.xml; deploy emits sp_rename-style rename; applied ops tracked by GUID key in [dbo].[__RefactorLog].
- Deleting the refactor log loses history -> drop/create and possible data loss on databases without the renames applied.
- CI: dotnet build validates syntax/references and produces dacpac; build once, deploy same artifact across environments.
- https://learn.microsoft.com/sql/tools/sql-database-projects/concepts/refactor-overview?view=sql-server-ver17
- https://learn.microsoft.com/sql/ssdt/how-to-use-rename-and-refactoring-to-make-changes-to-your-database-objects?view=sql-server-ver17
- https://learn.microsoft.com/sql/tools/sql-database-projects/sql-projects-automation?view=sql-server-ver17
- https://learn.microsoft.com/en-us/azure/devops/repos/git/branch-policies


## 2.3.6
<!-- staged:2-3-6 -->
# 2.3.6 sources
- GitHub: azure/login OIDC needs client/tenant/subscription IDs (store as secrets); environment secrets gated by required reviewers; sql-action deploys dacpac/sqlproj, supports SQL, Entra, service principal auth; adds temp firewall rule with azure/login.
- Tutorial stores connection string in repo secret SQL_CONNECTION_STRING; environment approval recommended.
- Azure Pipelines SqlAzureDacpacDeployment / SqlPackage actions (Publish, DeployReport, Script).
- https://learn.microsoft.com/azure/azure-sql/database/connect-github-actions-sql-db?view=azuresql
- https://learn.microsoft.com/sql/tools/sql-database-projects/sql-projects-automation?view=sql-server-ver17
- https://learn.microsoft.com/sql/tools/sql-database-projects/tutorials/create-deploy-sql-project?view=sql-server-ver17
- https://learn.microsoft.com/azure/devops/pipelines/targets/azure-sqldb?view=azure-devops


## 2.3.7
<!-- staged:2-3-7 -->
# 2.3.7 sources
- BlockWhenDriftDetected: default True; blocks update when DB schema no longer matches its registration; only effective if previously deployed with RegisterDataTierApplication.
- DriftReport = changes since registration; DeployReport = XML of changes a publish would make; Script = T-SQL plan; Extract = dacpac from live DB.
- Approach: DeployReport with last-deployed dacpac as source detects drift without registration.
- https://learn.microsoft.com/sql/tools/sqlpackage/sqlpackage-deploy-drift-report?view=sql-server-ver17
- https://learn.microsoft.com/sql/tools/sqlpackage/sqlpackage-script?view=sql-server-ver17
- https://learn.microsoft.com/dotnet/api/microsoft.sqlserver.dac.dacdeployoptions.blockwhendriftdetected?view=sql-dacfx-162


## 2.3.8
<!-- staged:2-3-8 -->
# 2.3.8 sources
- Publish profile options: BlockOnPossibleDataLoss default True (blocks even if no data; False can still fail at execution), DropObjectsNotInSource default False, AllowIncompatiblePlatform default False; /p: overrides.
- Actions: Publish applies; Script = T-SQL plan; DeployReport = XML; build once deploy same dacpac across environments.
- Pre/post-deployment scripts run every deployment (before/after plan) -> idempotent.
- sql-action@v2 deploys .dacpac/.sqlproj/.sql; temp firewall rule with azure/login; Azure Pipelines Azure SQL database deployment task.
- Fabric: SqlPackage/publish profiles can target SQL database in Fabric; Fabric defaults may differ from SqlPackage defaults.
- https://learn.microsoft.com/sql/tools/sql-database-projects/concepts/publish-profiles?view=sql-server-ver17
- https://learn.microsoft.com/sql/tools/sqlpackage/sqlpackage-publish?view=sql-server-ver17
- https://learn.microsoft.com/sql/tools/sql-database-projects/concepts/pre-post-deployment-scripts?view=sql-server-ver17
- https://learn.microsoft.com/sql/tools/sql-database-projects/sql-projects-automation?view=sql-server-ver17
- https://learn.microsoft.com/azure/devops/pipelines/targets/azure-sqldb?view=azure-devops


## 2.3.9
<!-- staged:2-3-9 -->
# 2.3.9 deployment pipeline controls
- Approvals/checks are set on resources (environments, service connections, pools, variable groups, secure files) in the UI, not YAML; evaluated before each stage; rejection/timeout = stage doesn't run.
- Check types: manual approval, branch control (allowed + protected branches), business hours, required template, invoke function/REST.
- Branch policies: min reviewers, build validation, status checks, automatically included reviewers (path filter, Required/Optional), allow self-approval per policy; bypass users see advisory status.
- `az repos policy required-reviewer create --path-filter ...`, `az repos policy approver-count create`.
- https://learn.microsoft.com/en-us/azure/devops/pipelines/process/approvals
- https://learn.microsoft.com/en-us/azure/devops/repos/git/branch-policies
- https://learn.microsoft.com/en-us/azure/devops/pipelines/security/resources
- https://learn.microsoft.com/en-us/azure/devops/repos/git/secure-repositories-pull-requests


## 2.4.1
<!-- staged:2-4-1 -->
# 2.4.1 DAB configuration files
- Top-level: $schema, data-source (database-type, connection-string, options), runtime (rest/graphql/mcp/host/cache), entities.
- database-type mssql = SQL Server (2016+), Azure SQL DB, Azure SQL MI, SQL in Fabric; dwsql = Fabric Warehouse/SQL endpoint/Synapse.
- options.set-session-context (mssql) sends JWT claims to SESSION_CONTEXT; health check settings; user-delegated-auth (OBO, mssql).
- Secrets: @env('VAR') or .env file; managed identity via Authentication=Active Directory Managed Identity (+User Id for UAMI).
- Retry: exponential backoff 2/4/8/16/32 s.
- CLI: dab init / add / update / configure / validate / start.
- https://learn.microsoft.com/en-us/azure/data-api-builder/configuration/data-source
- https://learn.microsoft.com/en-us/azure/data-api-builder/overview


## 2.4.2
<!-- staged:2-4-2 -->
# 2.4.2 DAB entities: caching, pagination, filtering
- REST keywords: $select, $filter, $orderby, $first, $after; paths/params case-sensitive; nextLink carries $after (relative if next-link-relative=true).
- Pagination: default-page-size 100, max-page-size 100,000; -1 = max; 0/<-1/>max = error (400 REST). Keyset pagination.
- GraphQL: first, after, filter, orderBy; response hasNextPage/endCursor.
- Entity cache: enabled (default false), ttl-seconds (inherits runtime.cache, default 5), level L1 | L1L2 (default L1L2, DAB 2.0+).
- Searching = filter predicates (contains/startsWith/endsWith); full-text/vector via procedure.
- https://learn.microsoft.com/en-us/azure/data-api-builder/configuration/entities
- https://learn.microsoft.com/en-us/azure/data-api-builder/concept/rest/overview
- https://learn.microsoft.com/en-us/azure/data-api-builder/keywords/after-rest
- https://learn.microsoft.com/en-us/azure/data-api-builder/keywords/first-graphql
- https://learn.microsoft.com/en-us/azure/data-api-builder/configuration/runtime


## 2.4.3
<!-- staged:2-4-3 -->
# 2.4.3 DAB REST/GraphQL endpoints
- runtime.rest: enabled (true), path (/api), request-body-strict (true). runtime.graphql: enabled, path (/graphql; multi-segment in 2.1+), allow-introspection (true), depth-limit, multiple-mutations.create.enabled (false).
- Entity rest: enabled (true), path (default entity name), methods (stored procs only, default POST). Entity graphql: enabled, type (string or singular/plural), operation (query|mutation, default mutation) for procs.
- Procs: source.type stored-procedure, execute action, GraphQL field execute{Entity}.
- OpenAPI v3 doc at GET /{rest-path}/openapi, permission-aware (2.0+); Swagger UI in development mode.
- REST paths/params case-sensitive; PascalCase singular entity names recommended.
- https://learn.microsoft.com/en-us/azure/data-api-builder/configuration/runtime
- https://learn.microsoft.com/en-us/azure/data-api-builder/configuration/entities
- https://learn.microsoft.com/en-us/azure/data-api-builder/concept/rest/openapi
- https://learn.microsoft.com/en-us/azure/data-api-builder/concept/graphql/stored-procedures


## 2.4.4
<!-- staged:2-4-4 -->
# 2.4.4 sources
- source.type: table | view | stored-procedure (required). Views need key-fields (deprecated in DAB 2.0 in favor of fields[].primary-key; can't coexist).
- Procedures: execute action; parameters array (DAB 2.0; dictionary format deprecated); graphql.operation query|mutation, default mutation; field prefixed "execute"; first result set only; no pagination/filter/relationships; rest.methods for verbs.
- Relationships: target.entity + cardinality one|many; source/target fields optional with FK inference; linking.object + linking.source/target.fields for M:N; reciprocal for reverse; GraphQL only; same config file; one hop; names must not collide with fields.
- https://learn.microsoft.com/azure/data-api-builder/configuration/entities#source-entity-name-entities
- https://learn.microsoft.com/azure/data-api-builder/concept/graphql/relationships
- https://learn.microsoft.com/azure/data-api-builder/concept/graphql/stored-procedures
- https://learn.microsoft.com/azure/data-api-builder/concept/graphql/views


## 2.4.5
<!-- staged:2-4-5 -->
# 2.4.5 sources
- Image mcr.microsoft.com/azure-databases/data-api-builder; target port 5000; custom image with dab-config.json or mounted config; health returns "healthy".
- Container Apps CLI: --system-assigned, secret set, --set-env-vars DATABASE_CONNECTION_STRING=secretref:...; also ACI, App Service, SWA database connections (preview).
- DAB uses its own service identity (no user token pass-through). MI connection string: Authentication=Active Directory Managed Identity (+User Id=client id for UAMI). CREATE USER ... FROM EXTERNAL PROVIDER + least roles.
- @env('VAR'); dab-config.<Env>.json selected by DAB_ENVIRONMENT. host.mode production vs development.
- https://learn.microsoft.com/azure/data-api-builder/deployment/azure-container-apps
- https://learn.microsoft.com/azure/data-api-builder/tutorial-deploy-container-app-cli
- https://learn.microsoft.com/azure/data-api-builder/concept/security/authenticate-entra
- https://learn.microsoft.com/azure/data-api-builder/concept/config/environments


## 2.4.6
<!-- staged:2-4-6 -->
# 2.4.6 sources
- DAB: runtime.telemetry.application-insights {enabled, connection-string via @env}; empty string + enabled => startup error; dab add-telemetry (not dab configure); open-telemetry {enabled, endpoint, service-name, exporter-protocol grpc}.
- App Insights connection string via APPLICATIONINSIGHTS_CONNECTION_STRING env var recommended for production; OTEL_SERVICE_NAME.
- Azure SQL: diagnostic settings route resource log categories (SQLInsights, AutomaticTuning, QueryStore*, Errors, Deadlocks, Blocks, Timeouts, DatabaseWaitStatistics) + Basic metrics to Log Analytics / storage / Event Hubs; metric vs log search alerts + action groups (general Azure Monitor knowledge).
- https://learn.microsoft.com/azure/data-api-builder/concept/monitor/application-insights
- https://learn.microsoft.com/azure/data-api-builder/command-line/dab-add-telemetry
- https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-configuration


## 2.4.7
<!-- staged:2-4-7 -->
# 2.4.7 sources
- CES (preview): SQL Server 2025, Azure SQL DB (all tiers incl. Hyperscale), Azure SQL MI (SQL Server 2025 / Always-up-to-date update policy), SQL database in Fabric (no Entra auth/xEvent debugging). Streams CloudEvents (JSON or Avro) with schema/old/new values to Event Hubs or Fabric Eventstream. Needs full recovery model, db_owner/CONTROL; SQL Server 2025 needs PREVIEW_FEATURES DSC. Steps: master key + DSC → sp_enable_event_stream → sp_create_event_stream_group (destination ns.servicebus.windows.net:9093/hub, partition_key_scheme None/StreamGroup/Table/Column, max msg 256 KB) → add tables. AMQP deprecated Aug 15 2026.
- CT: synchronous, keys + operation, default retention 2 days, needs PK. CDC: async log reader, before/after images, all vs net changes, default retention 3 days.
- Functions SQL trigger polls CT, az_func lease tables. Logic Apps built-in SQL trigger uses CT; managed connector triggers need IDENTITY/ROWVERSION (from general knowledge of connector docs).
- https://learn.microsoft.com/sql/relational-databases/track-changes/change-event-streaming/overview?view=sql-server-ver17
- https://learn.microsoft.com/sql/relational-databases/track-changes/change-event-streaming/configure?view=sql-server-ver17
- https://learn.microsoft.com/en-us/azure/azure-functions/functions-bindings-azure-sql-trigger
