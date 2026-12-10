# Study Guide — PUBLIC EDITION — CONTENT TEMPLATE CONTRACT

> **This is an agent-facing contract.** The `GENERATE_PUBLIC_STUDY_GUIDE` prompt fills in `<EXAM>` and
> the objective outline (bottom section) from the official Skills Measured page, then hands one copy of
> this contract to each domain-authoring sub-agent. You don't edit it by hand.
> `guides/DP-600/content/TEMPLATE_PUBLIC.md` shows a fully filled-in version.

You are authoring ONE domain of a **shareable, clean-room** study guide for exam **`AZ-802`** as an **HTML fragment**. A separate build step (`engine/build_public.py`) wraps it with CSS/JS and injects original SVG diagrams.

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

## AZ-802 blueprint outline

Source: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-802

This outline reserves stable IDs for all 115 objectives.

### Domain 1 — Deploy and manage AD DS (20–25%) (`domain1` / `d1`)
- `sg-1-1` / `g-1-1` 1.1 Deploy and manage AD DS domain controllers
  - `obj-1-1-1` / `o-1-1-1` 1.1.1 Deploy and manage domain controllers locally
  - `obj-1-1-2` / `o-1-1-2` 1.1.2 Deploy and manage domain controllers in Azure
  - `obj-1-1-3` / `o-1-1-3` 1.1.3 Deploy Read-Only Domain Controllers (RODCs)
  - `obj-1-1-4` / `o-1-1-4` 1.1.4 Manage account security on an RODC
  - `obj-1-1-5` / `o-1-1-5` 1.1.5 Manage and troubleshoot Flexible Single-Master Operations (FSMO) roles
- `sg-1-2` / `g-1-2` 1.2 Configure and manage multi-site, multi-domain, and multi-forest environments
  - `obj-1-2-1` / `o-1-2-1` 1.2.1 Configure domain and forest trust relationships
  - `obj-1-2-2` / `o-1-2-2` 1.2.2 Configure and manage AD DS sites
  - `obj-1-2-3` / `o-1-2-3` 1.2.3 Configure and manage AD DS replication
- `sg-1-3` / `g-1-3` 1.3 Create and manage AD DS security principals
  - `obj-1-3-1` / `o-1-3-1` 1.3.1 Create and manage AD DS users and groups
  - `obj-1-3-2` / `o-1-3-2` 1.3.2 Manage users and groups in multi-domain or multi-forest environments
  - `obj-1-3-3` / `o-1-3-3` 1.3.3 Select and manage service accounts
- `sg-1-4` / `g-1-4` 1.4 Manage Windows Server by using domain-based Group Policies
  - `obj-1-4-1` / `o-1-4-1` 1.4.1 Implement Group Policy
  - `obj-1-4-2` / `o-1-4-2` 1.4.2 Implement Group Policy preferences
### Domain 2 — Manage Windows Server instances and workloads in a hybrid environment (10–15%) (`domain2` / `d2`)
- `sg-2-1` / `g-2-1` 2.1 Configure remote management for Windows Server instances in a hybrid environment
  - `obj-2-1-1` / `o-2-1-1` 2.1.1 Deploy and manage Windows Admin Center on-premises and in the Azure
portal
  - `obj-2-1-2` / `o-2-1-2` 2.1.2 Configure remote management by using PowerShell, including double-hop
and Just Enough Administration (JEA)
  - `obj-2-1-3` / `o-2-1-3` 2.1.3 Configure and manage remote Secure Shell (SSH)
  - `obj-2-1-4` / `o-2-1-4` 2.1.4 Configure and manage remote desktop access
- `sg-2-2` / `g-2-2` 2.2 Manage Windows Server instances and workloads by using Azure services in a hybrid environment
  - `obj-2-2-1` / `o-2-2-1` 2.2.1 Implement Azure Arc–enabled Windows Server instances
  - `obj-2-2-2` / `o-2-2-2` 2.2.2 Implement device configuration by using Azure Arc
  - `obj-2-2-3` / `o-2-2-3` 2.2.3 Deploy Azure services with virtual machine (VM) extensions on
non–Azure machines
  - `obj-2-2-4` / `o-2-2-4` 2.2.4 Manage updates by using Azure Update Manager
  - `obj-2-2-5` / `o-2-2-5` 2.2.5 Create and run Azure Automation runbooks
### Domain 3 — Manage VMs (10–15%) (`domain3` / `d3`)
- `sg-3-1` / `g-3-1` 3.1 Manage Hyper-V and guest VM
  - `obj-3-1-1` / `o-3-1-1` 3.1.1 Enable Enhanced Session Mode
  - `obj-3-1-2` / `o-3-1-2` 3.1.2 Manage VMs remotely by using PowerShell, PowerShell Direct, and SSH
Direct for Linux guests
  - `obj-3-1-3` / `o-3-1-3` 3.1.3 Enable nested virtualization
  - `obj-3-1-4` / `o-3-1-4` 3.1.4 Configure VM memory settings
  - `obj-3-1-5` / `o-3-1-5` 3.1.5 Configure integration services
  - `obj-3-1-6` / `o-3-1-6` 3.1.6 Configure device assignment
  - `obj-3-1-7` / `o-3-1-7` 3.1.7 Configure GPU partitioning
  - `obj-3-1-8` / `o-3-1-8` 3.1.8 Manage VM checkpoints
  - `obj-3-1-9` / `o-3-1-9` 3.1.9 Implement high availability for Hyper-V VMs
  - `obj-3-1-10` / `o-3-1-10` 3.1.10 Manage Hyper-V virtual hard disks
  - `obj-3-1-11` / `o-3-1-11` 3.1.11 Configure Hyper-V network adapter
  - `obj-3-1-12` / `o-3-1-12` 3.1.12 Configure network interface card (NIC) teaming on the Hyper-V host and
VM
  - `obj-3-1-13` / `o-3-1-13` 3.1.13 Configure Hyper-V Virtual Switch
  - `obj-3-1-14` / `o-3-1-14` 3.1.14 Configure Hyper-V Replica
- `sg-3-2` / `g-3-2` 3.2 Manage Windows Server VMs in Azure
  - `obj-3-2-1` / `o-3-2-1` 3.2.1 Manage storage for Windows Server VMs in Azure
  - `obj-3-2-2` / `o-3-2-2` 3.2.2 Manage capacity, including resizing and VM scale sets
  - `obj-3-2-3` / `o-3-2-3` 3.2.3 Manage availability sets and zones
  - `obj-3-2-4` / `o-3-2-4` 3.2.4 Manage just-in-time (JIT) VM access and Azure Bastion
  - `obj-3-2-5` / `o-3-2-5` 3.2.5 Manage Azure Virtual Machines network configuration
### Domain 4 — Implement and manage an on-premises and hybrid networking infrastructure (10–15%) (`domain4` / `d4`)
- `sg-4-1` / `g-4-1` 4.1 Implement on-premises and hybrid name resolution
  - `obj-4-1-1` / `o-4-1-1` 4.1.1 Integrate domain name system (DNS) with AD DS
  - `obj-4-1-2` / `o-4-1-2` 4.1.2 Create and manage DNS zones and records
  - `obj-4-1-3` / `o-4-1-3` 4.1.3 Configure DNS forwarding and conditional forwarding
  - `obj-4-1-4` / `o-4-1-4` 4.1.4 Configure DNS name resolution in a hybrid environment
  - `obj-4-1-5` / `o-4-1-5` 4.1.5 Implement DNS policies
  - `obj-4-1-6` / `o-4-1-6` 4.1.6 Implement DNS security extensions (DNSSEC)
- `sg-4-2` / `g-4-2` 4.2 Manage IP addressing in on-premises and hybrid scenarios
  - `obj-4-2-1` / `o-4-2-1` 4.2.1 Implement and configure the Dynamic Host Configuration Protocol (DHCP)
server role
  - `obj-4-2-2` / `o-4-2-2` 4.2.2 Troubleshoot IP addressing in hybrid environments
  - `obj-4-2-3` / `o-4-2-3` 4.2.3 Create and manage DHCP scopes
  - `obj-4-2-4` / `o-4-2-4` 4.2.4 Create IP reservations
  - `obj-4-2-5` / `o-4-2-5` 4.2.5 Implement high availability for DHCP
### Domain 5 — Manage storage and file services (15–20%) (`domain5` / `d5`)
- `sg-5-1` / `g-5-1` 5.1 Configure and manage Azure Files
  - `obj-5-1-1` / `o-5-1-1` 5.1.1 Create and manage Azure file shares
  - `obj-5-1-2` / `o-5-1-2` 5.1.2 Manage permissions for Azure file shares
  - `obj-5-1-3` / `o-5-1-3` 5.1.3 Configure and manage Azure File Sync
  - `obj-5-1-4` / `o-5-1-4` 5.1.4 Monitor Azure File Sync
  - `obj-5-1-5` / `o-5-1-5` 5.1.5 Migrate Distributed File System (DFS) to Azure File Sync
  - `obj-5-1-6` / `o-5-1-6` 5.1.6 Migrate from file shares to Azure Files
- `sg-5-2` / `g-5-2` 5.2 Configure and manage Windows Server file shares
  - `obj-5-2-1` / `o-5-2-1` 5.2.1 Configure access to Windows Server file shares
  - `obj-5-2-2` / `o-5-2-2` 5.2.2 Configure File Server Resource Manager (FSRM)
  - `obj-5-2-3` / `o-5-2-3` 5.2.3 Implement and configure DFS
  - `obj-5-2-4` / `o-5-2-4` 5.2.4 Configure Server Message Block (SMB) over QUIC
  - `obj-5-2-5` / `o-5-2-5` 5.2.5 Configure SMB settings and management
- `sg-5-3` / `g-5-3` 5.3 Configure Windows Server storage
  - `obj-5-3-1` / `o-5-3-1` 5.3.1 Configure disks and volumes
  - `obj-5-3-2` / `o-5-3-2` 5.3.2 Configure and manage Storage Spaces
  - `obj-5-3-3` / `o-5-3-3` 5.3.3 Implement and manage Storage Spaces Direct
  - `obj-5-3-4` / `o-5-3-4` 5.3.4 Configure and manage Storage Replica
  - `obj-5-3-5` / `o-5-3-5` 5.3.5 Configure Data Deduplication
  - `obj-5-3-6` / `o-5-3-6` 5.3.6 Configure SMB direct (SMB over Remote Direct Memory Access [RDMA])
  - `obj-5-3-7` / `o-5-3-7` 5.3.7 Configure Storage QoS
  - `obj-5-3-8` / `o-5-3-8` 5.3.8 Select and configure file systems, including NTFS and ReFS
  - `obj-5-3-9` / `o-5-3-9` 5.3.9 Configure and manage iSCSI
  - `obj-5-3-10` / `o-5-3-10` 5.3.10 Manage BitLocker Drive Encryption
  - `obj-5-3-11` / `o-5-3-11` 5.3.11 Manage and recover encrypted volumes
### Domain 6 — Secure Windows Server infrastructure (10–15%) (`domain6` / `d6`)
- `sg-6-1` / `g-6-1` 6.1 Secure Windows Server operating system
  - `obj-6-1-1` / `o-6-1-1` 6.1.1 Configure and manage exploit protection
  - `obj-6-1-2` / `o-6-1-2` 6.1.2 Configure and manage Application Control for Windows
  - `obj-6-1-3` / `o-6-1-3` 6.1.3 Configure and manage Credential Guard
  - `obj-6-1-4` / `o-6-1-4` 6.1.4 Configure Microsoft Defender SmartScreen
  - `obj-6-1-5` / `o-6-1-5` 6.1.5 Implement operating system security by using Group Policies
  - `obj-6-1-6` / `o-6-1-6` 6.1.6 Manage Windows Server security baseline by using OSConfig
  - `obj-6-1-7` / `o-6-1-7` 6.1.7 Implement Windows Local Administrator Password Solution
  - `obj-6-1-8` / `o-6-1-8` 6.1.8 Configure and manage Defender for Servers
  - `obj-6-1-9` / `o-6-1-9` 6.1.9 Manage Windows Firewall, including connection security rules
- `sg-6-2` / `g-6-2` 6.2 Secure AD DS
  - `obj-6-2-1` / `o-6-2-1` 6.2.1 Configure password policies
  - `obj-6-2-2` / `o-6-2-2` 6.2.2 Implement Microsoft Entra Password Protection for AD DS
  - `obj-6-2-3` / `o-6-2-3` 6.2.3 Manage protected users
  - `obj-6-2-4` / `o-6-2-4` 6.2.4 Harden domain controllers
  - `obj-6-2-5` / `o-6-2-5` 6.2.5 Restrict access to domain controllers
  - `obj-6-2-6` / `o-6-2-6` 6.2.6 Configure security options for user accounts
  - `obj-6-2-7` / `o-6-2-7` 6.2.7 Configure security options for built-in administrative groups
  - `obj-6-2-8` / `o-6-2-8` 6.2.8 Manage AD delegation
  - `obj-6-2-9` / `o-6-2-9` 6.2.9 Manage authentication protocols and methods for AD DS
### Domain 7 — Monitor and troubleshoot Windows Server environments (15–20%) (`domain7` / `d7`)
- `sg-7-1` / `g-7-1` 7.1 Monitor by using Windows Server tools and Azure services
  - `obj-7-1-1` / `o-7-1-1` 7.1.1 Monitor by using Performance Monitor
  - `obj-7-1-2` / `o-7-1-2` 7.1.2 Create and configure data collector sets
  - `obj-7-1-3` / `o-7-1-3` 7.1.3 Monitor servers and configure alerts by using Windows Admin Center
  - `obj-7-1-4` / `o-7-1-4` 7.1.4 Analyze by using the System Insights feature of Windows Server
  - `obj-7-1-5` / `o-7-1-5` 7.1.5 Manage event logs
  - `obj-7-1-6` / `o-7-1-6` 7.1.6 Configure data collection rules for Azure Monitor
  - `obj-7-1-7` / `o-7-1-7` 7.1.7 Create alerts
  - `obj-7-1-8` / `o-7-1-8` 7.1.8 Monitor Azure Virtual Machines performance by using VM Insights
- `sg-7-2` / `g-7-2` 7.2 Troubleshoot Windows Server issues
  - `obj-7-2-1` / `o-7-2-1` 7.2.1 Troubleshoot connectivity issues
  - `obj-7-2-2` / `o-7-2-2` 7.2.2 Troubleshoot name resolution
  - `obj-7-2-3` / `o-7-2-3` 7.2.3 Troubleshoot Windows Update
  - `obj-7-2-4` / `o-7-2-4` 7.2.4 Troubleshoot Time service
  - `obj-7-2-5` / `o-7-2-5` 7.2.5 Troubleshoot performance issues
  - `obj-7-2-6` / `o-7-2-6` 7.2.6 Troubleshoot VM and Azure Arc extension issues
  - `obj-7-2-7` / `o-7-2-7` 7.2.7 Troubleshoot disk encryption issues
  - `obj-7-2-8` / `o-7-2-8` 7.2.8 Troubleshoot storage issues
- `sg-7-3` / `g-7-3` 7.3 Troubleshoot Active Directory
  - `obj-7-3-1` / `o-7-3-1` 7.3.1 Restore objects from AD Recycle Bin
  - `obj-7-3-2` / `o-7-3-2` 7.3.2 Recover AD database by using Directory Services Restore Mode
  - `obj-7-3-3` / `o-7-3-3` 7.3.3 Recover SYSVOL
  - `obj-7-3-4` / `o-7-3-4` 7.3.4 Troubleshoot AD replication
  - `obj-7-3-5` / `o-7-3-5` 7.3.5 Troubleshoot on-premises AD
  - `obj-7-3-6` / `o-7-3-6` 7.3.6 Troubleshoot Kerberos and authentication issues
  - `obj-7-3-7` / `o-7-3-7` 7.3.7 Troubleshoot secure channel and computer account trust issues
