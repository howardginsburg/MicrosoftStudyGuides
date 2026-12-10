# Study Guide — PUBLIC EDITION — CONTENT TEMPLATE CONTRACT

> **This is an agent-facing contract.** The `GENERATE_PUBLIC_STUDY_GUIDE` prompt fills in `SC-200` and
> the objective outline (bottom section) from the official Skills Measured page, then hands one copy of
> this contract to each domain-authoring sub-agent. You don't edit it by hand.
> `guides/DP-600/content/TEMPLATE_PUBLIC.md` shows a fully filled-in version.

You are authoring ONE domain of a **shareable, clean-room** study guide for exam **`SC-200`** as an **HTML fragment**. A separate build step (`engine/build_public.py`) wraps it with CSS/JS and injects original SVG diagrams.

## ⛔ CLEAN-ROOM SOURCING RULE (most important)
- Ground **every** fact ONLY in your assigned **public Microsoft Learn source pack** (`learn_src_dN.md`), gathered from public Microsoft Learn documentation via the Microsoft Learn MCP tools.
- Do **NOT** use, reference, quote, or paraphrase any PowerPoint / instructor-deck / courseware / brain-dump material. If a fact isn't supported by the public source pack, omit it or keep it to well-known, non-copyrightable product facts — never invent specifics.
- Paraphrase in your own words. Never paste passages from Learn verbatim.
- Every external link must resolve to `learn.microsoft.com` (the build fails otherwise).

## Heading hierarchy (drives the auto Table of Contents)
- `<h1>` = the Domain (one per file). `<h2>` = skill group. `<h3>` = individual objective.
- EVERY h1/h2/h3 MUST have the stable `id` specified in the outline below.

## Wrapper structure
```html
<section class="domain" id="domainN" data-domain="N">
  <h1 id="dN">Domain N — ... <span class="weight">25–30%</span></h1>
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
   Use only ids listed in `diagram_catalog.md`. Do NOT write raster `<img>` tags or reference any .png/slide. The build injects the inline SVG.
4. **Code** (for query/scripting objectives) — `<div class="code"><pre><code class="lang-sql">...</code></pre></div>`.
   Supported languages: `lang-sql`, `lang-kql`, `lang-dax`, `lang-python`, `lang-m`, `lang-json`,
   `lang-powershell`, `lang-bash`, `lang-csharp`, `lang-javascript`, `lang-typescript`, `lang-yaml`,
   `lang-bicep`. Any other `lang-<x>` still gets generic highlighting; to enrich one, add it to
   `engine/languages.json` (never edit the engine code). Use lowercase/alphanumeric ids (e.g. `csharp`, not `c#`).
   Author minimal, correct, ORIGINAL examples. HTML-escape `<`, `>`, `&` inside code.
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
Use the real public Microsoft Learn URLs recorded in your source pack for this objective (1–3 links).

## Writing rules
- Technical accuracy is paramount; follow the source pack's specifics exactly.
- Depth: thorough but tight — precise bullets and short paragraphs.
- Cover EVERY objective in the outline; don't merge or skip.
- Include ≥1 code example for every query/scripting/optimize objective.
- SCOPE GUARD: include exactly the measured skills; exclude anything not on the published Skills Measured list.
- Output ONLY the HTML fragment (one top-level `<section class="domain">…</section>`). No markdown, no code fences, no commentary.

## Objective outline & required IDs
<!-- Paste the exam's real domains, weightings, skill groups, and objectives here, each with its
     stable id (domainN / dN / g-N-M / sg-N-M / o-N-M-K / obj-N-M-K), one file per domain
     (domain1.html id="domain1", etc.). See guides/DP-600/content/TEMPLATE_PUBLIC.md for a model. -->


## SC-200 outline (skills measured as of October 21, 2026)

### Domain 1: Manage a security operations environment (40–45%) — domain1 / d1

#### 1.1 Configure automation for Microsoft Defender XDR and Microsoft Sentinel — sg-1-1 / g-1-1

- 1.1.1 Configure email notifications in Microsoft Defender XDR, including incidents, actions, and threat analytics — obj-1-1-1 / o-1-1-1
- 1.1.2 Configure alert notifications in Microsoft Defender XDR, including tuning, suppression, and correlation — obj-1-1-2 / o-1-1-2
- 1.1.3 Configure Microsoft Defender for Endpoint advanced features — obj-1-1-3 / o-1-1-3
- 1.1.4 Configure rules settings in Microsoft Defender for Endpoint — obj-1-1-4 / o-1-1-4
- 1.1.5 Configure custom data collection in Microsoft Defender for Endpoint — obj-1-1-5 / o-1-1-5
- 1.1.6 Configure security policies for Microsoft Defender for Endpoint, including attack surface reduction (ASR) rules — obj-1-1-6 / o-1-1-6
- 1.1.7 Manage automated investigation and response capabilities in Microsoft Defender XDR — obj-1-1-7 / o-1-1-7
- 1.1.8 Configure automatic attack disruption in Microsoft Defender XDR — obj-1-1-8 / o-1-1-8
- 1.1.9 Configure and manage device groups, permissions, and automation levels in Microsoft Defender for Endpoint — obj-1-1-9 / o-1-1-9
- 1.1.10 Create and configure automation rules in Microsoft Sentinel — obj-1-1-10 / o-1-1-10
- 1.1.11 Create and configure Microsoft Sentinel playbooks — obj-1-1-11 / o-1-1-11

#### 1.2 Configure the Microsoft Sentinel SIEM and platform — sg-1-2 / g-1-2

- 1.2.1 Specify Microsoft Sentinel roles — obj-1-2-1 / o-1-2-1
- 1.2.2 Manage data retention for XDR and Microsoft Sentinel tables, including Analytics, Data lake, and XDR tiers — obj-1-2-2 / o-1-2-2
- 1.2.3 Create and configure Microsoft Sentinel workbooks — obj-1-2-3 / o-1-2-3
- 1.2.4 Optimize the Microsoft Sentinel platform, including SOC optimization recommendations — obj-1-2-4 / o-1-2-4

#### 1.3 Ingest data into the Microsoft Sentinel SIEM and platform — sg-1-3 / g-1-3

- 1.3.1 Select data connectors based on data source requirements, including Windows logs and security events — obj-1-3-1 / o-1-3-1
- 1.3.2 Configure collection of Windows Security events by using Windows Security Events via AMA, including data collection rules — obj-1-3-2 / o-1-3-2
- 1.3.3 Plan and configure collection of Windows Security events by using Windows Event Forwarding (WEF) — obj-1-3-3 / o-1-3-3
- 1.3.4 Plan and configure Syslog via AMA and Common Event Format (CEF) via AMA connectors — obj-1-3-4 / o-1-3-4
- 1.3.5 Configure collection of Azure activity logs by using Azure Policy and resource diagnostic settings — obj-1-3-5 / o-1-3-5
- 1.3.6 Ingest threat indicators into Microsoft Sentinel — obj-1-3-6 / o-1-3-6
- 1.3.7 Create custom log tables in the workspace to store ingested data — obj-1-3-7 / o-1-3-7

#### 1.4 Configure detections — sg-1-4 / g-1-4

- 1.4.1 Create custom detection rules by using Advanced Hunting in Microsoft Defender XDR — obj-1-4-1 / o-1-4-1
- 1.4.2 Manage custom detection rules in Microsoft Defender XDR — obj-1-4-2 / o-1-4-2
- 1.4.3 Configure and manage analytics rules in Microsoft Sentinel SIEM, including scheduled, near-real time (NRT), threat intelligence, and machine learning — obj-1-4-3 / o-1-4-3
- 1.4.4 Analyze attack vector coverage by using the MITRE ATT&CK matrix — obj-1-4-4 / o-1-4-4
- 1.4.5 Configure anomalies in Microsoft Sentinel — obj-1-4-5 / o-1-4-5

### Domain 2: Respond to security incidents (35–40%) — domain2 / d2

#### 2.1 Respond to alerts and incidents in Microsoft Defender XDR — sg-2-1 / g-2-1

- 2.1.1 Investigate and remediate threats by using Microsoft Defender for Office 365, including automatic attack disruption — obj-2-1-1 / o-2-1-1
- 2.1.2 Investigate and remediate threats or compromised entities identified by Microsoft Purview — obj-2-1-2 / o-2-1-2
- 2.1.3 Investigate and remediate alerts and incidents identified by Microsoft Defender for Cloud workload protections — obj-2-1-3 / o-2-1-3
- 2.1.4 Investigate and remediate security risks identified by Microsoft Defender for Cloud Apps — obj-2-1-4 / o-2-1-4
- 2.1.5 Investigate and remediate compromised identities that are identified by Microsoft Entra ID — obj-2-1-5 / o-2-1-5
- 2.1.6 Investigate and remediate security alerts from Microsoft Defender for Identity — obj-2-1-6 / o-2-1-6
- 2.1.7 Investigate and remediate alerts and incidents identified by Microsoft Sentinel — obj-2-1-7 / o-2-1-7
- 2.1.8 Investigate incidents by using agentic AI, including embedded Microsoft Security Copilot — obj-2-1-8 / o-2-1-8
- 2.1.9 Investigate complex attacks, such as multi-stage, multi-domain, and lateral movement — obj-2-1-9 / o-2-1-9
- 2.1.10 Manage security incidents by using case management — obj-2-1-10 / o-2-1-10

#### 2.2 Respond to alerts and incidents in Microsoft Defender for Endpoint — sg-2-2 / g-2-2

- 2.2.1 Investigate device timelines — obj-2-2-1 / o-2-2-1
- 2.2.2 Perform actions on the device, including live response and collecting investigation packages — obj-2-2-2 / o-2-2-2
- 2.2.3 Perform evidence and entity investigation — obj-2-2-3 / o-2-2-3
- 2.2.4 Investigate and remediate incidents identified by automatic attack disruption — obj-2-2-4 / o-2-2-4

#### 2.3 Investigate Microsoft 365 activities to identify threats — sg-2-3 / g-2-3

- 2.3.1 Investigate threats by using Microsoft Purview Audit — obj-2-3-1 / o-2-3-1
- 2.3.2 Investigate threats by using Content search in Microsoft Purview eDiscovery — obj-2-3-2 / o-2-3-2
- 2.3.3 Investigate threats by using Microsoft Graph activity logs — obj-2-3-3 / o-2-3-3

### Domain 3: Perform threat hunting (20–25%) — domain3 / d3

#### 3.1 Detect threats by using Microsoft Defender XDR — sg-3-1 / g-3-1

- 3.1.1 Identify the appropriate table to use in a KQL query — obj-3-1-1 / o-3-1-1
- 3.1.2 Identify threats by using Kusto Query Language (KQL) — obj-3-1-2 / o-3-1-2
- 3.1.3 Create Advanced Hunting queries — obj-3-1-3 / o-3-1-3
- 3.1.4 Interpret threat analytics in Microsoft Defender XDR — obj-3-1-4 / o-3-1-4
- 3.1.5 Create hunting graphs, including blast radius — obj-3-1-5 / o-3-1-5
- 3.1.6 Analyze relationships between entities by using Sentinel Graph — obj-3-1-6 / o-3-1-6

#### 3.2 Detect threats by using the Microsoft Sentinel platform — sg-3-2 / g-3-2

- 3.2.1 Create and monitor hunting queries — obj-3-2-1 / o-3-2-1
- 3.2.2 Create and manage KQL jobs in Data lake — obj-3-2-2 / o-3-2-2
- 3.2.3 Create and manage Summary rule tables for querying — obj-3-2-3 / o-3-2-3
- 3.2.4 Hunt for threats by using Notebooks, including connection to the Sentinel MCP Server — obj-3-2-4 / o-3-2-4

