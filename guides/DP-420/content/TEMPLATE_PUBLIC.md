# DP-420 Study Guide — PUBLIC EDITION — CONTENT TEMPLATE CONTRACT

Exam: **DP-420 — Building AI Applications with Azure Cosmos DB** → *Microsoft Certified: Azure Cosmos DB AI Developer Associate*.
Skills measured as of **October 6, 2026**. Passing score 700. Candidates develop with **C# or Python**.
Blueprint: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/dp-420

You are authoring ONE domain of a **shareable, clean-room** DP-420 study guide as an **HTML fragment**. A separate build step wraps it with CSS/JS and injects original SVG diagrams.

## 🎯 Goal: teach the Skills Measured
- The guide must **teach** every blueprint bullet so a learner can pass the exam and do the job: explain the concept, the decision it supports, how to implement it in C#/Python and the NoSQL query language, and the traps that distinguish similar options.
- Write in a **learner-facing voice**. No meta or process commentary — never describe content as provisional, historical, introductory, draft, or "needs verification". If a fact cannot be confirmed from Learn, omit it.

## ⛔ CLEAN-ROOM SOURCING RULE (most important)
- Ground **every** fact ONLY in public Microsoft Learn documentation (source pack `learn_src_current.md`).
- Do **NOT** use, reference, quote, or paraphrase any PowerPoint/instructor-deck material. If a fact isn't supported by Learn, omit it or keep it to well-known, non-copyrightable product facts — never invent specifics.
- Paraphrase in your own words. Never paste passages from Learn verbatim.
- Hyperlinks go to **learn.microsoft.com only**.

## Heading hierarchy (drives the auto Table of Contents)
- `<h1>` = the Domain (one per file). `<h2>` = skill group. `<h3>` = individual objective (one blueprint bullet).
- EVERY h1/h2/h3 MUST have the stable `id` specified in the outline below.

## Wrapper structure
```html
<section class="domain" id="domainN" data-domain="N">
  <h1 id="dN">Domain N — ... <span class="weight">40–45%</span></h1>
  <p class="domain-intro">1–3 sentence orientation.</p>
  <section class="skillgroup" id="sg-N-M">
    <h2 id="g-N-M">N.M ...</h2>
    <section class="objective" id="obj-N-M-K" data-skill="...">
      <h3 id="o-N-M-K">N.M.K ...</h3>
      ...blocks...
    </section>
  </section>
</section>
```

## Blocks INSIDE each `<section class="objective">` (in order; omit a block only if truly N/A)
1. **Concept** — `<div class="concept"><p>...</p></div>` — what it is / why / how. 1–3 short paragraphs, own words.
2. **Key facts** — `<div class="facts"><h4>Key facts</h4><ul><li>...</li></ul></div>` — testable specifics (settings, RU costs, limits, defaults, steps).
3. **Diagram** (where a visual genuinely helps) — `<figure class="diagram" data-svg="DIAGRAM-ID"><figcaption>Caption in your words.</figcaption></figure>`. Use only ids listed below / in `diagram_catalog.md`. No raster `<img>` tags.
4. **Code** — `<div class="code"><pre><code class="lang-csharp">...</code></pre></div>`.
   SDK code in **`lang-csharp`** or **`lang-python`**; NoSQL queries in **`lang-sql`**; policies in `lang-json`; also `lang-bash`, `lang-powershell`, `lang-bicep`, `lang-kql`. HTML-escape `<`, `>`, `&` inside code. Author minimal, correct, ORIGINAL examples; parameterize queries.
5. **Callouts** (optional): `<div class="callout key">`, `<div class="callout tip">`, `<div class="callout warn">` with `<b>Key:/Tip:/Gotcha:</b>`.
6. **Exam tips & gotchas** — `<div class="tips"><h4>Exam tips &amp; gotchas</h4><ul><li>...</li></ul></div>` — 2–5 distinguishing points.
7. **Practice** — `<div class="practice"><h4>Practice</h4>` then 2–4 ORIGINAL questions:
```html
<details class="q"><summary><b>Q1.</b> Scenario/question?</summary>
<div class="answer"><b>Answer:</b> correct choice. <em>Why:</em> concise rationale.</div></details>
```
then `</div>`. Never reproduce real exam items.
8. **Learn more (citations)** — REQUIRED, last block in each objective:
```html
<div class="learn-more"><b>Learn more</b>
<ul>
  <li><a href="https://learn.microsoft.com/...">Page title</a></li>
</ul></div>
```

## Writing rules
- Technical accuracy is paramount (RU model, partition-key rules, consistency levels, change feed modes, vector/full-text policies, backup modes, RBAC planes).
- Thorough but tight — precise bullets and short paragraphs.
- Cover EVERY objective in the outline; don't merge or skip.
- Include ≥1 code example (C# or Python, and/or `lang-sql`) for every SDK, query, indexing, vector, and full-text objective.
- SCOPE GUARD: the exam centers on **Azure Cosmos DB for NoSQL**. Do not teach retired topics (analytical store / Synapse Link, server-side JavaScript, legacy data-movement tools).
- Validate tag balance: `<section`/`</section>` and `<div`/`</div>` counts must match in each fragment.
- Output ONLY the HTML fragment (one top-level `<section class="domain">…</section>`). No markdown, no code fences, no commentary.

## Objective outline & required IDs (Skills measured as of October 6, 2026)

### Domain 1 — Design and develop database solutions (40–45%) → current-domain1.html, id="domain1"
- h2 `g-1-1` "1.1 Evaluate resource models and SDK solutions" (sg-1-1)
  - `o-1-1-1` 1.1.1 Evaluate consistency levels
  - `o-1-1-2` 1.1.2 Evaluate Request Unit (RU) consumption requirements
  - `o-1-1-3` 1.1.3 Evaluating and configuring appropriate throughput
  - `o-1-1-4` 1.1.4 Configure account-level and container-level settings
  - `o-1-1-5` 1.1.5 Create and manage database and containers
  - `o-1-1-6` 1.1.6 Initialize SDK clients and connections
- h2 `g-1-2` "1.2 Implement database operations" (sg-1-2)
  - `o-1-2-1` 1.2.1 Implement queries, parameterized queries, paging, and continuation tokens
  - `o-1-2-2` 1.2.2 Implement point read operations
  - `o-1-2-3` 1.2.3 Implement create, replace, update, patch and delete operations
  - `o-1-2-4` 1.2.4 Implement bulk, batch, and transactional operations
  - `o-1-2-5` 1.2.5 Configure Time to Live (TTL)
  - `o-1-2-6` 1.2.6 Implement concurrency control mechanisms
- h2 `g-1-3` "1.3 Design and implement data models and partitioning strategies" (sg-1-3)
  - `o-1-3-1` 1.3.1 Design data models for access patterns and operational requirements
  - `o-1-3-2` 1.3.2 Design and select partition keys based on cardinality, access patterns, and write distribution requirements
  - `o-1-3-3` 1.3.3 Determine when to embed or reference related data
  - `o-1-3-4` 1.3.4 Evaluate the impact of partition key selection on scalability and performance
  - `o-1-3-5` 1.3.5 Implement hierarchical partition keys (HPKs) and multi-tenant partitioning strategies
  - `o-1-3-6` 1.3.6 Implement synthetic partition keys
  - `o-1-3-7` 1.3.7 Identify partitioning anti-patterns and partitioning issues during solution reviews
  - `o-1-3-8` 1.3.8 Estimate workload cost requirements
- h2 `g-1-4` "1.4 Implement change feed" (sg-1-4)
  - `o-1-4-1` 1.4.1 Implement change feed operations
  - `o-1-4-2` 1.4.2 Differentiate between change feed processor and pull mode models
  - `o-1-4-3` 1.4.3 Configure lease containers
  - `o-1-4-4` 1.4.4 Implement change feed processing using latest mode or all versions and delete
  - `o-1-4-5` 1.4.5 Implement copy container jobs
- h2 `g-1-5` "1.5 Design and implement Azure Cosmos DB solutions by using AI-assisted tools" (sg-1-5)
  - `o-1-5-1` 1.5.1 Implement Agent Kit to follow Azure Cosmos DB development recommended solutions
  - `o-1-5-2` 1.5.2 Implement Agent Kit to accelerate AI application development

### Domain 2 — Secure, optimize, and deploy database solutions (30–35%) → current-domain2.html, id="domain2"
- h2 `g-2-1` "2.1 Implement database security controls" (sg-2-1)
  - `o-2-1-1` 2.1.1 Configure authentication mechanisms
  - `o-2-1-2` 2.1.2 Configure authorization controls
  - `o-2-1-3` 2.1.3 Configure network security
  - `o-2-1-4` 2.1.4 Configure dynamic data masking
- h2 `g-2-2` "2.2 Implement availability and recovery solutions" (sg-2-2)
  - `o-2-2-1` 2.2.1 Configure backup and restore solutions
  - `o-2-2-2` 2.2.2 Implement multi-region read and write configurations
  - `o-2-2-3` 2.2.3 Configure partition failover solutions
- h2 `g-2-3` "2.3 Optimize and remediate database performance" (sg-2-3)
  - `o-2-3-1` 2.3.1 Optimize query performance
  - `o-2-3-2` 2.3.2 Analyze query performance metrics
  - `o-2-3-3` 2.3.3 Analyze index performance metrics
  - `o-2-3-4` 2.3.4 Monitor end-to-end latency against service objectives
  - `o-2-3-5` 2.3.5 Configure Azure Monitor alerts
  - `o-2-3-6` 2.3.6 Analyze diagnostic logs in Log Analytics
- h2 `g-2-4` "2.4 Implement Fleet management and monitoring across multiple accounts and subscriptions" (sg-2-4)
  - `o-2-4-1` 2.4.1 Configure Fleet level throughput management
  - `o-2-4-2` 2.4.2 Configure Fleet monitoring with fleet analytics

### Domain 3 — Implement AI and analytics capabilities in database solutions (20–25%) → current-domain3.html, id="domain3"
- h2 `g-3-1` "3.1 Design and implement AI retrieval" (sg-3-1)
  - `o-3-1-1` 3.1.1 Design and implement full-text search
  - `o-3-1-2` 3.1.2 Design for vector data, including vector data type, vector indexes, and size
  - `o-3-1-3` 3.1.3 Design and implement vector partitioning and sharded DiskANN implementations
  - `o-3-1-4` 3.1.4 Implement vector search
  - `o-3-1-5` 3.1.5 Design and implement hybrid search
  - `o-3-1-6` 3.1.6 Optimize full-text and vector performance
  - `o-3-1-7` 3.1.7 Design and implement Retrieval-Augmented Generation (RAG)
- h2 `g-3-2` "3.2 Design and implement agent memory stores" (sg-3-2)
  - `o-3-2-1` 3.2.1 Design durable memory stores
  - `o-3-2-2` 3.2.2 Implement conversation state
  - `o-3-2-3` 3.2.3 Implement semantic memory
- h2 `g-3-3` "3.3 Design and implement operational analytics on Azure Cosmos DB" (sg-3-3)
  - `o-3-3-1` 3.3.1 Choose between Azure Cosmos DB and Cosmos DB in Microsoft Fabric
  - `o-3-3-2` 3.3.2 Configure and monitor data mirroring into Microsoft Fabric
  - `o-3-3-3` 3.3.3 Query Azure Cosmos DB mirrored JSON data in Microsoft Fabric with T-SQL and Spark
  - `o-3-3-4` 3.3.4 Read and write data into Azure Cosmos DB from Microsoft Fabric with Cosmos DB Spark connector

### Appendices → appendices.html, id="appendix" (h2 `g-9-N`); Front matter → frontmatter.html, id="front" (h2 `g-0-N`)

## Diagram ids (from `diagram_catalog.md`)
cosmos-hierarchy, request-units, throughput-modes, logical-physical-partitions, partition-key-quality,
synthetic-partition-key, hierarchical-partition-key, embed-vs-reference, consistency-levels,
global-distribution, multi-region-writes, connectivity-modes, point-vs-query, transactional-batch,
change-feed, change-feed-patterns, indexing-policy, composite-index, integrated-cache, backup-modes,
security-layers, rbac-planes, devops-arm, ttl, monitor-metrics, change-feed-modes, container-copy,
agent-kit, dynamic-data-masking, partition-failover, latency-slo, fleet-pooling, full-text-search,
vector-index-types, sharded-diskann, hybrid-search-rrf, rag-pipeline, agent-memory,
cosmos-fabric-choice, fabric-mirroring

(The catalog also contains `analytical-store-htap` and `data-movement`; they illustrate retired topics — do not use them.)
