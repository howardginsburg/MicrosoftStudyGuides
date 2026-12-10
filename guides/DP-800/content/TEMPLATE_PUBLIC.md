# DP-800 Study Guide - Public Edition Content Contract

Author one domain as an HTML fragment for the independent, unofficial DP-800
guide. Follow `template/TEMPLATE.md` and `GENERATE_PUBLIC_STUDY_GUIDE.prompt.md`.
The outline below matches the official Skills Measured as of March 12, 2026.

## Clean-room and structure

- Use only the official blueprint and publicly available Microsoft Learn sources;
  paraphrase product facts, cite real Learn URLs, and write original examples and
  practice questions. Do not use courseware, decks, or real exam questions.
- Use one `section.domain` per file, with domain ID `domainN` and h1 ID `dN`.
  Each skill group has `sg-N-M` and h2 `g-N-M`; each objective has `obj-N-M-K`
  and h3 `o-N-M-K`, matching the outline exactly.
- For each objective include concept, facts, tips, original practice with rationale,
  and Learn links; include original code or diagrams where appropriate. Escape HTML
  in code. Reference only original diagram IDs present in the catalog.
- Check the product, version, compatibility level, and preview status before
  asserting availability. Treat credentials and retrieved content as sensitive.
- The domain source packs are `learn_src_d1.md`, `learn_src_d2.md`, and
  `learn_src_d3.md`. Verify sources and update research when necessary.

## Objective outline and required IDs

### Domain 1 - Design and develop database solutions (35-40%)

`domain1` / `d1`, file `domain1.html`

#### `g-1-1` 1.1 Design and implement database objects
- `o-1-1-1` 1.1.1 Design and implement tables, including data types, size, columns, indexes, and column store indexes
- `o-1-1-2` 1.1.2 Design and implement specialized tables, including in-memory, temporal, external, ledger, and graph
- `o-1-1-3` 1.1.3 Design and implement JSON columns and indexes
- `o-1-1-4` 1.1.4 Design and implement database constraints, including PRIMARY KEY, FOREIGN KEY, UNIQUE, CHECK, and DEFAULT
- `o-1-1-5` 1.1.5 Design and implement SEQUENCES
- `o-1-1-6` 1.1.6 Design and implement partitioning for tables and indexes

#### `g-1-2` 1.2 Implement programmability objects
- `o-1-2-1` 1.2.1 Create views
- `o-1-2-2` 1.2.2 Create scalar functions
- `o-1-2-3` 1.2.3 Create table-valued functions
- `o-1-2-4` 1.2.4 Create stored procedures
- `o-1-2-5` 1.2.5 Create triggers

#### `g-1-3` 1.3 Write advanced T-SQL code
- `o-1-3-1` 1.3.1 Write common table expressions (CTEs)
- `o-1-3-2` 1.3.2 Write queries that include window functions
- `o-1-3-3` 1.3.3 Write queries that include JSON functions, such as JSON_OBJECT, JSON_ARRAY, JSON_ARRAYAGG, JSON_CONTAINS, OPENJSON, and JSON_VALUE
- `o-1-3-4` 1.3.4 Write queries that include regular expressions, such as REGEXP_LIKE, REGEXP_REPLACE, REGEXP_SUBSTR, REGEXP_INSTR, REGEXP_COUNT, REGEXP_MATCHES, and REGEXP_SPLIT_TO_TABLE
- `o-1-3-5` 1.3.5 Write queries that include fuzzy string matching functions, such as EDIT_DISTANCE, EDIT_DISTANCE_SIMILARITY, and JARO_WINKLER_DISTANCE
- `o-1-3-6` 1.3.6 Write graph queries that use the MATCH operator
- `o-1-3-7` 1.3.7 Write correlated queries
- `o-1-3-8` 1.3.8 Implement error handling

#### `g-1-4` 1.4 Design and implement SQL solutions by using AI-assisted tools
- `o-1-4-1` 1.4.1 Interpret security impact of using AI-assisted tools
- `o-1-4-2` 1.4.2 Enable GitHub Copilot and Microsoft Copilot in Fabric
- `o-1-4-3` 1.4.3 Configure model and Model Context Protocol (MCP) tool options in a GitHub Copilot or Copilot in Fabric chat session
- `o-1-4-4` 1.4.4 Create and configure GitHub Copilot instruction files
- `o-1-4-5` 1.4.5 Connect to MCP server endpoints, including Microsoft SQL Server and Fabric lakehouse

### Domain 2 - Secure, optimize, and deploy database solutions (35-40%)

`domain2` / `d2`, file `domain2.html`

#### `g-2-1` 2.1 Implement data security and compliance
- `o-2-1-1` 2.1.1 Design and implement data encryption, including Always Encrypted and column-level encryption
- `o-2-1-2` 2.1.2 Design and implement Dynamic Data Masking
- `o-2-1-3` 2.1.3 Design and implement Row-Level Security (RLS)
- `o-2-1-4` 2.1.4 Design and implement object-level permissions
- `o-2-1-5` 2.1.5 Implement secure database access, including passwordless
- `o-2-1-6` 2.1.6 Implement auditing
- `o-2-1-7` 2.1.7 Secure model endpoints, including Managed Identity
- `o-2-1-8` 2.1.8 Secure GraphQL, REST, and MCP endpoints

#### `g-2-2` 2.2 Optimize database performance
- `o-2-2-1` 2.2.1 Recommend database configurations
- `o-2-2-2` 2.2.2 Preserve data integrity and consistency by using transaction isolation levels and concurrency controls
- `o-2-2-3` 2.2.3 Evaluate query performance by using query execution plans, dynamic management views (DMVs), Query Store, and Query Performance Insight
- `o-2-2-4` 2.2.4 Identify and resolve query performance issues, including blocking and deadlocks

#### `g-2-3` 2.3 Implement CI/CD by using SQL Database Projects
- `o-2-3-1` 2.3.1 Design and implement a testing strategy, including unit tests and integration tests
- `o-2-3-2` 2.3.2 Create and manage reference/static data in source control
- `o-2-3-3` 2.3.3 Create, build, and validate database models by using SQL Database Projects, including SDK-style models
- `o-2-3-4` 2.3.4 Configure source control for SQL Database Projects
- `o-2-3-5` 2.3.5 Manage branching, pull requests, and conflict resolution
- `o-2-3-6` 2.3.6 Implement secrets management
- `o-2-3-7` 2.3.7 Detect schema drift by using SQL Database Projects
- `o-2-3-8` 2.3.8 Update an SQL database project and deploy changes
- `o-2-3-9` 2.3.9 Design and implement controls for deployment pipelines, including branching policies, triggers in approvals, authentication tables, and code owners

#### `g-2-4` 2.4 Integrate SQL solutions with Azure services
- `o-2-4-1` 2.4.1 Create configuration files for Data API builder (DAB)
- `o-2-4-2` 2.4.2 Configure entities for REST and GraphQL, including data caching, pagination, searching, and filtering
- `o-2-4-3` 2.4.3 Configure REST or GraphQL endpoints
- `o-2-4-4` 2.4.4 Expose database objects, stored procedures, and views, including GraphQL relationships
- `o-2-4-5` 2.4.5 Configure and implement DAB deployment
- `o-2-4-6` 2.4.6 Recommend Azure Monitor configurations, including Application Insights and Log Analytics
- `o-2-4-7` 2.4.7 Handle changes by using change event streaming (CES), change data capture (CDC), Change Tracking, Azure Functions with SQL trigger binding, or Azure Logic Apps

### Domain 3 - Implement AI capabilities in database solutions (25-30%)

`domain3` / `d3`, file `domain3.html`

#### `g-3-1` 3.1 Design and implement models and embeddings
- `o-3-1-1` 3.1.1 Evaluate external models, including multimodal, multilanguage, sizes, and structured output
- `o-3-1-2` 3.1.2 Create and manage external models
- `o-3-1-3` 3.1.3 Choose an embedding maintenance method, including table triggers, Change Tracking, Azure Functions with SQL trigger binding, Azure Logic Apps, CDC, CES, and Microsoft Foundry
- `o-3-1-4` 3.1.4 Identify which columns to include in embeddings
- `o-3-1-5` 3.1.5 Design and implement chunks for embeddings
- `o-3-1-6` 3.1.6 Generate embeddings

#### `g-3-2` 3.2 Design and implement intelligent search
- `o-3-2-1` 3.2.1 Choose from full-text, semantic vector, and hybrid search
- `o-3-2-2` 3.2.2 Implement full-text search
- `o-3-2-3` 3.2.3 Design for vector data, including vector data type, vector indexes, and size
- `o-3-2-4` 3.2.4 Identify when to use vector-related types and functions for semantic searching, including VECTOR_NORMALIZE, VECTOR_DISTANCE, VECTORPROPERTY, and VECTOR_SEARCH
- `o-3-2-5` 3.2.5 Choose between using ANN and ENN for vector search
- `o-3-2-6` 3.2.6 Evaluate vector index types and metrics
- `o-3-2-7` 3.2.7 Implement vector search
- `o-3-2-8` 3.2.8 Implement hybrid search
- `o-3-2-9` 3.2.9 Implement reciprocal rank fusion (RRF)
- `o-3-2-10` 3.2.10 Evaluate performance of vector and hybrid search

#### `g-3-3` 3.3 Design and implement retrieval-augmented generation (RAG)
- `o-3-3-1` 3.3.1 Identify use cases for RAG
- `o-3-3-2` 3.3.2 Create a prompt by using the sp_invoke_external_rest_endpoint stored procedure
- `o-3-3-3` 3.3.3 Convert structured data to JSON for language model processing
- `o-3-3-4` 3.3.4 Send results to language model
- `o-3-3-5` 3.3.5 Extract language model responses