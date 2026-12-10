# DP-700 Domain 1 — Learn Source Pack

Domain 1: Implement and manage an analytics solution (30–35%). Clean-room research from public docs on learn.microsoft.com. Facts paraphrased; URLs were actually retrieved via Microsoft Learn MCP tools.

---

## o-1-1-1 Configure Spark workspace settings
- Spark settings live under **Workspace settings → Data Engineering/Science → Spark settings**, split across a **Pool** tab and an **Environment** tab; only workspace **Admins** can edit them.
- Two pool kinds serve a workspace: the auto-created **Starter Pool** (prehydrated, **Medium** nodes, Microsoft-managed best-effort warm capacity so sessions can start in seconds) and **Custom Spark pools** (you pick node family/size, autoscale, dynamic allocation). Starter-pool capacity isn't guaranteed every run; when no warm capacity exists Fabric falls back to standard on-demand start.
- To create custom pools, a **capacity admin** must enable **Customized workspace pools** in the capacity's Spark Compute settings (enabled by default). Custom pools are then created from **New Pool** in the Default-pool dropdown.
- Custom pool creation requires: **Pool name**, **Node family** (e.g., Memory optimized), **Node size** (sized by Capacity Units/CU), **Min/Max nodes**, and toggles for **Autoscale** and **Dynamically allocate executors**. Both toggles are on by default.
- **Autoscale** scales the pool up/down with activity; **Dynamic allocation of executors** allocates/releases executors based on workload demand. Sliders set the min/max limits within the SKU's allowed range.
- Fabric Spark supports **single-node clusters** (min node = 1): driver and executor share one node — good for smaller workloads with restorable high availability.
- The **default pool** is used by all notebooks and Spark job definitions in the workspace unless an **Environment** item overrides it.
- **Capacity-level custom pools** (created in Admin portal → Capacity settings → Data Engineering/Science) appear in the workspace pool dropdown and in Environment compute settings. Startup times vary; starter-pool warm capacity is best-effort.
- **Custom live pools** keep configured Spark clusters warm during scheduled windows for notebook sessions, including pipeline-triggered notebooks. They require a paid capacity and do not support Spark job definitions. Sessions fall back to on-demand provisioning when hydrated clusters are unavailable.
- **Bursting**: F-SKU capacities can burst up to **3×** purchased Spark VCores. Example: F64 burst max = **384 Spark VCores** (Medium nodes = 8 VCores each × 48 max nodes). Capacity admins can **Disable job-level bursting** to stop one job from consuming all capacity (fairness in multi-tenant/high-concurrency scenarios).
- **High concurrency mode** (Spark settings → High concurrency): the **For notebooks** toggle lets multiple interactive notebooks share one Spark session; the **For pipeline running multiple notebooks** toggle lets pipeline notebook steps share a session. Only workspace admins can enable it. Reduces session start time and improves throughput.
- **Maximum job lifetime**, configured under workspace Spark **Jobs** settings, cancels eligible user-submitted jobs that exceed the chosen duration, including scheduled or pipeline-run notebooks, Spark job definitions, and Livy sessions. System-managed jobs, including lakehouse table maintenance and materialized lake view refreshes, are excluded. Allow sufficient time for legitimate long-running jobs.

```text
Spark settings tabs:
  Pool tab       → Default pool (StarterPool | custom), Node family/size, Min/Max nodes, Autoscale, Dynamic allocation
  Environment tab→ Runtime version, default Environment, libraries
  High concurrency→ For notebooks / For pipeline running multiple notebooks
```

Sources:
- https://learn.microsoft.com/fabric/data-engineering/workspace-admin-settings
- https://learn.microsoft.com/fabric/data-engineering/configure-starter-pools
- https://learn.microsoft.com/fabric/data-engineering/custom-live-pools-overview
- https://learn.microsoft.com/fabric/data-engineering/create-custom-spark-pools
- https://learn.microsoft.com/fabric/data-engineering/capacity-settings-management
- https://learn.microsoft.com/fabric/data-engineering/spark-job-concurrency-and-queueing
- https://learn.microsoft.com/azure/sap/business-process-solutions/performance-optimization

---

## o-1-1-1b Runtime version, environments, and native execution engine
- **Fabric Runtime 1.3 (GA)** = Apache Spark 3.5, Delta Lake 3.2, Java 11, Scala 2.12.17, Python 3.11, R 4.4.1, OS Mariner/Azure Linux 2.0. **Runtime 2.0 (Preview)** = Spark 4.1, Delta 4.2, Java 21, Scala 2.13, Python 3.13, R 4.5.2, Azure Linux 3.0.
- Set the **Runtime version** at the **workspace level** (Spark settings → Environment tab → Runtime version dropdown) as the default, or at the **Environment item level** to override for specific notebooks/Spark Job Definitions.
- **Environments** are Fabric items that bundle Spark compute (pool selection, driver/executor cores & memory), a runtime version, libraries (public + custom), and Spark properties. You can set a default environment for the workspace or attach one per notebook/SJD.
- **Native Execution Engine (NEE)**: a vectorized C++ engine (Meta's **Velox** + Intel's **Apache Gluten**) that offloads supported operators from JVM Spark for columnar, SIMD-accelerated processing. No code changes; supports Parquet, Delta, and CSV. Works on Runtime 1.3 and 2.0.
- Enable NEE at the **environment level**: Environment → **Spark compute → Acceleration** tab → check **Enable native execution engine** → Save & Publish. All jobs/notebooks in that environment inherit it.
- NEE session/cell-level toggle: `spark.conf.set("spark.native.enabled", "true")`. Unsupported operators (UDFs in older support, `array_contains`, structured streaming, ANSI SQL mode, JSON/XML/CSV acceleration) **fall back** to JVM Spark automatically. Verify in Spark UI via nodes ending in `Transformer`, `NativeFileScan`, or `VeloxColumnarToRowExec` (green = NEE).

```python
# Session-level enable / disable of NEE inside a notebook cell
spark.conf.set("spark.native.enabled", "true")   # enable
spark.conf.set("spark.native.enabled", "false")  # disable for a cell (Spark runs cells sequentially)
```

Sources:
- https://learn.microsoft.com/fabric/data-engineering/runtime
- https://learn.microsoft.com/fabric/data-engineering/runtime-1-3
- https://learn.microsoft.com/fabric/data-engineering/runtime-2-0
- https://learn.microsoft.com/fabric/data-engineering/native-execution-engine-overview
- https://learn.microsoft.com/fabric/data-engineering/spark-monitoring-best-practices

---

## o-1-1-2 Configure domain workspace settings
- A **domain** logically groups all data relevant to a business area (commonly a department). Associating a **workspace** with a domain tags all items in it with a domain attribute (metadata) — used mainly for a better consumption/filtering experience in the **OneLake catalog**. Domain assignment does **not** change item visibility or access (those depend on workspace role and item permissions).
- **Subdomains** refine grouping under a domain; subdomains have **General settings only** and inherit the parent domain's admins (no separate subdomain admins).
- **Roles**: **Fabric admin** creates domains (Admin portal → Domains tab → Create new domain), can rename/delete, add/remove domain admins. **Domain admin** manages only the domains they own — edit description, define/update contributors, associate workspaces, set domain image, override delegated settings — but **cannot** delete the domain, rename it, or add/remove other domain admins. **Domain contributor** = a **workspace admin** authorized to assign their own workspaces to a domain (they don't get the admin-portal Domains tab; they assign from the workspace's own settings).
- **Domain settings side pane** tabs: General settings (name/description; domain admins can edit description only), **Image**, **Admins**, **Contributors**, **Default domain**, **Delegated settings**.
- **Default domain**: Fabric admin or domain admin specifies users/security groups; their **unassigned** existing workspaces and any **new** workspaces they create get auto-assigned to the domain (existing domain assignments are preserved, not overridden). Those users generally become domain contributors of the auto-assigned workspaces.
- **Domain image**: chosen from an image/color gallery; shown in the OneLake catalog when the domain is selected in the domain selector.
- **Delegated (tenant) settings** can be overridden per domain — e.g., a **domain-level default sensitivity label** applied by default to items in the domain's workspaces (requires the preview tenant setting; not supported with deployment pipelines/Git).
- **Assign workspaces** to a domain (admin portal): by **workspace name**, by **workspace owner**, or by **capacity** (data-mesh pattern). A domain contributor must be a **workspace admin** to associate a workspace.

Sources:
- https://learn.microsoft.com/fabric/governance/domains
- https://learn.microsoft.com/fabric/governance/domains-best-practices
- https://learn.microsoft.com/fabric/governance/domain-default-sensitivity-label
- https://learn.microsoft.com/fabric/fundamentals/create-workspaces

---

## o-1-1-3 Configure OneLake workspace settings
- **OneLake** is auto-provisioned per tenant, built on **ADLS Gen2**; all tabular data is stored in **Delta Parquet**. Data is accessed through data items (Lakehouses, Warehouses, etc.) and via existing ADLS Gen2 / Blob APIs using a **OneLake URI**.
- Workspace-level OneLake settings are on the **Workspace settings → OneLake** tab. The main control is **shortcut caching**: toggle **cache On** and pick a **Retention Period** (1–28 days). Reading a file resets its retention; unaccessed files are purged; a **Reset cache** button clears all shortcut cache files in the workspace.
- Caching reduces egress costs for cross-cloud shortcut reads; OneLake serves subsequent reads from cache and refreshes if the remote has a newer version. Files **> 1 GB** aren't cached. Supported for **GCS, S3, S3-compatible, and on-premises data gateway** shortcuts (incl. on-prem S3 using Entra service principal auth).
- **ADLS/S3 shortcuts** delegate authorization via **cloud connections** (bind operation): creating a shortcut creates or reuses a connection; only users with permission on the connection can use it. ADLS shortcuts must target the **DFS endpoint**, e.g. `https://<account>.dfs.core.windows.net/`.
- **Trusted workspace access** (GA, F-SKU only, not Trial): a workspace with a **workspace identity** can reach **firewall-enabled ADLS Gen2** via resource-instance rules; used by shortcuts, pipelines, T-SQL COPY, and import-mode semantic models.
- Consumption billing: shortcut transactions count against the capacity of the workspace **where the shortcut lives**; data storage bills to the capacity that **stores** the data; requests to sources external to OneLake (e.g., ADLS) are billed by that external service, not Fabric CUs.

```python
# Read a Delta table shortcut in the lakehouse Tables/ section from Spark
df = spark.read.format("delta").load("Tables/MyShortcut")
```

Sources:
- https://learn.microsoft.com/fabric/onelake/onelake-shortcuts
- https://learn.microsoft.com/fabric/onelake/onelake-access-api
- https://learn.microsoft.com/fabric/onelake/create-adls-shortcut
- https://learn.microsoft.com/fabric/security/security-trusted-workspace-access
- https://learn.microsoft.com/fabric/onelake/onelake-consumption

---

## o-1-1-4 Configure Apache Airflow workspace settings
- **Apache Airflow Job** is a Fabric Data Factory item that provides a managed Airflow runtime to author, run, debug, and operationalize **DAGs**. Requires a workspace on **assigned capacity** — Free and PPU workspaces don't support Airflow Jobs. Private networks/VNets are not yet supported.
- Create it via **+ New item → Data Factory → Apache Airflow Job**; create DAGs with the **New DAG file** card (boilerplate provided) in the managed `dags` folder.
- Runtime settings live in **Workspace settings → Data Factory → Apache Airflow Runtime Settings**, with a **Default Data Workflow Setting** of **Starter Pool** (switch to a **Custom Pool** via New Pool).
- **Starter Pool (default)**: Compute node size **Large**, instantaneous startup, resume up to ~5 min, auto-shuts-down after **20 minutes** of inactivity — best for **development**. **Custom Pool**: configure **Compute node size** (Small = simple DAGs, Large = complex/production), **Enable autoscale**, and **Extra nodes** (each extra node = capacity for 3 more workers); **always-on** until manually paused — best for **production**.
- **Requirements & plugins**: Airflow supports its plugins/libraries. Add PyPI packages under **Airflow requirements**. Private wheels: reference `/opt/airflow/git/<repoName>/<path>/<pkg>.whl` (Git-connected) or upload to the `plugins/libs` folder and reference `plugins/libs/<wheel>.whl` (host custom packages in **plugins**, not `dags`); restart the job to apply.
- **Environment configuration** (Settings gear → Environment configuration): e.g., **Enable triggers** to allow deferrable operators; set scheduler configs like DAG timeout.
- **Authentication to Fabric APIs**: use a **service principal** (tenant setting "Service principals can call Fabric public APIs" must be enabled; grant Power BI Service delegated `Item.Read.All` + `Item.Execute.All`) or a **workspace identity**. The `apache-airflow-microsoft-fabric-plugin` is preinstalled.

Sources:
- https://learn.microsoft.com/fabric/data-factory/apache-airflow-jobs-workspace-settings
- https://learn.microsoft.com/fabric/data-factory/create-apache-airflow-jobs
- https://learn.microsoft.com/fabric/data-factory/apache-airflow-jobs-install-private-package
- https://learn.microsoft.com/fabric/data-factory/apache-airflow-jobs-run-fabric-item-job
- https://learn.microsoft.com/fabric/data-factory/apache-airflow-jobs-migrate-azure-workflow-orchestration-manager

---

## o-1-2-1 Configure version control (Git integration)
- Fabric **Git integration** syncs a workspace with a Git repo; supports **Azure DevOps** and **GitHub**, configured at the **workspace level** (Workspace settings → Git integration). Only a **workspace admin** can connect a workspace; once connected, anyone with permission can work in it.
- Azure DevOps auth: **OAuth2** or **Service Principal**; the repo URL must be `https://dev.azure.com/{org}/{project}/_git/{repo}` or `https://{org}.visualstudio.com/{project}/_git/{repo}`. Connection details: Organization, Project, Repository, Branch, Folder (GitHub: Repository URL, Branch, Folder).
- **Commit to Git** generates an item-definition folder per item named `[Item Display Name].[Item Type]` (e.g., `sales.Lakehouse`, `Product Sales Summary.Report`); the Git folder structure mirrors the workspace. Folder structure is retained up to **10 levels** deep; empty folders aren't copied to Git.
- **Source control pane**: shows uncommitted-changes count and per-item status; **Commit** pushes workspace → Git; **Update** pulls Git → workspace. The **Commit** button is disabled if Git has newer updates (update first). Max commit size = **50 MB** (commit in smaller batches if exceeded).
- **Branches** tab: **Branch out to another workspace**, **Checkout new branch** (admin only; new branch from last synced commit, doesn't change content), **Switch branch** (overrides all workspace items with the branch content). Selective branching lets you switch the connected branch per workspace.
- **Conflicts**: editing the same item in both workspace and branch disables both Commit and Update until resolved. Resolve by committing to a new branch and merging via PR, using **Undo** to return items to last synced state, `git revert` in Azure DevOps, or disconnect/reconnect (reconnect overwrites ALL items in the chosen direction, not just conflicted ones).
- Automation: the Fabric **Git REST APIs** (Connect, Initialize Connection, Commit, Update, etc.) can be scripted with PowerShell (`Connect-AzAccount` + `Get-AzAccessToken`) as user or service principal.

Sources:
- https://learn.microsoft.com/fabric/cicd/git-integration/git-get-started
- https://learn.microsoft.com/fabric/cicd/git-integration/git-integration-process
- https://learn.microsoft.com/fabric/cicd/git-integration/conflict-resolution
- https://learn.microsoft.com/fabric/cicd/git-integration/git-automation
- https://learn.microsoft.com/fabric/cicd/troubleshoot-cicd
- https://learn.microsoft.com/fabric/fundamentals/understand-best-practices-fabric-cicd

---

## o-1-2-2 Implement database projects
- Fabric **Warehouse** and Fabric **SQL database** support **SQL database projects** for source-controlling schema (DDL) as code, decoupled from the live item. Only **SDK-style** (`Microsoft.Build.Sql`) projects are supported for Fabric Data Warehouse — the format used by the VS Code SQL Database Projects extension and Fabric integrated source control.
- SDK-style projects (built on .NET Core / .NET 8+, cross-platform) use the **DacFx** framework and produce a `.dacpac`; they support NuGet package references for database references and default `.sql` globbing. They're replacing the original MSBuild (.NET Framework) SQL project format.
- Tooling: **VS Code** with the **SQL Database Projects** and **SQL Server (mssql)** extensions, plus the **.NET SDK**. Warehouse dev is also supported in **SSMS** and **SqlPackage**.
- Create a warehouse project via **Database Projects: New** (Command Palette) or **Create Project From Database** (extract from an existing warehouse). Target platform = **Synapse Data Warehouse in Microsoft Fabric**; choose **SDK-style: Yes (recommended)**. Connect using the warehouse **SQL endpoint** server name (`<id>.datawarehouse.fabric.microsoft.com`) with **Entra ID - Universal with MFA**.
- **Build** validates T-SQL and generates the dacpac at `{project}/bin/debug/{project}.dacpac`; changes affect only the project until you **Publish**. (VS Code default terminal must be **PowerShell** for the build to succeed.)
- Fabric **SQL database source control**: commit object definitions to Git from the Fabric editor; Fabric auto-generates/updates a **SQL project file** (don't hand-edit — it's overwritten on the next commit). **Update from source control** performs a SQL project **build + SqlPackage publish**; syntax errors or unsupported Fabric features cause the update to fail (revert the change first).

Sources:
- https://learn.microsoft.com/sql/tools/sql-database-projects/sql-database-projects
- https://learn.microsoft.com/fabric/data-warehouse/develop-warehouse-project
- https://learn.microsoft.com/fabric/data-warehouse/development-deployment
- https://learn.microsoft.com/fabric/database/sql/source-control
- https://learn.microsoft.com/fabric/data-warehouse/cross-warehouse-development-database-projects

---

## o-1-2-3 Create and configure deployment pipelines
- **Deployment pipelines** promote content across stages. By default a pipeline has three stages: **Development, Test, Production** (stages can be added/removed). Create via the workspace list bottom entry → **New pipeline**; assign a workspace to each stage.
- On **Deploy**, Fabric compares source vs target and clones/updates items. A **comparison indicator** between stages is **green** (metadata identical) or **orange** (at least one item changed/added/removed). Selecting **Compare** shows a side-by-side or inline diff (target "To be modified" on left in **red** `-`, source "To be deployed" on right in **green** `+`).
- Item labels in compare: **New / only in source** (will be cloned), **Different from source**, **Not in source** (can't be deployed). Deployment can be selected per item (deselect items you don't want to promote). SQL database items get a schema-comparison-style per-object diff.
- **Deployment rules** customize items per target stage (created on the **target** stage; you must be the item **owner**; can't be created on the Development stage). Two rule types: **Data source rules** (repoint connections — supply target **connection ID** / database) and **Parameter rules** (set different parameter values per stage).
- Best practice: **parameterize** anything that changes between dev/test/prod (connections, references to Fabric items, queries, filters, displayed text) and set values with parameter rules. **Auto-binding** rebinds dependent items (e.g., a notebook's default lakehouse/attached environment) to the target workspace's equivalents when they're in the same source workspace; use a deployment rule to override.
- Rule limitations: rules apply only on the **next** deployment to that stage; deleting an item deletes its rules (unrecoverable); unassign/reassign of a workspace loses its rules; a rule pointing to a data source/parameter removed from the source item becomes invalid and deployment fails.
- Combine with Git integration for a full ALM story (Git for change tracking/PRs + deployment pipelines for stage promotion). Deployment pipelines can be automated via REST APIs.

Sources:
- https://learn.microsoft.com/fabric/cicd/deployment-pipelines/compare-pipeline-content
- https://learn.microsoft.com/fabric/cicd/deployment-pipelines/create-rules
- https://learn.microsoft.com/fabric/cicd/best-practices-cicd
- https://learn.microsoft.com/fabric/database/sql/deployment-pipelines
- https://learn.microsoft.com/fabric/data-engineering/notebook-source-control-deployment
- https://learn.microsoft.com/fabric/cicd/cicd-tutorial

---

## o-1-3-1 Implement workspace-level access controls
- Workspaces have four roles: **Admin, Member, Contributor, Viewer** (assign users or Entra security groups). Roles grant coarse permissions to everything in the workspace.
- **Admin**: full control — update/delete the workspace, add/remove people including other admins, manage everything. Only Admins can **create the workspace identity** and **connect the workspace to Git**.
- **Member**: can add members/others at lower roles and allow others to reshare items; full create/edit of items.
- **Contributor**: can **create or modify** items (database items, mirroring, warehouses, notebooks, pipelines, etc.) but can't manage workspace access.
- **Viewer**: read-only — view/read content of pipelines, notebooks, SJDs, eventstreams, KQL databases/querysets, real-time dashboards; **connect to SQL analytics endpoint** and **ReadData** via the TDS endpoint. Viewers do **not** get **ReadAll** (OneLake/Spark read) by default.
- Reading data through OneLake APIs and Spark (**ReadAll**) and via the Lakehouse explorer is granted to **Admin/Member/Contributor** only; **Subscribe to OneLake events** is Admin/Member/Contributor.

Sources:
- https://learn.microsoft.com/fabric/fundamentals/roles-workspaces
- https://learn.microsoft.com/fabric/security/permission-model

---

## o-1-3-2 Implement item-level access controls
- Beyond workspace roles, individual **items** can be shared/permissioned separately — via **Share** or **Manage permissions** on the item. This grants access to a single item without adding the user to the workspace.
- Item permissions include **Read**, **ReadAll**, **Write**, and add-on permissions **Execute, Reshare, ViewOutput, ViewLogs** (the add-ons can't be granted on their own). For a Lakehouse: **Read** alone gives no OneLake file visibility by default (use OneLake security to grant); **ReadAll** grants OneLake read via the DefaultReader role; **Write** grants OneLake read/write and SQL analytics endpoint read.
- To connect to a Warehouse / SQL analytics endpoint, a user needs at least item **Read** permission or a workspace role — without Read the connection fails.
- **Reshare** controls whether a recipient can share the item onward. Sharing a lakehouse can also grant SQL analytics endpoint and semantic-model access depending on the options chosen.

Sources:
- https://learn.microsoft.com/fabric/data-engineering/lakehouse-sharing
- https://learn.microsoft.com/fabric/onelake/security/data-access-control-model
- https://learn.microsoft.com/fabric/data-warehouse/share-warehouse-manage-permissions
- https://learn.microsoft.com/fabric/data-warehouse/sql-granular-permissions

---

## o-1-3-3 Row-, column-, object-, and folder/file-level access controls
- **In Warehouse / SQL analytics endpoint** (T-SQL, Entra auth only; applies to shared warehouse/lakehouse SQL endpoint):
  - **Row-level security (RLS)**: `CREATE SECURITY POLICY` + a filter predicate defined as an **inline table-valued function**; enforced in the DB tier for every query, incl. Power BI (Direct Lake falls back to DirectQuery to honor RLS).
  - **Column-level security (CLS)**: `GRANT SELECT ON <table>(col1, col2, ...) TO <principal>` — restricts which columns a user can select; `SELECT *` including a denied column errors (Msg 230). Prefer granting to roles.
  - **Object-level security (OLS)**: `GRANT`/`REVOKE`/`DENY` on tables/views/procedures; assign users to built-in or custom database roles. You **can't run `CREATE USER`** explicitly — GRANT/DENY auto-creates the DB user, but they still need workspace/item rights to connect.
- **In OneLake (data-plane security)**: **OneLake security roles** are a **grant-only, deny-by-default RBAC** model enforced across all Fabric engines. Within a role you refine access at three granularities: **OLS** (tables/folders/schemas — Delta tables and schemas are folders), **CLS** (individual columns), **RLS** (individual rows). OneLake roles **can't deny** access granted elsewhere and don't restrict workspace Admin/Member/Contributor.
- **Folder/file-level (OneLake OLS)**: grant **Read** (or **ReadWrite** on supported items) to specific folders; permissions **inherit** to all subfolders/files. Granting read on a subfolder auto-grants **list/traverse** on parent folders (Windows-style) but not siblings. A valid "table" for OLS must be under `Tables/`, contain a `_delta_log`, and have no child shortcuts.
- Compute-engine layer also supports **semantic model** security via DAX (RLS/OLS) for Power BI report consumers.

```sql
-- RLS: predicate + policy
CREATE FUNCTION dbo.fn_securitypredicate(@Dept AS sysname)
    RETURNS TABLE WITH SCHEMABINDING
AS RETURN SELECT 1 AS ok WHERE @Dept = USER_NAME();
CREATE SECURITY POLICY DeptFilter
    ADD FILTER PREDICATE dbo.fn_securitypredicate(Department)
    ON dbo.Sales WITH (STATE = ON);

-- CLS: grant only non-sensitive columns
GRANT SELECT ON dbo.Customers(CustomerID, FirstName, LastName, Phone, Email) TO [Charlie@contoso.com];
```

Sources:
- https://learn.microsoft.com/fabric/data-warehouse/row-level-security
- https://learn.microsoft.com/fabric/data-warehouse/column-level-security
- https://learn.microsoft.com/fabric/data-warehouse/security
- https://learn.microsoft.com/fabric/data-warehouse/sql-granular-permissions
- https://learn.microsoft.com/fabric/onelake/security/table-column-row-security
- https://learn.microsoft.com/fabric/onelake/security/data-access-control-model

---

## o-1-3-4 Implement dynamic data masking (DDM)
- **DDM** in Fabric Warehouse / SQL analytics endpoint obfuscates data in query results for non-privileged users; the stored data is unchanged and no query rewrites are needed. Combine with CLS/RLS for defense in depth (DDM alone doesn't stop exhaustive querying).
- Four mask functions: **default()** (full mask by type — strings→`XXXX`, numerics→0, dates→`1900-01-01`), **email()** (`aXXX@XXXX.com`), **random(start, end)** (random numeric in range), and **partial(prefix,[padding],suffix)** custom string (e.g., `partial(1,"XXXXXXX",0)` turns `555.123.1234` → `5XXXXXXX`).
- Apply at column definition (`Phone varchar(12) MASKED WITH (FUNCTION='default()')`) or alter existing: `ALTER TABLE ... ALTER COLUMN [email] ADD MASKED WITH (FUNCTION='email()')`; remove with `... DROP MASKED`.
- **Permissions**: add/replace/remove a mask needs **ALTER ANY MASK** + ALTER on the table; view masked data needs SELECT; view **unmasked** data needs **UNMASK** on the column (or **CONTROL** on the DB). Workspace Admin/Member/Contributor and elevated warehouse permissions have CONTROL → see unmasked data by default. Grant/revoke with `GRANT UNMASK ON <table> TO <user/role>;`.

```sql
ALTER TABLE dbo.EmployeeData ALTER COLUMN [SSN]  ADD MASKED WITH (FUNCTION = 'partial(0,"XXX-XX-",4)');
ALTER TABLE dbo.EmployeeData ALTER COLUMN [Month] ADD MASKED WITH (FUNCTION = 'random(1, 12)');
GRANT UNMASK ON dbo.EmployeeData TO [TestUser@contoso.com];
```

Sources:
- https://learn.microsoft.com/fabric/data-warehouse/dynamic-data-masking
- https://learn.microsoft.com/fabric/data-warehouse/howto-dynamic-data-masking
- https://learn.microsoft.com/sql/t-sql/statements/alter-table-transact-sql

---

## o-1-3-5 Apply sensitivity labels to items
- **Sensitivity labels** come from **Microsoft Purview Information Protection**; apply to Fabric items to guard against unauthorized access/leakage. Prerequisites: **Power BI Pro or PPU** license and **Edit** permission on the item. Greyed-out labels mean you lack permission to use that label.
- Apply from the item header **flyout menu** or in **item settings** (Sensitivity section). Note: for non-Power BI Fabric items, **default labeling on update** works only via the item flyout menu.
- Capabilities: **manual labeling** (all items), **default labeling** (on create/edit, all items with limits), **mandatory labeling** (fully supported for Power BI, partial for others), **programmatic labeling** (Power BI admin REST APIs), **downstream inheritance**, **inheritance upon creation**, **inheritance from data sources** (currently Power BI semantic models only), and **inheritance upon update/relationship change**.
- **Downstream inheritance** propagates a parent's label to **existing** dependent items; **inheritance upon creation** applies a parent's label to a **new** item (always, even if the downstream tenant setting is off). Limited to **80 downstream items**.
- **Propagation rules**: a **more restrictive** label wins; automatic labeling **never overwrites a manually applied label**; a less restrictive label never replaces a more restrictive one; connecting a notebook (General) to a Confidential lakehouse makes the notebook inherit **Confidential**.
- Modes (tenant setting **Automatically apply sensitivity labels to downstream content**): **user consent** (default; checkbox at label time) or **fully automated**. Domain admins can set a **domain-level default label**; workspace admins can override automatic labels if the relaxation tenant setting is enabled.

Sources:
- https://learn.microsoft.com/fabric/fundamentals/apply-sensitivity-labels
- https://learn.microsoft.com/fabric/governance/information-protection
- https://learn.microsoft.com/fabric/governance/service-security-sensitivity-label-downstream-inheritance
- https://learn.microsoft.com/fabric/governance/service-security-sensitivity-label-inheritance-upon-update

---

## o-1-3-6 Endorse items
- Three endorsement badges: **Promoted**, **Certified**, and **Master data** — they make trustworthy content discoverable and give endorsed items precedence in some lists/searches; badges show in the OneLake catalog.
- **Promoted**: item creators mark it ready for sharing/reuse. Any user with **write permission** on the item can promote. Available for all Fabric/Power BI items **except Power BI dashboards**. Set via item **Settings → endorsement section → Promoted → Apply**.
- **Certified**: an org-authorized reviewer certifies it meets quality standards (reliable, authoritative). Only **authorized reviewers defined by the Fabric admin** can certify (users can **request** certification). Enabled via **Admin portal → Tenant settings → Certification**, specifying authorizing security groups and an optional policy URL; can be delegated to domain admins for per-domain reviewers.
- **Master data**: marks core, single-source-of-truth data (e.g., customer lists, product codes). Only **authorized reviewers** can apply it, and only to items that **contain data** (lakehouses, semantic models, etc.). Enabled via the **Endorse master data (preview)** tenant setting.
- Requesting: unauthorized users open the item's endorsement section and use "How do I get content certified / endorsed as Master data" links (which resolve to the org's policy URL if configured).

Sources:
- https://learn.microsoft.com/fabric/governance/endorsement-overview
- https://learn.microsoft.com/fabric/fundamentals/endorsement-promote-certify
- https://learn.microsoft.com/fabric/admin/endorsement-certification-enable
- https://learn.microsoft.com/fabric/admin/endorsement-master-data-enable

---

## o-1-3-7 Implement and use Microsoft Fabric audit logs
- All Fabric user activities are logged to the **Microsoft Purview** unified audit log. Access via the **Microsoft Purview portal** (purview.microsoft.com/audit) or the Fabric **Admin portal → Audit logs** (which links to Purview).
- **Prerequisite**: the **Audit Logs** role in Exchange Online (Compliance Management / Organization Management role groups have it); to search you also generally need to be a Fabric admin for the Power BI activity log.
- **Search filters**: Date/time range (default last 7 days, UTC; retention per Purview policies), **Activities**, **Users** (email format), and **File/folder/site**. The **Operation list** documents every audit entry (e.g., `GitBranchedOut`, `GitCheckedOutBranch`, `ComputeItemsSize`, `FabricCopilotSessionCreated`).
- **Power BI activity log** (JSON) is retrievable via the **ActivityEvents REST API** (or Power BI Management cmdlets) — one UTC day per request, ~5,000–10,000 entries plus a **continuation token**. Most events appear within ~30 minutes (Power BI up to ~60 min).
- **SQL audit logs** for Fabric Data Warehouse are **OFF by default**; users with **Audit queries** permission enable them. Logs are `.XEL` files encrypted at rest in the warehouse **Audit folder** in OneLake, accessible to workspace Admins/Members/Contributors (and Viewers with Read All); query via `sys.fn_get_audit_file_v2`.
- Purview also offers **Insider Risk Management** indicators for Fabric (lakehouse/Power BI data exfiltration) and governance for Fabric Copilots/agents; centralize with a SIEM (e.g., **Microsoft Sentinel**) for alerting on risky sign-ins, elevation to admin, bulk OneLake exports, external sharing, etc.

Sources:
- https://learn.microsoft.com/fabric/admin/track-user-activities
- https://learn.microsoft.com/purview/audit-log-activities
- https://learn.microsoft.com/fabric/enterprise/powerbi/service-admin-auditing
- https://learn.microsoft.com/fabric/data-warehouse/sql-audit-logs
- https://learn.microsoft.com/fabric/governance/microsoft-purview-fabric

---

## o-1-3-8 Configure and implement OneLake security
- **OneLake security** is the **data-plane RBAC** model for data in OneLake, enforced consistently across all Fabric compute engines. Users in workspace **Admin/Member** roles (Write + Reshare) create roles; **deny-by-default** — users see no data until a role grants it.
- Each role has four parts: **Data** (tables/folders), **Permission**, **Members** (Entra users/groups/non-user identities; role granted to all group members), and **Constraints** (rows/columns excluded). Type is **GRANT** only (no DENY roles).
- Permissions: **Read** (= SQL VIEW_DEFINITION + SELECT — read data and view table/column metadata) and **ReadWrite** (= ALTER/DROP/UPDATE/INSERT — read + write data via Spark, OneLake file explorer, or OneLake APIs). Supported items: **Lakehouse** (Read, ReadWrite), **Azure Databricks mirrored catalog** (Read), **Mirrored databases/catalogs** (Read).
- **Default roles**: new items include a **DefaultReader** (grants any user with **ReadAll** access to lakehouse data via virtualized membership) and, for lakehouses, **DefaultReadWriter** (all users with Write). To restrict, **edit or delete** DefaultReader / remove ReadAll. Roles grant access to users in the **Viewer** role or with item **Read**; Admin/Member/Contributor are unaffected (can read/write all data).
- Manage via the lakehouse ribbon **Manage OneLake security** → **New role** → scope to **All folders** or **Selected folders** → **Assign role** to users/groups or auto-assign by workspace role. Permissions inherit to subfolders; parent list/traverse is auto-granted. OneLake security supports enforcement by **authorized third-party engines**.
- **Note**: OneLake security grants **read/ReadWrite** at the OneLake layer; it doesn't grant the ability to create/manage Fabric items. Write via the Lakehouse UX for viewers isn't supported.

```text
OneLake security role (conceptual):
  Type: GRANT
  Permission: Read | ReadWrite
  Scope: Tables/dbo/Sales  (folder/table/schema)
  Members: [Entra group: Analysts]
  Constraints: exclude column [SSN]; RLS predicate Region = 'EU'
```

Sources:
- https://learn.microsoft.com/fabric/onelake/security/get-started-onelake-security
- https://learn.microsoft.com/fabric/onelake/security/data-access-control-model
- https://learn.microsoft.com/fabric/onelake/security/get-started-security
- https://learn.microsoft.com/fabric/data-engineering/lakehouse-sharing

---

## o-1-4-1 Choose between a Dataflow Gen2, a pipeline, and a notebook
- **Dataflow Gen2**: low/no-code **Power Query** experience with **170+ connectors** and **300+ transformations**; best for analysts who want visual data prep, data profiling, cleansing, and writing to multiple destinations (lakehouse, warehouse, eventhouse, Azure SQL DB). Adds **Fast Copy** (native, parallelized EL for `.csv`/`.parquet` — up to ~13× faster than Gen1 for pure copy) and Modern Evaluator/staging for shaping-heavy flows.
- **Pipeline (Data Factory)**: rich **orchestration** — logical groupings of activities, control flow, scheduling, parameters, and calling other items (including a Dataflow activity). Choose it when you need to coordinate multi-step workflows, movement across many connectors, and conditional/looping logic.
- **Notebook (Spark)**: code-first (**Python/PySpark, Scala, SQL, R**) with full Spark distributed compute and hundreds of libraries; best for complex/large-scale transformations, data science, and interactive exploration combining code + visuals + docs.
- Decision cues: no-/low-code visual prep → **Dataflow Gen2**; orchestrate & move data across steps/systems → **Pipeline**; code, heavy/complex logic, large-scale or ML → **Notebook**. Dataflows and pipelines are complementary (a pipeline can invoke a dataflow). For real-time/event ingestion prefer **Eventstreams** (covered in Domain 2/3).

Sources:
- https://learn.microsoft.com/fabric/fundamentals/decision-guide-pipeline-dataflow-spark
- https://learn.microsoft.com/fabric/data-factory/decision-guide-data-integration
- https://learn.microsoft.com/fabric/data-factory/decision-guide-data-transformation
- https://learn.microsoft.com/fabric/data-factory/transform-data

---

## o-1-4-2 Design and implement schedules and event-based triggers
- **Scheduled runs**: open a pipeline → **Home → Schedule** to run at intervals; add users/groups under **Failure notifications**. Fabric has a built-in **scheduler** (no publish step — **Save** stores, **Run** saves+executes). Tumbling-window triggers are expressed as interval schedules.
- **Event-based runs** use Fabric platform features — **Eventstreams** and **Activator (Reflex / Data Activator)** alerts. Start a pipeline/notebook when files arrive/are deleted in storage, on job events, or workspace events. Set up from the pipeline canvas **Trigger** button (opens **Set alert**) or directly in Activator.
- **OneLake events** and **Azure Blob Storage events** emit on file **Created/Updated/Deleted**; Activator consumes them to trigger Fabric items (pipelines, notebooks, Spark jobs, functions, Copy jobs) or Power Automate — enabling real-time, schedule-free processing. The created trigger is stored as a **Reflex** item in a workspace.
- Storage-event schema (CloudEvents-style) fields: `source`, `subject`, `type` (e.g., `Microsoft.Storage.BlobCreated`), `time`, `id`, `data`, `specversion`. Trigger parameters parsed from Subject/Topic are available in expressions as built-ins like `@pipeline()?.TriggerEvent?.FileName` and `?.FolderPath` (use `?` to handle NULLs during manual testing).
- **Activator → Trigger Fabric items**: rules can start Pipelines, Dataflows, Notebooks, Spark Job Definitions, User Data Functions, Copy jobs, or Publish business event; configure in the rule's **Action** section by picking an item from the OneLake catalog.

```text
@pipeline()?.TriggerEvent?.FileName     -- file name from a storage/OneLake event
@pipeline()?.TriggerEvent?.FolderPath   -- folder path from the event
```

Sources:
- https://learn.microsoft.com/fabric/data-factory/pipeline-runs
- https://learn.microsoft.com/fabric/real-time-hub/tutorial-build-event-driven-data-pipelines
- https://learn.microsoft.com/fabric/real-time-intelligence/data-activator/activator-trigger-fabric-items
- https://learn.microsoft.com/fabric/data-factory/compare-fabric-data-factory-and-azure-data-factory

---

## o-1-4-3 Orchestration patterns with notebooks and pipelines (parameters & dynamic expressions)
- **Parameters**: define on the pipeline canvas **Parameters** tab (**+ New** → name, data type, default value); use anywhere dynamic content is supported via **Add dynamic content** (parameters, system variables, functions, pipeline variables). Parameterize a **connection** by passing its **GUID**.
- **Variables**: define on the **Variables** tab (e.g., an integer `TestVariable` = 0); set with the **Set variable** activity and append with **Append variable**.
- **Expression language**: `@`-prefixed expressions, e.g. `@equals(variables('TestVariable'), 1)`, `@concat('Test_', formatDateTime(utcnow(),'yyyy-dd-MM'))`, `@activity('name').output.field`, `@pipeline().TriggerTime`. Use `[]` (not dot) to index a subfield with a parameter.
- **Control-flow activities**: **ForEach** (iterate an array via `@item()`; **Sequential** toggle, else parallel with `batchCount`), **Until** (loop until an expression is true), **If Condition**, **Switch**, **Filter**, **Get metadata**, **Fail**, **Wait**, plus **Set/Append variable**.
- **Invoke pipeline activity**: run another pipeline for modular/reusable patterns. The **new** Invoke pipeline can call pipelines **across workspaces** and even ADF/Synapse and monitor child pipelines; the **legacy** version is same-workspace only. Pass **parameters** to the child and optionally **waitOnCompletion** (default true).
- **Notebook activity**: run a notebook in a pipeline and pass **base parameters** (parameterize notebook cells tagged as parameters); use **high concurrency for pipelines running multiple notebooks** to share a Spark session. Notebook deployment supports **auto-binding** the default lakehouse/environment in deployment pipelines.
- Common pattern: a driver pipeline uses **Get metadata / Lookup** to list files → **ForEach** → inside it a **Notebook** or **Copy** activity referencing `@item()` → optional **Invoke pipeline** for reusable sub-flows; parameters/variables carry dynamic values across steps.

```json
// ForEach + ExecutePipeline (child) in a DataPipeline definition
{ "type": "ForEach",
  "typeProperties": {
    "items": { "type": "Expression", "value": "@activity('GetFiles').output.childItems" },
    "isSequential": false, "batchCount": 4,
    "activities": [
      { "type": "ExecutePipeline",
        "typeProperties": {
          "pipeline": { "referenceName": "LoadOneFile", "type": "PipelineReference" },
          "parameters": { "fileName": "@item().name" },
          "waitOnCompletion": true } } ] } }
```

Sources:
- https://learn.microsoft.com/fabric/data-factory/parameters
- https://learn.microsoft.com/fabric/data-factory/expression-language
- https://learn.microsoft.com/fabric/data-factory/activity-overview
- https://learn.microsoft.com/fabric/data-factory/foreach-activity
- https://learn.microsoft.com/fabric/data-factory/until-activity
- https://learn.microsoft.com/fabric/data-factory/invoke-pipeline-activity
- https://learn.microsoft.com/rest/api/fabric/articles/item-management/definitions/datapipeline-definition
