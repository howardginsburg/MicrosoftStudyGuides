# DP-700 Study Guide — PUBLIC EDITION — CONTENT TEMPLATE CONTRACT

You are authoring ONE domain of a **shareable, clean-room** DP-700 study guide as an **HTML fragment**. A separate build step wraps it with CSS/JS and injects original SVG diagrams.

## ⛔ CLEAN-ROOM SOURCING RULE (most important)
- Ground **every** fact ONLY in your assigned **public Microsoft Learn source pack** (`learn_src_dN.md`) — which was gathered from public Microsoft Learn documentation.
- Do **NOT** use, reference, quote, or paraphrase any PowerPoint/instructor-deck material. Do not read deck files. If a fact isn't supported by the public source pack, either omit it or keep it to well-known, non-copyrightable product facts — never invent specifics.
- Paraphrase in your own words. Never paste passages from Learn verbatim; state facts plainly.

## Heading hierarchy (drives the auto Table of Contents)
- `<h1>` = the Domain (one per file). `<h2>` = skill group. `<h3>` = individual objective.
- EVERY h1/h2/h3 MUST have the stable `id` specified in the outline below.

## Wrapper structure
```html
<section class="domain" id="domainN" data-domain="N">
  <h1 id="dN">Domain N — ... <span class="weight">30–35%</span></h1>
  <p class="domain-intro">1–3 sentence orientation.</p>
  <section class="skillgroup" id="sg-N-1">
    <h2 id="g-N-1">N.1 ...</h2>
    <section class="objective" id="obj-N-1-1" data-skill="...">
      <h3 id="o-N-1-1">N.1.1 ...</h3>
      ...blocks...
    </section>
  </section>
</section>
```

## Blocks INSIDE each `<section class="objective">` (in order; omit a block only if truly N/A)
1. **Concept** — `<div class="concept"><p>...</p></div>` — what it is / why / how. 1–3 short paragraphs, own words.
2. **Key facts** — `<div class="facts"><h4>Key facts</h4><ul><li>...</li></ul></div>` — testable specifics (settings, roles, limits, steps, defaults).
3. **Diagram** (where a visual genuinely helps) — reference an ORIGINAL SVG from the diagram library BY ID:
   `<figure class="diagram" data-svg="DIAGRAM-ID"><figcaption>Caption in your words.</figcaption></figure>`
   Use only ids listed in `diagram_catalog.md`. Do NOT write raster `<img>` tags, do NOT reference any .png/slide. The build injects the inline SVG.
4. **Code** (for SQL/KQL/PySpark/JSON objectives) — `<div class="code"><pre><code class="lang-sql">...</code></pre></div>`. Languages: `lang-sql`, `lang-kql`, `lang-python`, `lang-json`, `lang-powershell`, `lang-bash`, `lang-yaml`. Author minimal, correct, ORIGINAL examples. HTML-escape `<`, `>`, `&` inside code.
5. **Callouts** (optional): `<div class="callout key">`, `<div class="callout tip">`, `<div class="callout warn">` with `<b>Key:/Tip:/Gotcha:</b>`.
6. **Exam tips & gotchas** — `<div class="tips"><h4>Exam tips &amp; gotchas</h4><ul><li>...</li></ul></div>` — 2–5 distinguishing points.
7. **Practice** — `<div class="practice"><h4>Practice</h4>` then 2–4 ORIGINAL questions:
```html
<details class="q"><summary><b>Q1.</b> Scenario/question?</summary>
<div class="answer"><b>Answer:</b> correct choice. <em>Why:</em> concise rationale.</div></details>
```
then `</div>`. Questions must be your own original scenarios — never reproduce real exam items.
8. **Learn more (citations)** — REQUIRED, last block in each objective:
```html
<div class="learn-more"><b>Learn more</b>
<ul>
  <li><a href="FULL_LEARN_URL">Page title</a></li>
</ul></div>
```
Use the real public Microsoft Learn URLs recorded in your source pack for this objective (1–3 links). These reinforce that the guide is grounded in public docs.

## Writing rules
- Technical accuracy is paramount; where the source pack gives specifics (e.g., Delta OPTIMIZE/V-Order, incremental copy watermark patterns, KQL update policies, Spark pool sizing, deployment pipeline rules), follow them exactly.
- Depth: thorough but tight — precise bullets and short paragraphs.
- Cover EVERY objective in the outline; don't merge or skip.
- Include ≥1 code example for every transformation objective (PySpark/SQL/KQL) in Domain 2 and every optimization/error objective in Domain 3 where code clarifies the point.
- SCOPE GUARD: this is a **data engineering** exam. Focus on lakehouse/warehouse/pipeline/Spark/Real-Time Intelligence engineering. Semantic-model *authoring* deep-dives (DAX modeling, calculation groups) belong to DP-600 — here only cover semantic model **refresh monitoring** and Direct Lake as they pertain to data engineering.
- Output ONLY the HTML fragment (one top-level `<section class="domain">…</section>`). No markdown, no code fences, no commentary.
- HTML HYGIENE: every `<section>`/`<div>` you open must close. Count tags before finishing — unbalanced `</div>` breaks the left nav.

## Objective outline & required IDs

### Domain 1 — Implement and manage an analytics solution (30–35%) → domain1.html, id="domain1"
- h2 `g-1-1` "1.1 Configure Microsoft Fabric workspace settings"
  - `o-1-1-1` 1.1.1 Configure Spark workspace settings
  - `o-1-1-2` 1.1.2 Configure domain workspace settings
  - `o-1-1-3` 1.1.3 Configure OneLake workspace settings
  - `o-1-1-4` 1.1.4 Configure Apache Airflow workspace settings
- h2 `g-1-2` "1.2 Implement lifecycle management in Fabric"
  - `o-1-2-1` 1.2.1 Configure version control
  - `o-1-2-2` 1.2.2 Implement database projects
  - `o-1-2-3` 1.2.3 Create and configure deployment pipelines
- h2 `g-1-3` "1.3 Configure security and governance"
  - `o-1-3-1` 1.3.1 Implement workspace-level access controls
  - `o-1-3-2` 1.3.2 Implement item-level access controls
  - `o-1-3-3` 1.3.3 Implement row-level, column-level, object-level, and folder/file-level access controls
  - `o-1-3-4` 1.3.4 Implement dynamic data masking
  - `o-1-3-5` 1.3.5 Apply sensitivity labels to items
  - `o-1-3-6` 1.3.6 Endorse items
  - `o-1-3-7` 1.3.7 Implement and use Microsoft Fabric audit logs
  - `o-1-3-8` 1.3.8 Configure and implement OneLake security
- h2 `g-1-4` "1.4 Orchestrate processes"
  - `o-1-4-1` 1.4.1 Choose between a Dataflow Gen2, a pipeline, and a notebook
  - `o-1-4-2` 1.4.2 Design and implement schedules and event-based triggers
  - `o-1-4-3` 1.4.3 Implement orchestration patterns with notebooks and pipelines, including parameters and dynamic expressions

### Domain 2 — Ingest and transform data (30–35%) → domain2.html, id="domain2"
- h2 `g-2-1` "2.1 Design and implement loading patterns"
  - `o-2-1-1` 2.1.1 Design and implement full and incremental data loads
  - `o-2-1-2` 2.1.2 Prepare data for loading into a dimensional model
  - `o-2-1-3` 2.1.3 Design and implement a loading pattern for streaming data
- h2 `g-2-2` "2.2 Ingest and transform batch data"
  - `o-2-2-1` 2.2.1 Choose an appropriate data store
  - `o-2-2-2` 2.2.2 Choose between Dataflows Gen2, notebooks, KQL, and T-SQL for data transformation
  - `o-2-2-3` 2.2.3 Create and manage OneLake shortcuts
  - `o-2-2-4` 2.2.4 Implement mirroring
  - `o-2-2-5` 2.2.5 Ingest data by using pipelines
  - `o-2-2-6` 2.2.6 Transform data by using PySpark, SQL, and KQL
  - `o-2-2-7` 2.2.7 Denormalize data
  - `o-2-2-8` 2.2.8 Group and aggregate data
  - `o-2-2-9` 2.2.9 Handle duplicate, missing, and late-arriving data
- h2 `g-2-3` "2.3 Ingest and transform streaming data"
  - `o-2-3-1` 2.3.1 Choose an appropriate streaming engine
  - `o-2-3-2` 2.3.2 Choose between native tables and OneLake shortcuts in Real-Time Intelligence
  - `o-2-3-3` 2.3.3 Choose between query acceleration for OneLake shortcuts and standard OneLake shortcuts in Real-Time Intelligence
  - `o-2-3-4` 2.3.4 Process data by using Eventstreams
  - `o-2-3-5` 2.3.5 Process data by using Spark structured streaming
  - `o-2-3-6` 2.3.6 Process data by using KQL
  - `o-2-3-7` 2.3.7 Create windowing functions

### Domain 3 — Monitor and optimize an analytics solution (30–35%) → domain3.html, id="domain3"
- h2 `g-3-1` "3.1 Monitor Fabric items"
  - `o-3-1-1` 3.1.1 Monitor data ingestion
  - `o-3-1-2` 3.1.2 Monitor data transformation
  - `o-3-1-3` 3.1.3 Monitor semantic model refresh
  - `o-3-1-4` 3.1.4 Configure alerts
- h2 `g-3-2` "3.2 Identify and resolve errors"
  - `o-3-2-1` 3.2.1 Identify and resolve pipeline errors
  - `o-3-2-2` 3.2.2 Identify and resolve Dataflow Gen2 errors
  - `o-3-2-3` 3.2.3 Identify and resolve notebook errors
  - `o-3-2-4` 3.2.4 Identify and resolve Eventhouse errors
  - `o-3-2-5` 3.2.5 Identify and resolve Eventstream errors
  - `o-3-2-6` 3.2.6 Identify and resolve T-SQL errors
  - `o-3-2-7` 3.2.7 Identify and resolve OneLake shortcut errors
- h2 `g-3-3` "3.3 Optimize performance"
  - `o-3-3-1` 3.3.1 Optimize a lakehouse table
  - `o-3-3-2` 3.3.2 Optimize a pipeline
  - `o-3-3-3` 3.3.3 Optimize a data warehouse
  - `o-3-3-4` 3.3.4 Optimize Eventstreams and Eventhouses
  - `o-3-3-5` 3.3.5 Optimize Spark performance
  - `o-3-3-6` 3.3.6 Optimize query performance
