# Domain 3 research

The notes below are original summaries of the cited Microsoft Learn pages retrieved on 2026-12-10.

## 3.1.1 Identify the appropriate table to use in a KQL query

Advanced hunting organizes different telemetry and entity records into tables. Start with the event or entity you need, then use the built-in schema reference to verify fields and available action types.

- DeviceProcessEvents contains process creation and related events; DeviceNetworkEvents contains network connection and related events.
- EmailEvents contains mail delivery and blocking events; AlertEvidence contains entities associated with alerts.
- Availability depends on the deployed services and collected telemetry.

Sources:
- https://learn.microsoft.com/defender-xdr/advanced-hunting-schema-tables

## 3.1.2 Identify threats by using Kusto Query Language (KQL)

KQL pipelines filter, transform, aggregate, and present security events. A query result is a hunting lead that needs contextual validation, not an automatic finding of malicious behavior.

- Use where to filter early, including a bounded Timestamp range, and project to return needed columns.
- summarize aggregates rows; count() counts events in each group and dcount() estimates distinct values.
- join correlates records across tables using suitable keys; time-bound both sides to avoid excessive scans.

Original illustrative code:

```kusto
DeviceNetworkEvents
| where Timestamp > ago(1d)
| summarize Connections = count() by DeviceName, RemoteIP
| where Connections > 50
| order by Connections desc
```

Sources:
- https://learn.microsoft.com/defender-xdr/advanced-hunting-best-practices#query-scenarios
- https://learn.microsoft.com/defender-xdr/advanced-hunting-schema-tables

## 3.1.3 Create Advanced Hunting queries

Advanced hunting queries use KQL against Defender telemetry to test a hypothesis. Select the correct table, filter a relevant time window, and inspect results before extending the query.

- The schema reference documents tables and columns available for a query.
- Filter early and return fields needed for analysis; use aggregation and joins deliberately.
- Save useful queries and review data availability, permissions, and result limits when troubleshooting.

Original illustrative code:

```kusto
DeviceProcessEvents
| where Timestamp > ago(1d)
| summarize ProcessEvents = count() by DeviceName
| order by ProcessEvents desc
```

Sources:
- https://learn.microsoft.com/defender-xdr/advanced-hunting-schema-tables
- https://learn.microsoft.com/defender-xdr/advanced-hunting-best-practices#query-scenarios

## 3.1.4 Interpret threat analytics in Microsoft Defender XDR

Threat analytics provides reports about tracked threats, relevant intelligence, and the organization's exposure and detection context.

- Review the analyst report and linked indicators to understand adversary behavior and potential impact.
- Use affected assets and mitigation information to prioritize investigation and defensive work.
- Report information is contextual intelligence; validate whether the described activity appears in the tenant.

Sources:
- https://learn.microsoft.com/defender-xdr/threat-analytics
- https://learn.microsoft.com/defender-xdr/threat-analytics-analyst-reports

## 3.1.5 Create hunting graphs, including blast radius

The hunting graph visualizes nodes and edges representing entities and their relationships. A predefined scenario and filters can surface paths to critical assets.

- Choose a predefined scenario, provide required source or target entities, set filters, and run it.
- Nodes represent entities; edges describe relationships such as permissions or connectivity.
- Blast radius in the incident graph shows possible paths from breached entities to target assets; available paths require validation.

Sources:
- https://learn.microsoft.com/defender-xdr/advanced-hunting-graph
- https://learn.microsoft.com/defender-xdr/investigate-incident-cases

## 3.1.6 Analyze relationships between entities by using Sentinel Graph

Sentinel graph models relationships among assets, identities, activities, and intelligence. Its graph-backed experiences help analysts follow connections that are difficult to see in isolated rows.

- Nodes represent entities and edges represent relationships; evaluate the meaning and direction of each relationship.
- Graph capabilities support both exposure analysis before a breach and incident investigation after one.
- Custom graphs are documented as preview and can be authored in a notebook and published with graph jobs.

Sources:
- https://learn.microsoft.com/azure/sentinel/datalake/sentinel-graph-overview

## 3.2.1 Create and monitor hunting queries

Sentinel hunting queries support proactive exploration of security data for a hypothesis, including queries supplied with solutions or written by analysts.

- Select or author a query, scope it to relevant data and time, and run it.
- Review results, bookmark noteworthy evidence, and connect findings to an investigation when warranted.
- Monitor query execution and data availability; an empty result may reflect the time window or missing sources.

Original illustrative code:

```kusto
SecurityEvent
| where TimeGenerated > ago(1d)
| summarize Events = count() by Computer
| order by Events desc
```

Sources:
- https://learn.microsoft.com/azure/sentinel/hunting
- https://learn.microsoft.com/azure/sentinel/migration-splunk-detection-rules#map-and-compare-rule-samples

## 3.2.2 Create and manage KQL jobs in Data lake

KQL jobs run asynchronous queries against the Sentinel data lake for historical investigations and other large-scale analysis. They can be run on demand or on a schedule.

- KQL jobs require onboarding to the Sentinel data lake and can query across multiple tables, including joins and unions.
- The documented schedule choices include daily, weekly, and monthly, in addition to on-demand execution.
- A search job instead hydrates results from one table into an analytics-tier custom table; it is a distinct tool.

Original illustrative code:

```kusto
SecurityEvent
| where TimeGenerated > ago(7d)
| summarize Events = count() by Computer
```

Sources:
- https://learn.microsoft.com/azure/sentinel/datalake/kql-jobs-summary-rules-search-jobs
- https://learn.microsoft.com/azure/sentinel/migration-splunk-detection-rules#map-and-compare-rule-samples

## 3.2.3 Create and manage Summary rule tables for querying

Summary rules periodically aggregate high-volume telemetry into custom analytics-tier tables. Querying the summarized table can make recurring analysis more practical than repeatedly scanning all raw events.

- Summary rules run in the background and store their output in custom analytics-tier tables.
- The documented scheduling range is 20 minutes to 24 hours; supported operators and joins depend on source tier.
- A summary does not preserve every raw event unless the aggregation is explicitly designed to do so.

Original illustrative code:

```kusto
SecurityEvent
| summarize Events = count() by Computer, bin(TimeGenerated, 1h)
```

Sources:
- https://learn.microsoft.com/azure/sentinel/datalake/kql-jobs-summary-rules-search-jobs
- https://learn.microsoft.com/azure/sentinel/migration-splunk-detection-rules#map-and-compare-rule-samples

## 3.2.4 Hunt for threats by using Notebooks, including connection to the Sentinel MCP Server

Jupyter notebooks combine queries, code, visualizations, and narrative to explore security data. Sentinel MCP exposes a collection of security tools to supported AI clients.

- Configure notebook compute, workspace access, and any required libraries; MSTICPy supports security investigation and enrichment.
- Most Sentinel MCP tools require Sentinel data lake onboarding; Security Reader is needed to list and invoke the collection, with tool-specific permissions also applying.
- Use a supported MCP client and authenticated identity to call permitted tools; validate results and protect credentials and sensitive outputs.
- In Visual Studio Code, use MCP: Add Server, choose HTTP, enter the current collection URL, choose a server ID and scope, and authenticate with an authorized account. In Agent chat, verify the collection under Configure Tools. This MCP connection is separate from the notebook data provider.

Original illustrative code:

```python
from sentinel_lake.providers import MicrosoftSentinelProvider
lake = MicrosoftSentinelProvider(spark)
events = lake.read_table("DeviceNetworkEvents", "YOUR_WORKSPACE")
events.select("DeviceName", "RemoteIP").show(20, truncate=False)
```

Sources:
- https://learn.microsoft.com/azure/sentinel/notebook-get-started
- https://learn.microsoft.com/azure/sentinel/datalake/notebooks-overview#lake-exploration-scenarios-for-notebooks
- https://learn.microsoft.com/azure/sentinel/datalake/sentinel-mcp-get-started
- https://learn.microsoft.com/azure/sentinel/datalake/notebook-examples
- https://learn.microsoft.com/azure/sentinel/datalake/sentinel-mcp-overview
- https://learn.microsoft.com/azure/sentinel/datalake/sentinel-mcp-use-tool-visual-studio-code
