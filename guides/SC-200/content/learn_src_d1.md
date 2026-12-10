# Domain 1 research

The notes below are original summaries of the cited Microsoft Learn pages retrieved on 2026-12-10.

## 1.1.1 Configure email notifications in Microsoft Defender XDR, including incidents, actions, and threat analytics

Defender XDR email notification rules let the SOC route incidents, response action updates, and threat analytics updates to appropriate recipients.

- Incident rules can filter by severity, detection source, and device group; recipients can be tested before saving.
- Response action notifications can filter manual or automated actions, action type, status, and device groups.
- Threat analytics notifications cover newly published or updated reports. Notification permissions and scope must be reviewed.

Sources:
- https://learn.microsoft.com/defender-xdr/m365d-notifications-incidents
- https://learn.microsoft.com/defender-xdr/m365d-response-actions-notifications
- https://learn.microsoft.com/defender-xdr/m365d-threat-analytics-notifications

## 1.1.2 Configure alert notifications in Microsoft Defender XDR, including tuning, suppression, and correlation

Alert tuning reduces repeated benign alerts while preserving useful signals; incident correlation groups related alerts into a broader investigation.

- Scope a tuning or suppression rule to a known benign pattern rather than silencing a broad detection without analysis.
- Alert email notification rules select severities, device scope, and recipients; send a test email and verify role and device-group scope.
- Review rule effects, investigation results, and recurrence as the environment changes.
- Restricting correlation to scoped device groups affects future correlations and can split what would otherwise be one cross-group incident.

Sources:
- https://learn.microsoft.com/defender-xdr/alert-tuning
- https://learn.microsoft.com/defender-endpoint/manage-suppression-rules
- https://learn.microsoft.com/defender-endpoint/advanced-features
- https://learn.microsoft.com/defender-xdr/configure-email-notifications

## 1.1.3 Configure Microsoft Defender for Endpoint advanced features

Endpoint advanced features control optional capabilities in the Defender portal. Enable only capabilities supported by the deployment and required for the operational workflow.

- Live response must be enabled before permitted analysts can initiate sessions.
- EDR in block mode can remediate malicious artifacts even when Microsoft Defender Antivirus is passive, subject to prerequisites.
- Device discovery can use onboarded devices to discover unmanaged devices on the network.

Sources:
- https://learn.microsoft.com/defender-endpoint/advanced-features

## 1.1.4 Configure rules settings in Microsoft Defender for Endpoint

Endpoint rules and settings include indicators and exclusions with different scopes and effects. Select the narrow mechanism that addresses the documented operational need.

- Indicators can specify response to supported files, certificates, IP addresses, or URLs and domains, subject to capability prerequisites.
- Antivirus exclusions and automation folder exclusions affect different protection or investigation behavior.
- Review scope, justification, and expiration where supported; broad exceptions can hide real threats.

Sources:
- https://learn.microsoft.com/defender-endpoint/indicator-manage
- https://learn.microsoft.com/defender-endpoint/defender-endpoint-exclusions-overview
- https://learn.microsoft.com/defender-endpoint/automation-folder-exclusions-configure

## 1.1.5 Configure custom data collection in Microsoft Defender for Endpoint

Custom data collection adds targeted endpoint telemetry for specialized investigations; it does not replace the default Defender for Endpoint collection.

- Create dynamic device tags in Asset Rule Management before configuring a rule; manual tags cannot target this feature.
- A connected Sentinel workspace is required, and filters can target event properties to limit noise.
- Custom tables include DeviceCustomProcessEvents, DeviceCustomFileEvents, and DeviceCustomNetworkEvents.

Sources:
- https://learn.microsoft.com/defender-endpoint/custom-data-collection

## 1.1.6 Configure security policies for Microsoft Defender for Endpoint, including attack surface reduction (ASR) rules

Attack surface reduction (ASR) rules limit behaviors frequently abused in attacks. Deploy a policy to appropriate devices and evaluate operational impact before broad enforcement.

- ASR rule configuration can use Intune endpoint security policies for supported devices.
- Audit mode helps measure activity that would be affected before moving a rule to block.
- Test exclusions narrowly and monitor events after deployment; an exclusion is a security trade-off.

Sources:
- https://learn.microsoft.com/defender-endpoint/attack-surface-reduction-rules-configure
- https://learn.microsoft.com/defender-endpoint/attack-surface-reduction-overview

## 1.1.7 Manage automated investigation and response capabilities in Microsoft Defender XDR

Automated investigation and response (AIR) investigates supported alerts and proposes or applies remediation. Device group automation settings influence whether device actions require approval.

- Review the remediation level for each device group and the service, licensing, and permissions prerequisites.
- Action center is used to review and manage remediation actions, including actions pending approval.
- For email and email content, AIR remediation actions await approval, even though some Office 365 alerts can trigger an automated investigation.

Sources:
- https://learn.microsoft.com/defender-xdr/m365d-configure-auto-investigation-response

## 1.1.8 Configure automatic attack disruption in Microsoft Defender XDR

Automatic attack disruption uses signals from deployed Defender products to contain supported high-impact attacks. Effective coverage depends on the necessary workloads, permissions, and configuration.

- Review containment actions in the incident and Action center.
- Defender for Endpoint must be deployed to perform its supported device actions; Standard discovery is required for automatic Contain device.
- Device group settings affect automatic disruption; Microsoft documents that semi automation can permit disruption without manual approval.

Sources:
- https://learn.microsoft.com/defender-xdr/configure-attack-disruption

## 1.1.9 Configure and manage device groups, permissions, and automation levels in Microsoft Defender for Endpoint

Device groups organize endpoint scope for operational access and remediation settings. A group can associate matching devices with an automation level and appropriate permissions.

- Review group membership and role scope together when troubleshooting missing devices or actions.
- Matching uses device attributes; when a device matches more than one group, it is assigned to the highest-ranked group.
- A group without an assigned Entra user group is accessible to users with portal access; explicitly review the resulting scope.
- The remediation level determines whether supported device actions proceed automatically or require approval.
- Use least privilege for analysts and verify that the intended devices match the group definition.

Sources:
- https://learn.microsoft.com/defender-xdr/m365d-configure-auto-investigation-response
- https://learn.microsoft.com/defender-endpoint/devices-overview
- https://learn.microsoft.com/defender-endpoint/machine-groups

## 1.1.10 Create and configure automation rules in Microsoft Sentinel

Sentinel automation rules apply conditions and ordered actions to supported incident or alert triggers, reducing repetitive triage work.

- Rules can update incident properties and invoke an appropriate playbook when trigger and conditions match.
- Execution order and expiration are operational settings; test conditions on representative incidents.
- Incident updates can trigger automation, so design conditions carefully to avoid unintended repeated actions.

Sources:
- https://learn.microsoft.com/azure/sentinel/automate-incident-handling-with-automation-rules
- https://learn.microsoft.com/azure/sentinel/create-manage-use-automation-rules

## 1.1.11 Create and configure Microsoft Sentinel playbooks

A Sentinel playbook is a workflow built on Azure Logic Apps that can automate enrichment, notification, or response to supported Sentinel events.

- Choose the trigger appropriate to the incident, alert, or entity workflow and connect the required services.
- Incident-triggered playbooks require appropriate permissions for the Sentinel service account in addition to the author's permissions.
- Playbooks can be run manually where supported or invoked through automation rules.

Sources:
- https://learn.microsoft.com/azure/sentinel/automation/automate-responses-with-playbooks
- https://learn.microsoft.com/azure/sentinel/automation/run-playbooks

## 1.2.1 Specify Microsoft Sentinel roles

Sentinel access combines workspace-scoped roles and, in the Defender portal, unified RBAC capabilities. Choose permissions for the action and the data scope.

- Reader permissions support viewing; responder permissions support investigation and incident response; contributor permissions support wider configuration.
- Data lake tasks and playbook execution can require additional permissions.
- Assign the least privilege needed at the appropriate scope and test access using the intended user.

Sources:
- https://learn.microsoft.com/azure/sentinel/roles

## 1.2.2 Manage data retention for XDR and Microsoft Sentinel tables, including Analytics, Data lake, and XDR tiers

Retention and tier choices trade real-time capability against long-term storage and cost. Review table-specific eligibility and the effect on dependent content before changing settings.

- Analytics supports interactive detection and hunting; Data Lake tier supports historical analysis such as KQL jobs but not the full set of real-time features.
- Analytics retention and total retention are separate settings for applicable tables.
- XDR default retention and ISOC-specific benefits differ; consult current table and billing guidance rather than applying one generic assumption.

Sources:
- https://learn.microsoft.com/azure/sentinel/manage-table-tiers-retention

## 1.2.3 Create and configure Microsoft Sentinel workbooks

Sentinel workbooks combine queries, parameters, and visualizations to monitor and communicate operational trends.

- Start with an appropriate template or create a workbook, then configure data sources, queries, and visualizations.
- Parameters such as time range and workspace help users reuse a view for different scopes.
- A workbook visualizes data; it is not itself an analytics detection rule.

Sources:
- https://learn.microsoft.com/azure/sentinel/monitor-your-data

## 1.2.4 Optimize the Microsoft Sentinel platform, including SOC optimization recommendations

SOC optimization surfaces recommendations about coverage gaps and data value so teams can prioritize platform improvements.

- Recommendations are tailored to environment data and coverage; review supporting details and dependencies.
- Reducing duplicate Defender data ingestion requires updating and validating dependent content before changing ingestion.
- Track recommendations through their lifecycle and measure the result rather than treating a recommendation as an automatic change.

Sources:
- https://learn.microsoft.com/azure/sentinel/soc-optimization/soc-optimization-access

## 1.3.1 Select data connectors based on data source requirements, including Windows logs and security events

A connector brings a supported source into Sentinel. Choose it by source, format, collection mechanism, destination, and prerequisites rather than by a familiar name alone.

- Windows event collection can use an agent-based connector and a data collection rule.
- Appliance logs may use Syslog or CEF through a Linux forwarder and Azure Monitor Agent.
- Check required permissions, deployment, ingestion latency, volume, and licensing before enabling a connector.

Sources:
- https://learn.microsoft.com/azure/sentinel/connect-data-sources
- https://learn.microsoft.com/azure/sentinel/connect-services-windows-based

## 1.3.2 Configure collection of Windows Security events by using Windows Security Events via AMA, including data collection rules

Windows Security Events via AMA uses agent and DCR configuration to select and route security events from the targeted Windows hosts.

- Choose the relevant Windows event channels and event sets or XPath filters in the collection rule.
- Associate the DCR with the intended agent-enabled machines; non-Azure systems can require Azure Arc.
- Validate recent events and tune collection to retain security value without unnecessary volume.

Sources:
- https://learn.microsoft.com/azure/azure-monitor/vm/data-collection-windows-events
- https://learn.microsoft.com/azure/sentinel/windows-security-event-id-reference

## 1.3.3 Plan and configure collection of Windows Security events by using Windows Event Forwarding (WEF)

Windows Event Forwarding (WEF) forwards selected events from Windows sources to a Windows Event Collector. The collector can then provide forwarded events to the monitoring pipeline.

- Subscriptions define which events are forwarded and which machines participate.
- Configure forwarding and collector access, then configure the supported agent and DCR on the collection path.
- Validate both source-to-collector forwarding and collector-to-workspace ingestion.

Sources:
- https://learn.microsoft.com/windows/security/operating-system-security/device-management/use-windows-event-forwarding-to-assist-in-intrusion-detection
- https://learn.microsoft.com/azure/sentinel/connect-services-windows-based

## 1.3.4 Plan and configure Syslog via AMA and Common Event Format (CEF) via AMA connectors

Syslog and CEF connectors use Azure Monitor Agent (AMA) and data collection rules (DCRs) to collect security messages. An agent can run on a Linux source or on a Linux forwarder receiving messages from appliances.

- The forwarder's syslog daemon receives messages and passes them to AMA; the DCR selects facilities and severities.
- Plain Syslog lands in the Syslog table; CEF lands in CommonSecurityLog.
- Overlapping facility selections can duplicate CEF messages. Separate facilities or filter the Syslog stream with an ingestion-time transformation.

Sources:
- https://learn.microsoft.com/azure/sentinel/cef-syslog-ama-overview

## 1.3.5 Configure collection of Azure activity logs by using Azure Policy and resource diagnostic settings

Azure activity logs record subscription-level control-plane activity. Diagnostic settings route the selected logs to a destination, and Azure Policy can deploy or audit the configuration across scope.

- The Azure Activity connector uses subscription diagnostic settings to send activity logs to the workspace.
- Policy-based deployment can help apply the setting consistently to subscriptions within the assigned scope.
- Resource diagnostic settings cover resource logs and differ from the subscription activity log.

Sources:
- https://learn.microsoft.com/azure/sentinel/connect-services-diagnostic-setting-based
- https://learn.microsoft.com/troubleshoot/azure/azure-monitor/activity-logs/config-export/push-subscription-activity-logs-to-sentinel

## 1.3.6 Ingest threat indicators into Microsoft Sentinel

Threat intelligence supplies indicators and context that can enrich investigations or be correlated with events.

- Sentinel supports importing or connecting intelligence from supported sources, including standards-based feeds.
- Review indicator validity, expiration, confidence, and source before using it as a detection signal.
- Ingested indicators are not proof that a matching event is malicious; investigate the surrounding behavior.

Sources:
- https://learn.microsoft.com/azure/sentinel/understand-threat-intelligence
- https://learn.microsoft.com/azure/sentinel/work-with-stix-objects-indicators

## 1.3.7 Create custom log tables in the workspace to store ingested data

Custom log tables store data not covered by a suitable built-in table. Define the schema and collection path so incoming records map to useful fields.

- Custom data can arrive through supported mechanisms such as the Logs Ingestion API or custom logs via AMA.
- A data collection rule maps or transforms incoming records into the destination schema.
- Test sample records and query the resulting table to verify timestamp, field names, and parsing.

Sources:
- https://learn.microsoft.com/azure/sentinel/data-transformation
- https://learn.microsoft.com/azure/sentinel/connect-custom-logs-ama

## 1.4.1 Create custom detection rules by using Advanced Hunting in Microsoft Defender XDR

Custom detections use advanced hunting queries to identify events or states and can generate alerts and supported response actions.

- Build and test a query against the appropriate schema before creating the detection.
- Microsoft recommends retaining event identifiers such as Timestamp, DeviceId, and ReportId for endpoint events; actions and asset mapping can require specific identifiers.
- Configure rule details, frequency, affected entities, and actions according to the supported data and scenario.

Original illustrative code:

```kusto
DeviceNetworkEvents
| where RemotePort == 3389
| project Timestamp, DeviceId, ReportId, DeviceName, RemoteIP
```

Sources:
- https://learn.microsoft.com/defender-xdr/custom-detection-rules

## 1.4.2 Manage custom detection rules in Microsoft Defender XDR

Managing custom detections includes reviewing rule status, query logic, alert behavior, response actions, and permissions throughout the rule lifecycle.

- Inspect rule results and alert quality after deployment; adjust query conditions when the environment changes.
- Review the scope and effect of automated response actions before enabling them.
- Disable, edit, or retire a rule through the supported management experience when it is no longer appropriate.

Sources:
- https://learn.microsoft.com/defender-xdr/custom-detection-rules

## 1.4.3 Configure and manage analytics rules in Microsoft Sentinel SIEM, including scheduled, near-real time (NRT), threat intelligence, and machine learning

Sentinel analytics rules turn relevant data into alerts. Choose a rule type based on detection logic and response latency, and configure the entities and incident behavior analysts need.

- Scheduled rules use a configurable frequency, lookback, and threshold; NRT has a fixed one-minute frequency.
- Near-real-time (NRT) query rules run once per minute with a one-minute lookback; scheduling is not configurable.
- NRT rules support multiple tables and watchlists, entity mapping, and automation, subject to their documented limitations.
- The Microsoft Threat Intelligence Analytics rule matches Microsoft indicators against supported logs; ML behavior analytics rules address specific anomalous login patterns and have limited customization.
- Microsoft recommends custom detections for new unified detections across Sentinel and Defender XDR; existing NRT rules remain a measured exam topic.

Original illustrative code:

```kusto
SecurityEvent
| where EventID == 4625
| summarize Failures = count() by Computer, bin(TimeGenerated, 1h)
| where Failures > 20
```

Sources:
- https://learn.microsoft.com/azure/sentinel/create-nrt-rules
- https://learn.microsoft.com/azure/sentinel/threat-detection
- https://learn.microsoft.com/azure/sentinel/migration-splunk-detection-rules#map-and-compare-rule-samples

## 1.4.4 Analyze attack vector coverage by using the MITRE ATT&CK matrix

The MITRE ATT&CK coverage matrix relates enabled detections to adversary tactics and techniques. It helps prioritize investigation of coverage gaps rather than proving that a control blocks every implementation of a technique.

- The default view includes active scheduled and NRT detections.
- Simulated coverage represents available detections that are not currently configured; it is not the same as active coverage.
- A technique selected in the matrix exposes associated content, such as hunting queries and active detections.

Sources:
- https://learn.microsoft.com/azure/sentinel/mitre-coverage

## 1.4.5 Configure anomalies in Microsoft Sentinel

Sentinel customizable anomaly templates detect unusual behavior using machine learning. An anomaly is context for investigation, not conclusive evidence of an attack.

- Adjust supported thresholds and parameters through the analytics rule interface.
- Compare tuned behavior with the original during a testing or flighting phase before promoting changes to production.
- UEBA anomalies compare activity with historical behavior of the entity, peers, and organization.

Sources:
- https://learn.microsoft.com/azure/sentinel/soc-ml-anomalies
