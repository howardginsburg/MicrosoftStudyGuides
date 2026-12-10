# Domain 2 research

The notes below are original summaries of the cited Microsoft Learn pages retrieved on 2026-12-10.

## 2.1.1 Investigate and remediate threats by using Microsoft Defender for Office 365, including automatic attack disruption

Defender for Office 365 helps investigators trace suspicious messages, recipients, URLs, and attachments and take supported remediation actions.

- Use message and delivery details to identify affected recipients and post-delivery events.
- Supported remediation can move messages to junk or deleted items, or perform soft or hard deletion; review permissions and action status.
- Remediation of delivered mail requires appropriate permissions and an action appropriate to the investigation.
- A high-confidence cross-workload incident can trigger attack disruption actions such as disabling a compromised user or revoking a session; verify the action and its impact.
- Automatic attack disruption is a separate capability with workload-specific prerequisites; review its actions in the incident and Action center.

Sources:
- https://learn.microsoft.com/defender-office-365/threat-explorer-investigate-delivered-malicious-email
- https://learn.microsoft.com/defender-office-365/remediate-malicious-email-delivered-office-365
- https://learn.microsoft.com/defender-xdr/configure-attack-disruption
- https://learn.microsoft.com/defender-xdr/automatic-attack-disruption

## 2.1.2 Investigate and remediate threats or compromised entities identified by Microsoft Purview

Purview signals can expose suspicious handling of sensitive data. Investigate the user, data, activity, and policy context before taking an authorized response.

- DLP alerts provide a starting point for examining potentially policy-violating activity.
- Data Security Investigations connects evidence and context about data access and movement.
- Restrict access to sensitive investigation evidence and coordinate remediation with the data owner.

Sources:
- https://learn.microsoft.com/purview/data-security-investigations
- https://learn.microsoft.com/purview/dlp-alert-investigation-learn

## 2.1.3 Investigate and remediate alerts and incidents identified by Microsoft Defender for Cloud workload protections

Defender for Cloud workload protections identify threats involving protected cloud resources. Examine the affected resource, alert evidence, and recommended response in the broader incident context.

- Alerts identify suspicious activity and include context about affected resources and severity.
- Cloud alerts can contribute to incidents in Defender XDR when the integration applies.
- Contain and remediate using actions appropriate to the workload after assessing operational impact.

Sources:
- https://learn.microsoft.com/azure/defender-for-cloud/alerts-overview
- https://learn.microsoft.com/azure/defender-for-cloud/concept-integration-365

## 2.1.4 Investigate and remediate security risks identified by Microsoft Defender for Cloud Apps

Defender for Cloud Apps provides visibility into cloud app activity and risk. Investigate suspicious sessions, users, apps, and files, then use supported governance actions.

- Connected app data and policies provide context for suspicious cloud activities.
- Review the affected account, application, action, and timing before choosing a response.
- Governance actions depend on the app connector, permissions, and available integration.

Sources:
- https://learn.microsoft.com/defender-cloud-apps/protect-office-365
- https://learn.microsoft.com/defender-cloud-apps/microsoft-365-security-center-defender-cloud-apps

## 2.1.5 Investigate and remediate compromised identities that are identified by Microsoft Entra ID

Identity investigation uses Entra risk detections and sign-in context to assess whether an account is compromised and to choose appropriate containment and recovery.

- Compare sign-in time, location, client, risk, and other evidence with normal behavior.
- Use supported identity remediation such as securing credentials or blocking access according to organizational process.
- Verify that remediation succeeded and investigate linked devices or sessions.

Sources:
- https://learn.microsoft.com/entra/architecture/id-protection-guide-investigate

## 2.1.6 Investigate and remediate security alerts from Microsoft Defender for Identity

Defender for Identity detects suspicious identity-related activity using signals from the on-premises identity environment and presents alerts for investigation.

- Inspect the alert's involved accounts, devices, evidence, and sequence of events.
- Correlate identity alerts with endpoint and cloud evidence when lateral movement is suspected.
- Use authorized account and device response actions appropriate to the finding.

Sources:
- https://learn.microsoft.com/defender-for-identity/what-is
- https://learn.microsoft.com/defender-for-identity/alerts-xdr

## 2.1.7 Investigate and remediate alerts and incidents identified by Microsoft Sentinel

Sentinel alerts and incidents can be investigated in the Defender portal in an integrated deployment. Review related alerts, entities, evidence, and action history in the case.

- Check source, severity, timestamps, entity mappings, and related activities.
- Use incident context to decide whether to contain, remediate, or escalate.
- Document ownership, classification, and outcome so other analysts can continue the investigation.

Sources:
- https://learn.microsoft.com/defender-xdr/investigate-incident-cases
- https://learn.microsoft.com/azure/sentinel/microsoft-365-defender-sentinel-integration

## 2.1.8 Investigate incidents by using agentic AI, including embedded Microsoft Security Copilot

Embedded Security Copilot can summarize incident and entity context to help analysts orient themselves and investigate faster.

- Use available summaries to identify key alerts, affected entities, and potential next steps.
- The Dynamic Threat Detection Agent correlates signals to uncover potential detection gaps and can produce dynamic alerts with explanations and remediation context.
- Verify AI-generated statements against the actual evidence, timestamps, and source alerts.
- Availability, data access, and actions depend on product setup, permissions, and service configuration.

Sources:
- https://learn.microsoft.com/defender-xdr/security-copilot-m365d-incident-summary
- https://learn.microsoft.com/defender-xdr/security-copilot-in-microsoft-365-defender
- https://learn.microsoft.com/defender-xdr/investigate-alerts#use-dynamic-threat-detection-agent-to-triage-alerts

## 2.1.9 Investigate complex attacks, such as multi-stage, multi-domain, and lateral movement

Complex attacks can cross email, identities, endpoints, and cloud resources. Reconstruct the sequence and relationships among alerts to identify the likely entry point and lateral movement.

- Use the attack graph, alert timestamps, and impacted entities to build a timeline.
- Separate observed evidence from hypothesized paths and investigate missing links.
- Contain confirmed compromised entities in a coordinated order that considers business impact.

Sources:
- https://learn.microsoft.com/defender-xdr/investigate-incident-cases
- https://learn.microsoft.com/copilot/security/use-case-incident-response-remediation

## 2.1.10 Manage security incidents by using case management

Incident cases keep investigation artifacts and workflow together, helping teams assign work and preserve the rationale behind actions.

- Review case summary, alerts, assets, evidence, activity, comments, and attachments.
- Use appropriate permissions to assign ownership, update status, and manage the case.
- Document classification, determination, and the response outcome before closure.

Sources:
- https://learn.microsoft.com/defender-xdr/investigate-incident-cases

## 2.2.1 Investigate device timelines

The device timeline orders observed events and associated alerts, helping an analyst reconstruct what happened on one endpoint and move from an event to related evidence.

- Filter the timeline by event type and time to narrow a noisy investigation.
- Inspect event details and process relationships to understand how activity developed.
- The timeline is evidence observed by the service; missing events should not be treated as proof that an action did not occur.

Sources:
- https://learn.microsoft.com/defender-endpoint/investigate-machines

## 2.2.2 Perform actions on the device, including live response and collecting investigation packages

Device response actions support collection and containment. Live response provides an interactive remote shell for authorized analysts; device actions and available commands depend on platform and permissions.

- Enable live response and grant appropriate role permissions before initiating a session on a supported device.
- Use getfile to retrieve a file; scripts must be uploaded to the library before run can execute them.
- Collect investigation package is a device response action that gathers supporting device information for analysis.
- Ctrl+C cancels the command in the portal but does not guarantee that the operation stops on the device.

Sources:
- https://learn.microsoft.com/defender-endpoint/live-response
- https://learn.microsoft.com/defender-endpoint/investigate-machines
- https://learn.microsoft.com/defender-endpoint/respond-machine-alerts#collect-investigation-package-from-devices

## 2.2.3 Perform evidence and entity investigation

Investigate the evidence and entities linked to an endpoint incident to understand what happened and which other assets may be affected.

- Evidence can include files, processes, users, devices, IP addresses, and related activity.
- Review each item's verdict, remediation state, and relationships instead of relying on its name alone.
- Use timelines and related events to validate the sequence and scope.

Sources:
- https://learn.microsoft.com/defender-endpoint/investigate-incidents
- https://learn.microsoft.com/defender-xdr/investigate-incident-cases

## 2.2.4 Investigate and remediate incidents identified by automatic attack disruption

When attack disruption applies an endpoint containment action, review the incident and action status, assess impact, and continue investigation and recovery.

- Disruption can use supported endpoint actions to contain an attack, subject to prerequisites.
- Automatic device isolation is documented as preview and applies to supported onboarded workstations.
- Authorized operators can review the action and release an isolated device when appropriate.

Sources:
- https://learn.microsoft.com/defender-xdr/configure-attack-disruption
- https://learn.microsoft.com/defender-endpoint/respond-machine-alerts#isolate-device---automatic-attack-disruption-preview

## 2.3.1 Investigate threats by using Microsoft Purview Audit

Microsoft Purview Audit records supported user and administrator activities for investigation and compliance. Search the audit log using an appropriate time window and filters.

- Audit record availability depends on the service, activity, licensing, and retention.
- Filter by relevant users, activities, and time range, then examine record details.
- Export and preserve results according to the organization's investigation process.

Sources:
- https://learn.microsoft.com/purview/audit-solutions-overview

## 2.3.2 Investigate threats by using Content search in Microsoft Purview eDiscovery

Purview eDiscovery searches content in supported locations using keywords and conditions. Use a case and appropriately scoped search for investigative or legal needs.

- Select relevant locations and construct a query with suitable keywords and conditions.
- Review and refine results, preserving permissions and handling requirements for sensitive content.
- Content search finds matching items; Audit instead focuses on records of activities.

Sources:
- https://learn.microsoft.com/purview/edisc-search-query
- https://learn.microsoft.com/purview/edisc

## 2.3.3 Investigate threats by using Microsoft Graph activity logs

Microsoft Graph activity logs help investigators examine Graph API requests made against tenant resources.

- Configure a supported diagnostic destination before analyzing the logs.
- Investigate request time, application or identity, requested resource, and response context.
- Correlate with sign-in and other identity telemetry; not every API request implies malicious use.

Sources:
- https://learn.microsoft.com/graph/microsoft-graph-activity-logs-overview
