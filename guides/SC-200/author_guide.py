"""Rebuild SC-200 source fragments and the question bank from curated notes."""
from html import escape
from pathlib import Path
import json
from additional_notes_d1 import NOTES as DOMAIN1_NOTES
from additional_notes_d2 import NOTES as DOMAIN2_NOTES
from additional_notes_d3 import NOTES as DOMAIN3_NOTES
from weighted_questions import ITEMS as WEIGHTED_ITEMS, MULTI_ITEMS
from distractor_edits import OPTIONS as DISTRACTOR_EDITS

ROOT = Path(__file__).resolve().parent
BLUEPRINT = json.loads((ROOT / "content/blueprint.json").read_text(encoding="utf-8"))

# Each entry contains an original synthesis and two original assessment items.
NOTES = {
    "1.1.7": {
        "sources": ["https://learn.microsoft.com/defender-xdr/m365d-configure-auto-investigation-response"],
        "concept": "Automated investigation and response (AIR) investigates supported alerts and proposes or applies remediation. Device group automation settings influence whether device actions require approval.",
        "facts": [
            "Review the remediation level for each device group and the service, licensing, and permissions prerequisites.",
            "Action center is used to review and manage remediation actions, including actions pending approval.",
            "For email and email content, AIR remediation actions await approval, even though some Office 365 alerts can trigger an automated investigation."
        ],
        "tip": "Do not assume that a single automation setting governs all workloads or all response features.",
        "questions": [
            ("An automated investigation proposes an email remediation. Where should the team review its pending action?", "Action center", ["A syslog daemon", "The workbook gallery", "The DCR association list"], "Email and content remediation actions await approval in Action center."),
            ("An endpoint action is waiting for approval although the team expected automatic remediation. What should the administrator check?", "The device group's remediation level", ["The MITRE technique label alone", "The user's workbook theme", "The incident email recipient list"], "The device group's automation level influences whether device remediation needs approval.")
        ]
    },
    "1.1.8": {
        "sources": ["https://learn.microsoft.com/defender-xdr/configure-attack-disruption"],
        "concept": "Automatic attack disruption uses signals from deployed Defender products to contain supported high-impact attacks. Effective coverage depends on the necessary workloads, permissions, and configuration.",
        "facts": [
            "Review containment actions in the incident and Action center.",
            "Defender for Endpoint must be deployed to perform its supported device actions; Standard discovery is required for automatic Contain device.",
            "Device group settings affect automatic disruption; Microsoft documents that semi automation can permit disruption without manual approval."
        ],
        "tip": "Distinguish attack disruption from the approval behavior of AIR remediation; confirm prerequisites for the actual action.",
        "questions": [
            ("Automatic Contain device is required for supported attacks. Which discovery setting must be checked?", "Standard discovery in Defender for Endpoint", ["A workbook refresh interval", "A Purview retention label", "A search job schedule"], "Microsoft documents Standard discovery as a prerequisite for automatic Contain device."),
            ("An operator needs to review containment already applied by attack disruption. Where should they look?", "The incident and Action center", ["Only the Syslog table schema", "The exam registration page", "The workbook template catalog"], "Disruption containment actions can be reviewed and managed in incidents and Action center.")
        ]
    },
    "1.3.4": {
        "sources": ["https://learn.microsoft.com/azure/sentinel/cef-syslog-ama-overview"],
        "concept": "Syslog and CEF connectors use Azure Monitor Agent (AMA) and data collection rules (DCRs) to collect security messages. An agent can run on a Linux source or on a Linux forwarder receiving messages from appliances.",
        "facts": [
            "The forwarder's syslog daemon receives messages and passes them to AMA; the DCR selects facilities and severities.",
            "Plain Syslog lands in the Syslog table; CEF lands in CommonSecurityLog.",
            "Overlapping facility selections can duplicate CEF messages. Separate facilities or filter the Syslog stream with an ingestion-time transformation."
        ],
        "tip": "Verify source-to-forwarder delivery, agent health, DCR association, and resulting table independently.",
        "questions": [
            ("A firewall sends CEF to a Linux collector. Which table should an analyst query for those CEF records?", "CommonSecurityLog", ["Syslog", "DeviceProcessEvents", "EmailEvents"], "CEF via AMA writes CEF records to CommonSecurityLog; plain syslog uses Syslog."),
            ("A collector ingests the same CEF messages into both CommonSecurityLog and Syslog. What change addresses the duplication?", "Separate facilities or filter CEF from the Syslog stream", ["Disable all data collection rules", "Use a workbook instead of an agent", "Increase retention on the Syslog table"], "Avoid overlapping CEF and Syslog facility collection or filter CEF out of the Syslog stream.")
        ]
    },
    "1.4.3": {
        "sources": ["https://learn.microsoft.com/azure/sentinel/create-nrt-rules", "https://learn.microsoft.com/azure/sentinel/threat-detection"],
        "concept": "Sentinel analytics rules turn relevant data into alerts. Choose a rule type based on detection logic and response latency, and configure the entities and incident behavior analysts need.",
        "facts": [
            "Scheduled rules use a configurable frequency, lookback, and threshold; NRT has a fixed one-minute frequency.",
            "Near-real-time (NRT) query rules run once per minute with a one-minute lookback; scheduling is not configurable.",
            "NRT rules support multiple tables and watchlists, entity mapping, and automation, subject to their documented limitations.",
            "The Microsoft Threat Intelligence Analytics rule matches Microsoft indicators against supported logs; ML behavior analytics rules address specific anomalous login patterns and have limited customization.",
            "Microsoft recommends custom detections for new unified detections across Sentinel and Defender XDR; existing NRT rules remain a measured exam topic."
        ],
        "tip": "A rule returning data is not automatically a useful detection: validate its alert output, entity mappings, incident grouping, and response.",
        "questions": [
            ("An analyst wants to set an NRT rule to run every 15 minutes. What is the correct response?", "NRT runs once per minute; its schedule is not configurable", ["Change the NRT lookback to 15 minutes", "Set an alert threshold to 15 minutes", "The NRT schedule is inherited from the workbook"], "NRT has a fixed one-minute frequency and lookback; choose another appropriate rule type if that schedule is unsuitable."),
            ("An alert lacks the account entity needed for investigation. What configuration should the analyst review?", "Entity mapping in the analytics rule", ["The workbook color palette", "The workspace name", "The data lake retention period"], "Entity mapping connects query result fields to entities surfaced in alerts.")
        ]
    },
    "1.4.4": {
        "sources": ["https://learn.microsoft.com/azure/sentinel/mitre-coverage"],
        "concept": "The MITRE ATT&CK coverage matrix relates enabled detections to adversary tactics and techniques. It helps prioritize investigation of coverage gaps rather than proving that a control blocks every implementation of a technique.",
        "facts": [
            "The default view includes active scheduled and NRT detections.",
            "Simulated coverage represents available detections that are not currently configured; it is not the same as active coverage.",
            "A technique selected in the matrix exposes associated content, such as hunting queries and active detections."
        ],
        "tip": "A mapped detection is an indication of configured coverage, not a substitute for testing telemetry and detection efficacy.",
        "questions": [
            ("The matrix shows a technique only when simulated rules are displayed. What does this establish?", "A relevant detection is available but not currently configured", ["The technique is already blocked", "An incident has been confirmed", "All sources for the technique are healthy"], "Simulated rules describe potential rather than active coverage."),
            ("A team wants to find hunting queries mapped to a technique. Where can it start?", "Select the technique in the coverage matrix and follow its hunting-query link", ["Change data retention first", "Delete the corresponding analytics rule", "Disable incident correlation"], "The technique details link to related hunting content.")
        ]
    },
    "2.2.1": {
        "sources": ["https://learn.microsoft.com/defender-endpoint/investigate-machines"],
        "concept": "The device timeline orders observed events and associated alerts, helping an analyst reconstruct what happened on one endpoint and move from an event to related evidence.",
        "facts": [
            "Filter the timeline by event type and time to narrow a noisy investigation.",
            "Inspect event details and process relationships to understand how activity developed.",
            "The timeline is evidence observed by the service; missing events should not be treated as proof that an action did not occur."
        ],
        "tip": "Correlate the device timeline with the incident and other available identity or network evidence before concluding scope.",
        "questions": [
            ("An investigator needs the order of process and network events on one device. What view is the best starting point?", "The device timeline", ["The Sentinel pricing page", "A DCR deployment template", "The certification profile"], "The timeline presents device events and related alerts chronologically."),
            ("A timeline has thousands of unrelated events. What should the analyst do first to focus the investigation?", "Filter by relevant time and event type", ["Delete the device record", "Disable the sensor", "Assume every event is malicious"], "Time and event filters reduce noise without destroying the evidence.")
        ]
    },
    "2.2.2": {
        "sources": ["https://learn.microsoft.com/defender-endpoint/live-response", "https://learn.microsoft.com/defender-endpoint/investigate-machines", "https://learn.microsoft.com/defender-endpoint/respond-machine-alerts#collect-investigation-package-from-devices"],
        "concept": "Device response actions support collection and containment. Live response provides an interactive remote shell for authorized analysts; device actions and available commands depend on platform and permissions.",
        "facts": [
            "Enable live response and grant appropriate role permissions before initiating a session on a supported device.",
            "Use getfile to retrieve a file; scripts must be uploaded to the library before run can execute them.",
            "Collect investigation package is a device response action that gathers supporting device information for analysis.",
            "Ctrl+C cancels the command in the portal but does not guarantee that the operation stops on the device."
        ],
        "tip": "Choose a response action only after considering business impact and preserving evidence. Verify completion in the action or command log.",
        "questions": [
            ("A permitted analyst needs to retrieve a suspicious file during live response. Which command is intended for this?", "getfile", ["run", "library", "cd"], "getfile downloads a file from the investigated device."),
            ("An analyst cancels a remediation command in the portal with Ctrl+C. What should they assume?", "The operation might continue on the device", ["The device necessarily rolled back the operation", "The device is automatically isolated", "Every concurrent session has ended"], "Portal cancellation does not guarantee cancellation on the agent.")
        ]
    },
    "3.1.1": {
        "sources": ["https://learn.microsoft.com/defender-xdr/advanced-hunting-schema-tables"],
        "concept": "Advanced hunting organizes different telemetry and entity records into tables. Start with the event or entity you need, then use the built-in schema reference to verify fields and available action types.",
        "facts": [
            "DeviceProcessEvents contains process creation and related events; DeviceNetworkEvents contains network connection and related events.",
            "EmailEvents contains mail delivery and blocking events; AlertEvidence contains entities associated with alerts.",
            "Availability depends on the deployed services and collected telemetry."
        ],
        "tip": "Choose the table by the underlying event, not merely by the product named in a question.",
        "questions": [
            ("A hunter needs endpoint process-creation events. Which table is the best starting point?", "DeviceProcessEvents", ["EmailEvents", "DeviceNetworkEvents", "AlertInfo"], "DeviceProcessEvents is the schema table for process creation and related activity."),
            ("Where can an analyst check a table's columns and supported event action types?", "The advanced hunting schema reference", ["A device's isolation status", "The workbook theme", "The incident title"], "The built-in schema reference describes tables, columns, and action types.")
        ]
    },
    "3.1.2": {
        "sources": ["https://learn.microsoft.com/defender-xdr/advanced-hunting-best-practices#query-scenarios", "https://learn.microsoft.com/defender-xdr/advanced-hunting-schema-tables"],
        "concept": "KQL pipelines filter, transform, aggregate, and present security events. A query result is a hunting lead that needs contextual validation, not an automatic finding of malicious behavior.",
        "facts": [
            "Use where to filter early, including a bounded Timestamp range, and project to return needed columns.",
            "summarize aggregates rows; count() counts events in each group and dcount() estimates distinct values.",
            "join correlates records across tables using suitable keys; time-bound both sides to avoid excessive scans."
        ],
        "code": "DeviceNetworkEvents\n| where Timestamp > ago(1d)\n| summarize Connections = count() by DeviceName, RemoteIP\n| where Connections > 50\n| order by Connections desc",
        "tip": "A high connection count can be legitimate; assess expected service behavior and whether the chosen fields and time range fit the hypothesis.",
        "questions": [
            ("Which KQL operator groups events and computes counts per device?", "summarize", ["project", "where", "take"], "summarize groups rows and evaluates aggregations such as count()."),
            ("A hunter joins two high-volume event tables. Which change usually narrows the scan?", "Apply a relevant time filter to each input before the join", ["Remove all time filters", "Return every column from both tables", "Replace the join key with the incident title"], "Filtering each input before a join reduces the amount of data being correlated.")
        ]
    },
    "3.2.2": {
        "sources": ["https://learn.microsoft.com/azure/sentinel/datalake/kql-jobs-summary-rules-search-jobs"],
        "concept": "KQL jobs run asynchronous queries against the Sentinel data lake for historical investigations and other large-scale analysis. They can be run on demand or on a schedule.",
        "facts": [
            "KQL jobs require onboarding to the Sentinel data lake and can query across multiple tables, including joins and unions.",
            "The documented schedule choices include daily, weekly, and monthly, in addition to on-demand execution.",
            "A search job instead hydrates results from one table into an analytics-tier custom table; it is a distinct tool."
        ],
        "tip": "Choose based on source tier, query scope, timing, and output needs; check the current documented permissions and limits.",
        "questions": [
            ("An investigator needs a scheduled, asynchronous historical query joining multiple lake tables. What fits?", "A KQL job", ["A single-table search job", "A device timeline", "An incident email notification"], "KQL jobs support scheduled lake queries across multiple tables and joins."),
            ("What prerequisite applies to KQL jobs?", "Onboard to the Microsoft Sentinel data lake", ["Disable all analytics rules", "Install a syslog daemon on every analyst workstation", "Turn off Defender XDR"], "KQL jobs require a workspace onboarded to the Sentinel data lake.")
        ]
    },
    "3.2.3": {
        "sources": ["https://learn.microsoft.com/azure/sentinel/datalake/kql-jobs-summary-rules-search-jobs"],
        "concept": "Summary rules periodically aggregate high-volume telemetry into custom analytics-tier tables. Querying the summarized table can make recurring analysis more practical than repeatedly scanning all raw events.",
        "facts": [
            "Summary rules run in the background and store their output in custom analytics-tier tables.",
            "The documented scheduling range is 20 minutes to 24 hours; supported operators and joins depend on source tier.",
            "A summary does not preserve every raw event unless the aggregation is explicitly designed to do so."
        ],
        "tip": "Choose grouping keys and aggregation windows to preserve the detail needed for the planned investigation.",
        "questions": [
            ("A SOC needs recurring aggregates of high-volume firewall events in an analytics-tier custom table. What should it use?", "A summary rule", ["A device isolation action", "An email notification rule", "A one-time search job"], "Summary rules periodically aggregate data and write results to custom analytics-tier tables."),
            ("An analyst needs every original event after a rule grouped them into hourly counts. What is the key limitation?", "The aggregated output does not necessarily retain the original individual events", ["A count is always a raw event", "The summary must be an incident", "The query automatically restores deleted source data"], "Aggregation loses individual-event detail unless specifically retained; use the underlying source when that detail is needed.")
        ]
    }
}
NOTES.update(DOMAIN1_NOTES)
NOTES.update(DOMAIN2_NOTES)
NOTES.update(DOMAIN3_NOTES)
NOTES["1.4.1"]["code"] = 'DeviceNetworkEvents\n| where RemotePort == 3389\n| project Timestamp, DeviceId, ReportId, DeviceName, RemoteIP'
NOTES["1.4.3"]["code"] = 'SecurityEvent\n| where EventID == 4625\n| summarize Failures = count() by Computer, bin(TimeGenerated, 1h)\n| where Failures > 20'
NOTES["1.4.3"]["sources"].append("https://learn.microsoft.com/azure/sentinel/migration-splunk-detection-rules#map-and-compare-rule-samples")
NOTES["3.1.3"]["code"] = 'DeviceProcessEvents\n| where Timestamp > ago(1d)\n| summarize ProcessEvents = count() by DeviceName\n| order by ProcessEvents desc'
NOTES["3.2.1"]["code"] = 'SecurityEvent\n| where TimeGenerated > ago(1d)\n| summarize Events = count() by Computer\n| order by Events desc'
NOTES["3.2.2"]["code"] = 'SecurityEvent\n| where TimeGenerated > ago(7d)\n| summarize Events = count() by Computer'
NOTES["3.2.3"]["code"] = 'SecurityEvent\n| summarize Events = count() by Computer, bin(TimeGenerated, 1h)'
for key in ("3.2.1", "3.2.2", "3.2.3"):
    NOTES[key]["sources"].append("https://learn.microsoft.com/azure/sentinel/migration-splunk-detection-rules#map-and-compare-rule-samples")
NOTES["3.2.4"]["sources"].append("https://learn.microsoft.com/azure/sentinel/datalake/notebook-examples")
NOTES["3.2.4"]["code"] = 'from sentinel_lake.providers import MicrosoftSentinelProvider\nlake = MicrosoftSentinelProvider(spark)\nevents = lake.read_table("DeviceNetworkEvents", "YOUR_WORKSPACE")\nevents.select("DeviceName", "RemoteIP").show(20, truncate=False)'
NOTES["3.2.4"]["language"] = "python"
NOTES["3.2.4"]["facts"].append("In Visual Studio Code, use MCP: Add Server, choose HTTP, enter the current collection URL, choose a server ID and scope, and authenticate with an authorized account. In Agent chat, verify the collection under Configure Tools. This MCP connection is separate from the notebook data provider.")
NOTES["3.2.4"]["sources"].append("https://learn.microsoft.com/azure/sentinel/datalake/sentinel-mcp-overview")
NOTES["3.2.4"]["sources"].append("https://learn.microsoft.com/azure/sentinel/datalake/sentinel-mcp-use-tool-visual-studio-code")

GROUP_TIPS = {
    (1, 1): "Distinguish configuring a policy or rule from actually executing an authorized response.",
    (1, 2): "Check the relevant portal, workspace scope, and role before assuming a setting or permission applies.",
    (1, 3): "Verify the entire path from source generation through collection and routing to the expected table.",
    (1, 4): "Validate detection coverage against actual telemetry; a rule or technique mapping alone does not prove effective detection.",
    (2, 1): "Separate observed evidence from hypotheses, and document response actions for the next analyst.",
    (2, 2): "Device response actions have platform, access, and operational-impact considerations.",
    (2, 3): "Check search scope, permissions, data availability, and retention before interpreting missing results.",
    (3, 1): "A query match or graph path is a lead to investigate, not proof of malicious activity.",
    (3, 2): "Choose the hunting method based on data tier, permissions, scale, and whether results must recur.",
}


def write(path, text):
    (ROOT / path).write_text(text, encoding="utf-8")


def item(text):
    return f"<li>{escape(text)}</li>"


def main():
    packs = {1: [], 2: [], 3: []}
    banks = {1: [], 2: [], 3: []}
    for domain, spec in enumerate(BLUEPRINT["domains"], 1):
        body = [f'<section class="domain" id="domain{domain}" data-domain="{domain}">',
                f'<h1 id="d{domain}">Domain {domain} — {escape(spec["title"])} <span class="weight">{spec["weight"]}</span></h1>',
                '<p class="domain-intro">Review the objectives, practice questions, and linked Microsoft Learn references for this domain.</p>']
        for group, group_spec in enumerate(spec["groups"], 1):
            selected = [(k, NOTES[f"{domain}.{group}.{k}"]) for k in range(1, len(group_spec["objectives"]) + 1)
                        if f"{domain}.{group}.{k}" in NOTES]
            if not selected:
                continue
            body.extend([f'<section class="skillgroup" id="sg-{domain}-{group}">',
                         f'<h2 id="g-{domain}-{group}">{domain}.{group} {escape(group_spec["title"])}</h2>'])
            for number, note in selected:
                key = f"{domain}.{group}.{number}"
                title = group_spec["objectives"][number - 1]
                sample = "\n\nOriginal illustrative code:\n\n```" + note.get("language", "kusto") + "\n" + note["code"] + "\n```" if "code" in note else ""
                packs[domain].append(f"## {key} {title}\n\n{note['concept']}\n\n" +
                                     "\n".join(f"- {fact}" for fact in note["facts"]) + sample +
                                     "\n\nSources:\n" + "\n".join(f"- {url}" for url in note["sources"]) + "\n")
                body.extend([f'<section class="objective" id="obj-{domain}-{group}-{number}" data-skill="{key}">',
                             f'<h3 id="o-{domain}-{group}-{number}">{key} {escape(title)}</h3>',
                             f'<div class="concept"><p>{escape(note["concept"])}</p></div>',
                             '<div class="facts"><h4>Key facts</h4><ul>' + ''.join(map(item, note["facts"])) + '</ul></div>'])
                figures = {
                    "1.1.10": ("automation", "Incident automation invokes a workflow."),
                    "1.2.2": ("tiers", "Choose data tier according to analysis requirements."),
                    "1.3.4": ("syslog-pipeline", "Example collection path and destination tables."),
                    "2.1.9": ("incident-path", "Evidence can connect multiple stages of an incident."),
                    "3.1.5": ("hunting-graph", "A graph expresses possible relationships between entities.")
                }
                if key in figures:
                    diagram, caption = figures[key]
                    body.append(f'<figure class="diagram" data-svg="{diagram}"><figcaption>{escape(caption)}</figcaption></figure>')
                if "code" in note:
                    body.append('<div class="code"><pre><code class="lang-' + note.get("language", "kql") + '">' + escape(note["code"]) + '</code></pre></div>')
                body.append('<div class="tips"><h4>Exam tips &amp; gotchas</h4><ul>' +
                            item(note["tip"]) + item(GROUP_TIPS[(domain, group)]) + '</ul></div>')
                body.append('<div class="practice"><h4>Practice</h4>')
                for index, (stem, answer, wrong, why) in enumerate(note["questions"], 1):
                    body.append(f'<details class="q"><summary><b>Q{index}.</b> {escape(stem)}</summary><div class="answer"><b>Answer:</b> {escape(answer)}. <em>Why:</em> {escape(why)}</div></details>')
                    offset = len(banks[domain]) % 4
                    choices = wrong.copy()
                    choices.insert(offset, answer)
                    banks[domain].append({
                        "id": f"q{domain}-{len(banks[domain])+1:03d}", "objective": key,
                        "type": "single", "stem": stem,
                        "options": [{"id": letter, "text": text} for letter, text in zip("abcd", choices)],
                        "answer": "abcd"[offset], "explanation": why, "refs": note["sources"]
                    })
                body.append('</div>')
                body.append('<div class="learn-more"><b>Learn more</b><ul>' +
                            ''.join(f'<li><a href="{escape(url, quote=True)}">Microsoft Learn: objective reference {i}</a></li>'
                                    for i, url in enumerate(note["sources"], 1)) + '</ul></div></section>')
            body.append('</section>')
        body.append('</section>')
        write(f"content/domain{domain}.html", "\n".join(body) + "\n")
        write(f"content/learn_src_d{domain}.md", f"# Domain {domain} research\n\n"
              "The notes below are original summaries of the cited Microsoft Learn pages retrieved on 2026-12-10.\n\n" + "\n".join(packs[domain]))
        if domain == 1:
            for question in banks[domain]:
                if question["objective"] != "1.3.4":
                    continue
                question["scenario_id"] = "case-forwarder"
            banks[domain].append({
                "id": f"q1-{len(banks[domain])+1:03d}", "objective": "1.3.4", "type": "multi",
                "scenario_id": "case-forwarder",
                "stem": "Which two checks are relevant to preventing the duplicate collection? Select two.",
                "options": [
                    {"id": "a", "text": "Review overlapping Syslog and CEF facility selections"},
                    {"id": "b", "text": "Review a transformation that filters CEF from the Syslog stream"},
                    {"id": "c", "text": "Increase retention for CommonSecurityLog"},
                    {"id": "d", "text": "Disable incident correlation for the workspace"}
                ],
                "answer": ["a", "b"],
                "explanation": "Distinct facilities or a filter excluding CEF from the Syslog stream address duplicate ingestion. Workbook appearance and email retention do not.",
                "refs": NOTES["1.3.4"]["sources"]
            })
        if domain == 2:
            banks[domain].append({
                "id": f"q2-{len(banks[domain])+1:03d}", "objective": "2.2.2", "type": "tf",
                "stem": "Canceling a live response command in the portal guarantees that the command stops on the device.",
                "answer": "false",
                "explanation": "Canceling in the portal does not guarantee that the operation stops on the agent; verify the action.",
                "refs": NOTES["2.2.2"]["sources"]
            })
        if domain == 3:
            for objective in ("3.2.2", "3.2.3"):
                next(q for q in banks[domain] if q["objective"] == objective)["scenario_id"] = "case-history"
        for objective, stem, answer, wrong, why in WEIGHTED_ITEMS:
            if not objective.startswith(f"{domain}."):
                continue
            offset = len(banks[domain]) % 4
            choices = wrong.copy()
            choices.insert(offset, answer)
            banks[domain].append({
                "id": f"q{domain}-{len(banks[domain])+1:03d}", "objective": objective,
                "type": "single", "stem": stem,
                "options": [{"id": letter, "text": text} for letter, text in zip("abcd", choices)],
                "answer": "abcd"[offset], "explanation": why, "refs": NOTES[objective]["sources"]
            })
        for objective, stem, answers, wrong, why in MULTI_ITEMS:
            if not objective.startswith(f"{domain}."):
                continue
            choices = [answers[0], wrong[0], answers[1], wrong[1]]
            banks[domain].append({
                "id": f"q{domain}-{len(banks[domain])+1:03d}", "objective": objective,
                "type": "multi", "stem": stem,
                "options": [{"id": letter, "text": text} for letter, text in zip("abcd", choices)],
                "answer": ["a", "c"], "explanation": why, "refs": NOTES[objective]["sources"]
            })
        for question in banks[domain]:
            if question["id"] in DISTRACTOR_EDITS:
                wrong = iter(DISTRACTOR_EDITS[question["id"]])
                for option in question["options"]:
                    if option["id"] != question["answer"]:
                        option["text"] = next(wrong)
        write(f"questions/domain{domain}.json", json.dumps({
            "domain": domain, "domain_title": spec["title"], "questions": banks[domain]
        }, indent=2, ensure_ascii=False) + "\n")
    write("questions/scenarios.json", json.dumps({"scenarios": [
        {"id": "case-forwarder", "text": "A SOC forwards firewall CEF messages through a Linux collector to Sentinel. Analysts observe records in both the Syslog and CommonSecurityLog tables."},
        {"id": "case-history", "text": "A SOC is investigating historical firewall activity in a workspace onboarded to the Sentinel data lake. It also needs recurring, compact results for operational reporting."}
    ]}, indent=2) + "\n")


if __name__ == "__main__":
    main()
