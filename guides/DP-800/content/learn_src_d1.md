# DP-800 Domain 1: Microsoft Learn research

Research date: 2026-12-10. Scope: the official DP-800 study guide's first domain, including the three AI-tool bullets following the supplied excerpt. Examples and questions in the guide are original. Platform, update policy, compatibility level, and preview status matter; consult the applicable product view before deploying.

## o-1-1-1: Tables and indexes
- Choose column types, precision, nullability and length to fit data. Rowstore indexes favor selective seeks; clustered columnstore stores the table in column-oriented segments for large analytical scans. Nonclustered columnstore adds an analytical copy to a rowstore table, with storage and write costs.
Sources: <https://learn.microsoft.com/en-us/sql/relational-databases/tables/tables>; <https://learn.microsoft.com/en-us/sql/relational-databases/indexes/columnstore-indexes-overview>

## o-1-1-2: Specialized tables
- Memory-optimized tables use memory-resident rows; durable is the default, while non-durable data is lost at restart. Temporal tables retain row versions in a history table and support `FOR SYSTEM_TIME AS OF`. External tables reference external data without importing it when created. Ledger uses externally protected digests to detect tampering. Graph nodes and edges represent entities and directed relationships.
- Ledger, memory optimization, external data sources, and graph features have different product support. Fabric SQL database graph node and edge tables do not mirror to OneLake; its external-table data virtualization is documented as preview.
Sources: <https://learn.microsoft.com/en-us/sql/relational-databases/in-memory-oltp/introduction-to-memory-optimized-tables>; <https://learn.microsoft.com/en-us/sql/relational-databases/tables/temporal-tables>; <https://learn.microsoft.com/en-us/sql/relational-databases/security/ledger/ledger-overview>; <https://learn.microsoft.com/en-us/sql/relational-databases/graphs/sql-graph-overview>; <https://learn.microsoft.com/en-us/sql/t-sql/statements/create-external-table-transact-sql>

## o-1-1-3: JSON columns and indexes
- Text JSON can be validated with `ISJSON`; a computed `JSON_VALUE` column can be indexed, preferably cast to an appropriate bounded type. A native `json` column can use a JSON index on supported recent platforms. Confirm product/version and index restrictions.
Sources: <https://learn.microsoft.com/en-us/sql/relational-databases/json/index-json-data>

## o-1-1-4: Constraints
- A primary key uniquely identifies each row and disallows NULL. A foreign key enforces relationships but does not automatically create an index on its referencing columns. UNIQUE enforces uniqueness; CHECK rejects false conditions, while DEFAULT supplies an omitted value. CHECK does not replace NOT NULL.
Sources: <https://learn.microsoft.com/en-us/sql/relational-databases/tables/primary-and-foreign-key-constraints>; <https://learn.microsoft.com/en-us/sql/relational-databases/tables/tables>

## o-1-1-5: Sequences
- A sequence is independent of a table, can be shared, and can supply values before insert. Values are consumed outside the transaction and can have gaps after rollback, unused allocation or cache loss; add a unique constraint when uniqueness is required.
Sources: <https://learn.microsoft.com/en-us/sql/relational-databases/sequence-numbers/sequence-numbers>

## o-1-1-6: Partitioning
- A partition function defines boundaries and LEFT/RIGHT membership; a scheme maps partitions to filegroups. Aligned indexes enable efficient partition switching subject to other requirements. Predicates on the partitioning column can enable elimination; partitioning alone does not ensure faster queries. Azure SQL Database and Fabric SQL database use PRIMARY only.
Sources: <https://learn.microsoft.com/en-us/sql/relational-databases/partitions/partitioned-tables-and-indexes>

## o-1-2-1: Views
- A regular view stores a query definition and provides a virtual relational interface. An indexed view is materialized using a unique clustered index and has additional requirements and maintenance cost.
Sources: <https://learn.microsoft.com/en-us/sql/relational-databases/views/views>

## o-1-2-2: Scalar functions
- Scalar UDFs return one value and can be called in expressions. Transact-SQL UDFs have restrictions on side effects and TRY/CATCH. Scalar UDF inlining is conditional; check the target and actual plan.
Sources: <https://learn.microsoft.com/en-us/sql/relational-databases/user-defined-functions/user-defined-functions>

## o-1-2-3: Table-valued functions
- An inline TVF returns a single SELECT as a table and can take parameters. It can participate in joins or APPLY. Multistatement TVF availability varies by platform.
Sources: <https://learn.microsoft.com/en-us/sql/relational-databases/user-defined-functions/user-defined-functions>

## o-1-2-4: Stored procedures
- Procedures can accept parameters, execute multiple operations, return result sets and output parameters. Parameterization helps prevent injection, but unsafe dynamic SQL remains unsafe. Grant EXECUTE using an appropriately designed security context.
Sources: <https://learn.microsoft.com/en-us/sql/relational-databases/stored-procedures/stored-procedures-database-engine>

## o-1-2-5: Triggers
- DML triggers execute for statements, not separately per row. `inserted` and `deleted` can contain many rows. AFTER executes after successful constraints; INSTEAD OF replaces the triggering action. Prefer declarative constraints for rules they can enforce.
Sources: <https://learn.microsoft.com/en-us/sql/relational-databases/triggers/dml-triggers>

## o-1-3-1: Common table expressions
- A CTE is scoped to the next statement and is not guaranteed to be materialized. A recursive CTE uses an anchor and recursive member, with `UNION ALL` between them; `MAXRECURSION` can bound recursion. Product support differs.
Sources: <https://learn.microsoft.com/en-us/sql/t-sql/queries/with-common-table-expression-transact-sql>

## o-1-3-2: Window functions
- `OVER` partitions and orders rows for a calculation without collapsing them. ROWS frames count physical rows in window order; RANGE CURRENT ROW includes peers. An outer ORDER BY controls presentation separately. Add a tie-breaker for deterministic row ordering.
Sources: <https://learn.microsoft.com/en-us/sql/t-sql/queries/select-over-clause-transact-sql>

## o-1-3-3: JSON functions
- JSON_OBJECT and JSON_ARRAY construct values; JSON_ARRAYAGG aggregates input rows. JSON_VALUE extracts a scalar; OPENJSON converts JSON to a rowset. JSON_CONTAINS tests containment; current documentation requires an explicit path and says it is not supported in Fabric Data Warehouse.
Sources: <https://learn.microsoft.com/en-us/sql/t-sql/functions/json-functions-transact-sql>; <https://learn.microsoft.com/en-us/sql/t-sql/functions/json-contains-transact-sql>

## o-1-3-4: Regular expressions
- REGEXP_LIKE tests a pattern, REPLACE transforms, SUBSTR extracts, INSTR locates, COUNT counts, MATCHES returns match rows, and SPLIT_TO_TABLE returns segments. SQL Server regex functions start with SQL Server 2025; REGEXP_LIKE requires compatibility level 170. Fabric Warehouse scalar functions are preview and table-valued regex functions are unavailable according to the retrieved page.
Sources: <https://learn.microsoft.com/en-us/sql/t-sql/functions/regular-expressions-functions-transact-sql>; <https://learn.microsoft.com/en-us/sql/t-sql/functions/regexp-like-transact-sql>

## o-1-3-5: Fuzzy matching
- EDIT_DISTANCE counts edits; smaller is closer. EDIT_DISTANCE_SIMILARITY returns an integer from 0 to 100 with 100 exact. JARO_WINKLER_DISTANCE is a float distance favoring shared prefixes; smaller indicates a closer match. Evaluate thresholds using labeled examples, not as identity proof. SQL Server 2025 CU11 changes release status; check product support.
Sources: <https://learn.microsoft.com/en-us/sql/t-sql/functions/edit-distance-transact-sql>; <https://learn.microsoft.com/en-us/sql/t-sql/functions/edit-distance-similarity-transact-sql>; <https://learn.microsoft.com/en-us/sql/t-sql/functions/jaro-winkler-distance-transact-sql>

## o-1-3-6: Graph MATCH
- MATCH searches directed paths among node and edge aliases in a SELECT WHERE clause. Reverse arrows reverse relationship direction. Use distinct edge aliases for repeated hops; SHORTEST_PATH supports arbitrary-length traversal on supported versions.
Sources: <https://learn.microsoft.com/en-us/sql/t-sql/queries/match-sql-graph>

## o-1-3-7: Correlated queries
- A correlated subquery references an outer row; EXISTS tests whether matching rows exist, and NOT EXISTS tests absence. The optimizer may transform the logical expression into a different physical plan. Qualify columns to avoid accidental outer references.
Sources: <https://learn.microsoft.com/en-us/sql/relational-databases/performance/subqueries>

## o-1-3-8: Error handling
- TRY/CATCH handles many execution errors but not every compile or connection-terminating error. Inside CATCH, ERROR_* exposes details and THROW can propagate; XACT_STATE -1 means the transaction is uncommittable and must be rolled back, 0 means no active transaction, 1 means committable.
Sources: <https://learn.microsoft.com/en-us/sql/t-sql/language-elements/try-catch-transact-sql>

## o-1-4-1: AI security
- Prompts, grounding, and responses can be processed by the AI service. Fabric Copilot honors the user's permissions; cross-geo processing is separately controlled. Review generated queries, avoid unnecessary secrets, and treat external tool output as untrusted. MCP client terms can differ from Fabric's.
Sources: <https://learn.microsoft.com/en-us/fabric/get-started/copilot-privacy-security>; <https://learn.microsoft.com/en-us/fabric/data-science/data-agent-mcp-server>

## o-1-4-2: Enable Copilot
- GitHub Copilot in Visual Studio requires its component and a signed-in GitHub account with access. Fabric Copilot has separate tenant, supported paid capacity, workspace, access and region requirements; delegated capacity settings and cross-geo policy may also matter.
Sources: <https://learn.microsoft.com/en-us/visualstudio/ide/visual-studio-github-copilot-install-and-states>; <https://learn.microsoft.com/en-us/fabric/fundamentals/copilot-enable-fabric>

## o-1-4-3: Model and MCP tool options
- In an MCP-capable chat client, configure an approved server, select appropriate enabled tools, and inspect approval requests. Different clients and models expose different tool and model choices; an MCP tool is distinct from the model. Visual Studio documents agent mode and tool selection.
Sources: <https://learn.microsoft.com/en-us/visualstudio/ide/mcp-servers>; <https://learn.microsoft.com/en-us/fabric/data-science/data-agent-mcp-server>

## o-1-4-4: Instruction files
- Repository-wide `.github/copilot-instructions.md` supplies guidance; targeted `.github/instructions/*.instructions.md` files may use `applyTo` globs. Verify the client setting and response references to confirm instructions were applied; instructions are guidance, not an authorization boundary.
Sources: <https://learn.microsoft.com/en-us/visualstudio/ide/copilot-chat-context>

## o-1-4-5: SQL and Fabric MCP endpoints
- A client connects to a server by supported transport, authenticates, initializes, lists tools and invokes one. Microsoft SQL MCP Server uses Data API builder (DAB): configure the SQL connection, exposed entities and role permissions; start HTTP and connect its MCP URL, or let the client start DAB via stdio. The documented local quickstart uses an anonymous development role, not a production security model. SQL MCP Server exposes configured operations, not arbitrary NL2SQL.
- A published Fabric data agent can expose an HTTP MCP tool grounded in a lakehouse it can access. It is not a raw lakehouse endpoint. Review permissions and returned data's downstream handling.
Sources: <https://learn.microsoft.com/en-us/azure/data-api-builder/mcp/quickstart-visual-studio-code>; <https://learn.microsoft.com/en-us/azure/data-api-builder/mcp/overview>; <https://learn.microsoft.com/en-us/fabric/data-science/data-agent-mcp-server>

## 1.1.1
<!-- staged:1-1-1 -->
# 1.1.1 sources
- CCI: DW fact tables / IoT append; ~10x compression; add B-tree NCIs for seeks, PK/FK, updates.
- NCCI on rowstore: OLTP + analytics (real-time operational analytics); one per table; filtered NCCI on warm data.
- Ordered CCI (ORDER clause) in SQL Server 2025, Azure SQL DB, SQL MI (AUTD), SQL database in Fabric.
- Constraints always enforced by rowstore indexes; NCCI cannot include (max) LOB types; no page/row compression with columnstore.
- https://learn.microsoft.com/en-us/sql/relational-databases/indexes/columnstore-indexes-overview
- https://learn.microsoft.com/en-us/sql/relational-databases/indexes/columnstore-indexes-design-guidance
- https://learn.microsoft.com/en-us/sql/relational-databases/sql-server-index-design-guide
- https://learn.microsoft.com/en-us/sql/t-sql/statements/create-columnstore-index-transact-sql


## 1.1.2
<!-- staged:1-1-2 -->
# 1.1.2 sources
- Fabric SQL database: in-memory, ledger, ledger history, Always Encrypted tables can't be created; temporal history, graph, external, in-memory tables not mirrored to OneLake.
- Ledger: updatable (history table + ledger view) vs append-only (INSERT only); digests to immutable storage / Confidential Ledger; can't be disabled; migrate to convert.
- Memory-optimized: SCHEMA_AND_DATA vs SCHEMA_ONLY; hash index BUCKET_COUNT; Azure SQL DB Premium/Business Critical.
- Temporal: GENERATED ALWAYS AS ROW START/END, PERIOD FOR SYSTEM_TIME, FOR SYSTEM_TIME AS OF/FROM/BETWEEN/CONTAINED IN/ALL, UTC.
- https://learn.microsoft.com/en-us/fabric/database/sql/limitations
- https://learn.microsoft.com/en-us/fabric/database/sql/mirroring-limitations
- https://learn.microsoft.com/en-us/sql/relational-databases/security/ledger/ledger-overview
- https://learn.microsoft.com/en-us/sql/relational-databases/tables/temporal-tables


## 1.1.3
<!-- staged:1-1-3 -->
# 1.1.3 sources
- json type + JSON indexes GA in SQL Server 2025, Azure SQL DB, Azure SQL MI (SQL Server 2025/AUTD policy), SQL database in Fabric; all compat levels.
- json: binary parsed format, modify method in-place, object/array only; can't be std index key (INCLUDE / filtered WHERE ok).
- CREATE JSON INDEX: requires clustered PK; not on indexed views; optimizes JSON_VALUE, JSON_PATH_EXISTS, JSON_CONTAINS; paths in sys.json_index_paths; not in SQL Server 2022-.
- Text storage: ISJSON CHECK + computed JSON_VALUE column + B-tree index (SQL Server 2016+).
- Mirroring: tables with json/vector columns not mirrored.
- https://learn.microsoft.com/en-us/sql/relational-databases/json/index-json-data
- https://learn.microsoft.com/en-us/sql/t-sql/data-types/json-data-type
- https://learn.microsoft.com/en-us/sql/t-sql/statements/create-json-index-transact-sql


## 1.1.4
<!-- staged:1-1-4 -->
# 1.1.4 sources
- PK: one per table, NOT NULL, clustered by default if none exists; UNIQUE: multiple, nonclustered by default, one NULL allowed.
- FK: references PK/UNIQUE; ON DELETE/UPDATE NO ACTION (default)/CASCADE/SET NULL/SET DEFAULT; cycles/multiple cascade paths rejected; FK not auto-indexed.
- CHECK: rejects FALSE only (UNKNOWN passes); same-row; triggers for cross-table rules. DEFAULT only when omitted.
- WITH NOCHECK / NOCHECK CONSTRAINT -> is_not_trusted = 1; restore with WITH CHECK CHECK CONSTRAINT.
- https://learn.microsoft.com/en-us/sql/relational-databases/tables/primary-and-foreign-key-constraints
- https://learn.microsoft.com/en-us/sql/relational-databases/tables/unique-constraints-and-check-constraints
- https://learn.microsoft.com/en-us/sql/t-sql/statements/alter-table-transact-sql


## 1.1.5
<!-- staged:1-1-5 -->
# 1.1.5 Sequences
- Sequence is table-independent; NEXT VALUE FOR allocates even if unused; can be a DEFAULT; sp_sequence_get_range reserves a block. Default type bigint.
- CYCLE restarts at MIN/MAX value, not START WITH; default NO CYCLE. CACHE default; unexpected shutdown loses cached values; NO CACHE still has gaps.
- Default constraint rules: same DB, REFERENCES permission, can't drop sequence before default, no OVER clause, same value per row for repeated references. NEXT VALUE FOR needs UPDATE permission.
- sp_sequence_get_range on non-cycling sequence: error 11732 if range exceeds remaining values.
- Same feature across SQL Server, Azure SQL DB, MI, Fabric SQL database (ALTER SEQUENCE applies-to list).
- https://learn.microsoft.com/sql/relational-databases/sequence-numbers/sequence-numbers
- https://learn.microsoft.com/sql/t-sql/statements/create-sequence-transact-sql
- https://learn.microsoft.com/sql/t-sql/functions/next-value-for-transact-sql
- https://learn.microsoft.com/sql/relational-databases/system-stored-procedures/sp-sequence-get-range-transact-sql


## 1.1.6
<!-- staged:1-1-6 -->
# 1.1.6 Partitioning
- Function (boundaries, RANGE LEFT/RIGHT) + scheme (filegroup map) + table/index ON scheme(col). Nonclustered indexes default to table's scheme (aligned); DROP_EXISTING to repartition an index.
- Aligned indexes required for SWITCH; unique index/PK must include partition key. TRUNCATE TABLE ... WITH (PARTITIONS (...)) empties partitions without switching.
- Available in all tiers of Azure SQL DB, MI, Fabric SQL database; Azure SQL DB and Fabric only have PRIMARY filegroup.
- Single filegroup recommended unless backup/restore or tiered storage benefits.
- https://learn.microsoft.com/sql/relational-databases/partitions/partitioned-tables-and-indexes
- https://learn.microsoft.com/sql/relational-databases/partitions/create-partitioned-tables-and-indexes
- https://learn.microsoft.com/sql/t-sql/statements/alter-table-transact-sql
- https://learn.microsoft.com/sql/t-sql/statements/truncate-table-transact-sql


## 1.2.1
<!-- staged:1-2-1 -->
# 1.2.1 Views
- Indexed view: SCHEMABINDING, unique clustered index first, two-part names, deterministic, owner creates index, IGNORE_DUP_KEY OFF, schema-bound UDFs only.
- Optimizer auto-matches indexed views in Azure SQL DB/MI (and Enterprise); SQL Server Standard needs NOEXPAND.
- Modify through view: only one base table's columns; can't delete if view references multiple tables. CHECK OPTION blocks rows leaving view.
- ORDER BY in view only with TOP/OFFSET, no ordering guarantee.
- https://learn.microsoft.com/sql/relational-databases/views/create-indexed-views
- https://learn.microsoft.com/sql/t-sql/statements/create-view-transact-sql
- https://learn.microsoft.com/sql/relational-databases/views/modify-data-through-a-view


## 1.2.2
<!-- staged:1-2-2 -->
# 1.2.2 Scalar functions
- Scalar UDF inlining: auto at compat level 150+; transforms UDF into relational expression; check sys.sql_modules.is_inlineable and absence of UserDefinedFunction node in plan.
- Requirements: DECLARE/SET, SELECT assignment, IF/ELSE, single RETURN (CU5+), nested UDFs; no time-dependent intrinsics (GETDATE), EXECUTE AS CALLER only, no table variables/TVPs, no UDTs, not natively compiled, no CTEs, not a partition function.
- Context: not in ORDER BY/GROUP BY, computed column or CHECK constraint (from same doc).
- Disable: WITH INLINE = OFF, USE HINT DISABLE_TSQL_SCALAR_UDF_INLINING, DB scoped config TSQL_SCALAR_UDF_INLINING.
- Fabric Warehouse has additional Expression Block inlining (not SQL database in Fabric scope).
- https://learn.microsoft.com/sql/relational-databases/user-defined-functions/scalar-udf-inlining
- https://learn.microsoft.com/sql/relational-databases/user-defined-functions/user-defined-functions
- https://learn.microsoft.com/sql/relational-databases/system-catalog-views/sys-sql-modules-transact-sql


## 1.2.3
<!-- staged:1-2-3 -->
# 1.2.3 Create table-valued functions
- Inline TVF = single SELECT, expanded into caller plan; MSTVF = table variable + body, black box.
- MSTVF fixed cardinality guess: 100 rows (SQL Server 2014 CE+), 1 row earlier.
- Interleaved execution: compat level 140+ (SQL Server 2017+, Azure SQL Database); disable via DB scoped config INTERLEAVED_EXECUTION_TVF = OFF or USE HINT('DISABLE_INTERLEAVED_EXECUTION_TVF').
- CROSS APPLY ~ inner join per outer row; OUTER APPLY ~ left join.
- RLS predicates must be inline TVFs; security policy SCHEMABINDING defaults ON.
- https://learn.microsoft.com/en-us/sql/relational-databases/performance/intelligent-query-processing-details#interleaved-execution-for-mstvfs
- https://learn.microsoft.com/en-us/sql/relational-databases/user-defined-functions/user-defined-functions
- https://learn.microsoft.com/en-us/sql/relational-databases/security/row-level-security


## 1.2.4
<!-- staged:1-2-4 -->
# 1.2.4 Create stored procedures
- Pattern: SET NOCOUNT ON; SET XACT_ABORT ON; TRY { BEGIN TRAN ... COMMIT } CATCH { IF @@TRANCOUNT>0 ROLLBACK; THROW; }.
- EXECUTE AS CALLER (default) | OWNER | SELF | 'user'; ownership chaining does not cover dynamic SQL.
- Parameter sniffing fixes: OPTION(RECOMPILE), OPTIMIZE FOR / UNKNOWN, PSP optimization (compat 160).
- TVPs: user table type, READONLY required.
- Native procs: NATIVE_COMPILATION + SCHEMABINDING + ATOMIC; memory-optimized tables only; no TVF references, no temp tables, single-threaded, nested loops only.
- https://learn.microsoft.com/en-us/sql/relational-databases/stored-procedures/stored-procedures-database-engine
- https://learn.microsoft.com/sql/relational-databases/in-memory-oltp/overview-and-usage-scenarios
- https://learn.microsoft.com/sql/relational-databases/in-memory-oltp/transact-sql-constructs-not-supported-by-in-memory-oltp


## 1.2.5
<!-- staged:1-2-5 -->
# 1.2.5 Create triggers
- DML (table/view), DDL (ON DATABASE / ON ALL SERVER), logon triggers; run in caller's transaction.
- Fire once per statement, even when zero rows are affected; inserted/deleted are rowsets (UPDATE fills both).
- INSTEAD OF: DML only, only DML trigger type allowed on views, one per action; multiple AFTER triggers allowed (sp_settriggerorder).
- Nesting up to 32 levels; nested triggers server option controls AFTER nesting; INSTEAD OF nests regardless.
- RECURSIVE_TRIGGERS OFF prevents only direct AFTER recursion; indirect requires nested triggers = 0.
- Result sets from triggers deprecated (disallow results from triggers option).
- https://learn.microsoft.com/sql/t-sql/statements/create-trigger-transact-sql
- https://learn.microsoft.com/sql/relational-databases/triggers/create-nested-triggers
- https://learn.microsoft.com/sql/relational-databases/triggers/implement-ddl-triggers


## 1.3.1
<!-- staged:1-3-1 -->
# 1.3.1 Write common table expressions (CTEs)
- WITH name(cols) AS (...) scoped to the single next statement (SELECT/INSERT/UPDATE/DELETE/MERGE); preceding statement needs ';'.
- Multiple CTEs comma-separated; later ones may reference earlier ones; outer query may reference a CTE more than once (not materialized).
- Recursive: anchor + UNION ALL + recursive member; recursive member disallows DISTINCT, GROUP BY, HAVING, TOP, aggregates, outer joins.
- MAXRECURSION default 100, range 0-32767, 0 = unlimited; exceeding it raises an error.
- CTE vs temp table (materialized, indexed, stats, session scope) vs derived table (inline, single reference).
- https://learn.microsoft.com/en-us/sql/t-sql/queries/with-common-table-expression-transact-sql


## 1.3.2
<!-- staged:1-3-2 -->
# 1.3.2 Window functions
- ORDER BY without ROWS/RANGE -> default frame RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW (only for functions accepting a frame; ranking functions don't).
- No ORDER BY -> whole partition. RANGE includes peers with equal ORDER BY values; RANGE can't use numeric PRECEDING/FOLLOWING; OVER not allowed with DISTINCT aggregates.
- ROWS 5 PRECEDING short form = BETWEEN 5 PRECEDING AND CURRENT ROW.
- WINDOW clause: SQL Server 2022+, Azure SQL DB, MI, SQL database in Fabric; requires compat level 160+. Named windows can reference each other; properties can't be redefined in OVER.
- https://learn.microsoft.com/en-us/sql/t-sql/queries/select-over-clause-transact-sql
- https://learn.microsoft.com/en-us/sql/t-sql/queries/select-window-transact-sql


## 1.3.3
<!-- staged:1-3-3 -->
# 1.3.3 JSON functions
- json data type + JSON indexes GA in SQL Server 2025, Azure SQL DB, MI (SQL Server 2025 / Always-up-to-date update policy), SQL database in Fabric. Only top-level object/array; modify method.
- JSON_ARRAYAGG(value [ORDER BY] [NULL ON NULL|ABSENT ON NULL] [RETURNING json]); JSON_OBJECTAGG(key:value). Also in Fabric Warehouse/SQL endpoint.
- JSON_CONTAINS(target, value [, path] [, search_mode]) -> 1/0/NULL; search_mode 1 = LIKE; path currently required; array path needs wildcard; not supported in Fabric Data Warehouse.
- JSON_VALUE scalar (nvarchar(4000)); JSON_QUERY object/array; lax default, strict raises error.
- https://learn.microsoft.com/en-us/sql/t-sql/functions/json-contains-transact-sql
- https://learn.microsoft.com/en-us/sql/t-sql/functions/json-arrayagg-transact-sql
- https://learn.microsoft.com/en-us/sql/t-sql/data-types/json-data-type
- https://learn.microsoft.com/en-us/sql/relational-databases/json/json-data-sql-server


## 1.3.4
<!-- staged:1-3-4 -->
# 1.3.4 Regular expressions
- RE2-based. Scalar: REGEXP_LIKE (bool), _REPLACE, _SUBSTR, _INSTR, _COUNT. TVF: REGEXP_MATCHES (match_id, start/end_position, match_value, substring_matches json; no rows if no match), REGEXP_SPLIT_TO_TABLE (value, ordinal).
- Flags i/m/s/c, default c; contradictory -> last wins; invalid flag -> error; max 30 chars.
- REGEXP_LIKE, REGEXP_MATCHES, REGEXP_SPLIT_TO_TABLE need compat 170 (TVFs bypass via ALLOW_BUILTIN_TVF_IN_ALL_COMPAT_LEVELS); other scalars any level.
- Platforms: SQL Server 2025, Azure SQL DB, SQL db in Fabric; MI only with SQL Server 2025/Always-up-to-date policy; Fabric DW scalar preview, no TVFs. Not SQL 2022.
- Ignores collation; LOB input up to 2 MB; pattern 8,000 bytes; not in natively compiled procs.
- https://learn.microsoft.com/en-us/sql/relational-databases/regular-expressions/overview
- https://learn.microsoft.com/en-us/sql/t-sql/functions/regexp-like-transact-sql
- https://learn.microsoft.com/en-us/sql/t-sql/functions/regexp-matches-transact-sql


## 1.3.5
<!-- staged:1-3-5 -->
# 1.3.5 Fuzzy string matching
- Functions: EDIT_DISTANCE (count of insert/delete/substitute/transpose), EDIT_DISTANCE_SIMILARITY (0-100, 100 full match), JARO_WINKLER_DISTANCE (prefix-weighted distance; 0 = identical, example filters <= .05), JARO_WINKLER_SIMILARITY (0-100).
- Applies to SQL Server 2025, Azure SQL DB, MI, SQL database in Fabric. MI needs SQL Server 2025 / Always-up-to-date update policy.
- GA from SQL Server 2025 CU11; preview on earlier 2025 builds -> PREVIEW_FEATURES = ON.
- Collation-driven comparison; Windows + BIN/BIN2 collations supported; non-binary SQL_* collations not supported -> COLLATE a Windows collation.
- https://learn.microsoft.com/en-us/sql/relational-databases/fuzzy-string-match/overview
- https://learn.microsoft.com/en-us/azure/azure-sql/managed-instance/update-policy


## 1.3.6
<!-- staged:1-3-6 -->
# 1.3.6 research notes
- Node tables AS NODE ($node_id); edge tables AS EDGE ($edge_id, $from_id, $to_id). Fabric SQL database supports SQL Graph but node/edge tables don't mirror to OneLake.
- MATCH in SELECT WHERE (and MERGE); combine only with AND (no OR/NOT); arrow sets direction; repeated edge tables need distinct aliases.
- SHORTEST_PATH only inside MATCH; FOR PATH on tables in arbitrary-length pattern; quantifiers + and {1,n}; returns any one unweighted shortest path.
- Graph path aggregates: STRING_AGG, LAST_VALUE (node alias only), SUM, COUNT, AVG, MIN, MAX with WITHIN GROUP (GRAPH PATH).
- Edge constraints: CONNECTION (A TO B); ON DELETE CASCADE vs default NO ACTION (SQL Server 2019+).
- https://learn.microsoft.com/en-us/sql/relational-databases/graphs/sql-graph-shortest-path
- https://learn.microsoft.com/en-us/sql/relational-databases/graphs/sql-graph-overview
- https://learn.microsoft.com/en-us/sql/t-sql/queries/match-sql-graph


## 1.3.7
<!-- staged:1-3-7 -->
# 1.3.7 research notes
- Correlated subquery depends on outer query values; logically re-evaluated per outer row; can appear in SELECT, WHERE, HAVING; TVF in FROM can take outer columns.
- CROSS APPLY: no row when right side empty; OUTER APPLY: one row per left row with NULLs.
- NOT IN with NULL in subquery -> UNKNOWN -> empty result; NOT EXISTS is NULL-safe.
- Rewrites: grouped derived table + join, single OUTER APPLY, window aggregates (AVG OVER PARTITION BY).
- https://learn.microsoft.com/en-us/sql/relational-databases/performance/subqueries
- https://learn.microsoft.com/en-us/sql/t-sql/queries/from-transact-sql
- https://learn.microsoft.com/en-us/sql/t-sql/queries/select-examples-transact-sql


## 1.3.8
<!-- staged:1-3-8 -->
# 1.3.8 research notes
- TRY...CATCH catches severity >10 errors that don't close the connection; not same-level compile/deferred name resolution errors. ERROR_* functions valid only in CATCH.
- XACT_STATE(): 1 committable, 0 none, -1 doomed (rollback only).
- SET XACT_ABORT ON: run-time error terminates and rolls back the transaction; compile errors unaffected; OFF default in batches, ON default in triggers.
- THROW vs RAISERROR: THROW honors XACT_ABORT, no severity param (16, rethrow keeps original), number need not be in sys.messages, no printf formatting. RAISERROR doesn't honor XACT_ABORT; new code should use THROW.
- Deadlock victim error 1205 -> retry entire transaction with bounded attempts.
- https://learn.microsoft.com/en-us/sql/t-sql/language-elements/throw-transact-sql
- https://learn.microsoft.com/en-us/sql/t-sql/statements/set-xact-abort-transact-sql
- https://learn.microsoft.com/en-us/sql/t-sql/language-elements/try-catch-transact-sql


## 1.4.1
<!-- staged:1-4-1 -->
# 1.4.1 research notes
- Copilot in SSMS runs queries under the connected login; CONSTITUTION.md extended property can set agentExecuteAsUser (requires IMPERSONATE). Agent mode default READ_ONLY; approvals and Ask-mode read-only classifier are NOT security boundaries; SQL permission enforcement is.
- Best practice: dedicated low-privilege user (e.g., USER WITHOUT LOGIN, SELECT/EXECUTE on schemas, no DDL), avoid sa/dbo, audit regularly.
- Admins: GitHub Copilot policy can disable Agent mode/MCP; MCP server allow list.
- MSSQL extension security analyzer flags SQL injection / dynamic SQL; generated code reviewed as untrusted.
- Fabric Copilot uses only data the user can access; cross-geo processing tenant setting; external MCP clients have their own data handling.
- https://learn.microsoft.com/en-us/ssms/github-copilot/execution-context
- https://learn.microsoft.com/en-us/ssms/github-copilot/agent-mode
- https://learn.microsoft.com/en-us/ssms/github-copilot/mcp-servers
- https://learn.microsoft.com/en-us/sql/tools/visual-studio-code-extensions/github-copilot/security-analyzer


## 1.4.2
<!-- staged:1-4-2 -->
# 1.4.2 research notes
- GitHub Copilot: VS Code MSSQL extension + GitHub sign-in; @mssql participant/agent tools are schema-aware, inline ghost text is not. Supports SQL Server 2019/2022/2025, Azure SQL DB/MI, SQL DB in Fabric, Fabric DW, lakehouse SQL endpoint.
- SSMS: GitHub Copilot requires SSMS 22+; install via badge or AI Assistance workload; sign in with GitHub (Copilot Free available).
- Fabric: tenant setting "Users can use Copilot and other features powered by Azure OpenAI" (on by default); cross-geo processing settings off by default; capacity delegation; F2+/P1+; outside US/France needs cross-geo setting.
- https://learn.microsoft.com/fabric/fundamentals/copilot-enable-fabric
- https://learn.microsoft.com/fabric/admin/service-admin-portal-copilot
- https://learn.microsoft.com/fabric/database/sql/copilot-sql-database
- https://learn.microsoft.com/sql/tools/visual-studio-code-extensions/github-copilot/overview
- https://learn.microsoft.com/ssms/github-copilot/get-started


## 1.4.3
<!-- staged:1-4-3 -->
# 1.4.3 research notes
- VS: Ask -> Agent via mode dropdown; Tools icon selects built-in/MCP tools; confirmation before non-built-in tools; Allow scopes session/solution/always; reset under Tools > Options > GitHub > Copilot > Tools. 18.12 adds per-tool enable/disable and Manual vs Allow all tool permissions.
- MSSQL ext: Ask/Edit/Agent/Plan mode selection table; agent tools reuse extension connection/credentials; Query Store reads no confirmation, plan forcing needs confirmation.
- Fabric SQL DB via SSMS/VS Code: Ask read-only by default; Agent writes require explicit approval.
- https://learn.microsoft.com/visualstudio/ide/copilot-agent-mode
- https://learn.microsoft.com/visualstudio/ide/mcp-servers
- https://learn.microsoft.com/sql/tools/visual-studio-code-extensions/github-copilot/agent-mode
- https://learn.microsoft.com/sql/tools/visual-studio-code-extensions/github-copilot/how-it-works
- https://learn.microsoft.com/fabric/database/sql/copilot-sql-database


## 1.4.4
<!-- staged:1-4-4 -->
# 1.4.4 research notes
- Repo-wide .github/copilot-instructions.md; VS /generateInstructions creates it. User-level %USERPROFILE%/copilot-instructions.md; org-level instructions can be disabled in options.
- Targeted .github/instructions/*.instructions.md with front matter applyTo glob + description; suffix required; injected automatically across Ask/Edit/Agent/Plan/inline.
- Prompt files .github/prompts/*.prompt.md invoked via / or #prompt:; /savePrompt saves one.
- Verify: VS References list; VS Code Output > GitHub Copilot Chat log shows payload.
- https://learn.microsoft.com/sql/tools/visual-studio-code-extensions/github-copilot/custom-instructions
- https://learn.microsoft.com/visualstudio/ide/copilot-chat-context
- https://learn.microsoft.com/sql/tools/visual-studio-code-extensions/github-copilot/how-it-works
- https://learn.microsoft.com/training/modules/configure-customize-github-copilot-visual-studio-code/


## 1.4.5
<!-- staged:1-4-5 -->
# 1.4.5 research notes
- SQL MCP Server = DAB 1.7+; transports streamable HTTP (dab start, local http://localhost:5000/mcp) or stdio (dab start --mcp-stdio role:X; runtime.mcp.enabled true). stdio for local/VS Code/CI; HTTP for Container Apps/App Service/Foundry/shared.
- dab init --database-type mssql --connection-string "@env('MSSQL_CONNECTION_STRING')"; dab add with permissions; field descriptions recommended; tools like describe_entities/read_records.
- Fabric data agent MCP: publish, Settings > Model Context Protocol tab (URL, download mcp.json); URL pattern /v1/mcp/workspaces/{ws}/dataagents/{id}/agent; single tool; streamable HTTP; bearer token scope https://api.fabric.microsoft.com/.default (user or SP).
- Fabric Core MCP /v1/mcp/core; Fabric DW MCP (preview) global or item-scoped sqlEndpoint.
- https://learn.microsoft.com/azure/data-api-builder/mcp/quickstart-visual-studio-code
- https://learn.microsoft.com/azure/data-api-builder/mcp/stdio-transport
- https://learn.microsoft.com/fabric/data-science/data-agent-mcp-server
- https://learn.microsoft.com/rest/api/fabric/articles/mcp-servers/core-remote/get-started-core
- https://learn.microsoft.com/fabric/data-warehouse/data-warehouse-mcp-server
