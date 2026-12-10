# SC-500 research — Domain 4: Manage and monitor security posture (20–25%)

Research gathered from public Microsoft Learn using `microsoft_docs_search` followed by `microsoft_docs_fetch`. Each objective lists a search result and evidence from its fetched page. Page excerpts are research notes, not guide prose; published explanations are independently paraphrased.

### 4.1 Identify security risks by using Defender CSPM

**Skill group:** Manage security posture by using Defender for Cloud

**Microsoft Docs Search query:** Microsoft Learn Identify security risks by using Defender CSPM Manage security posture by using Defender for Cloud

**Verified source:** Identify Security Risks by Using Cloud Security Posture Management - Training — https://learn.microsoft.com/en-us/training/modules/identify-security-risks-posture-management/

**Search evidence:**

![](https://learn.microsoft.com/en-us/training/achievements/generic-badge.svg)

# Identify security risks by using Cloud Security Posture Management

- Module
- 7 Units

 Intermediate 

 Security Engineer 

 Microsoft Defender for Cloud 

 Azure 

In this module, you use Cloud Security Posture Management (CSPM) in Microsoft Defender for Cloud to identify, prioritize, and trace security risks across Azure environments — including generative AI workloads. You compare Foundational and Defender CSPM plan capabilities, interpret the risk-based Cloud Secure Score, investigate attack paths targeting cloud and AI resources, and run graph-based queries in Cloud Security Explorer to proactively discover hidden risks.

## Learning objectives

After completing this module, you will be able to:

- Differentiate Foundational CSPM and Defender CSPM plan capabilities, including AI security posture management features
- Interpret the Cloud Secure Score and security recommendations using the risk-based prioritization model in the Microsoft Defender portal
- Identify externally e
[… page excerpt shortened …]

**Fetched page evidence:**

![](/en-us/training/achievements/generic-badge.svg)

# Identify security risks by using Cloud Security Posture Management

- Module
- 7 Units

 Intermediate 

 Security Engineer 

 Microsoft Defender for Cloud 

 Azure 

In this module, you use Cloud Security Posture Management (CSPM) in Microsoft Defender for Cloud to identify, prioritize, and trace security risks across Azure environments — including generative AI workloads. You compare Foundational and Defender CSPM plan capabilities, interpret the risk-based Cloud Secure Score, investigate attack paths targeting cloud and AI resources, and run graph-based queries in Cloud Security Explorer to proactively discover hidden risks.

## Learning objectives

After completing this module, you will be able to:

- Differentiate Foundational CSPM and Defender CSPM plan capabilities, including AI security posture management features
- Interpret the Cloud Secure Score and security recommendations using the risk-based prioritization model in the Microsoft Defender portal
- Identify externally exploitable attack paths — including those targeting AI workloads — using attack path analysis
- Run graph-based queries in Cloud Security Explorer to proactively discover security risks across Azure environments

## Prerequisites

- Familiarity with Microsoft Defender for Cloud at a basic level
- Understanding of Azure resource types and Azure role-based access control (RBAC)
- Knowledge of cloud security concepts including misconfigurations, vulnerabilities, and exposure

## Get started with Azure

Choose the Azure account that's right for you. Pay as you go or try Azure free for up to 30 days. [Sign up.](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)

- [Introduction](1-introduction)
- [Explore CSPM plans and posture visibility](2-explore-plans-posture-visibility)
- [Analyze security recommendations with risk prioritization](3-analyze-security-recommendations-risk-prioritization)
- [Identify attack paths and choke points](4-identify-attack-paths-choke-points)
- [Hunt for risks with cloud security explorer](5-hunt-risks-cloud-security-explorer)
- [Knowledge check](6-knowledge-check)
- [Summary](7-summary)

Take the module assessment

 Module Assessment Results

Assess your understanding of this module. Sign in and answer all questions correctly
[… page excerpt shortened …]


### 4.2 Evaluate compliance against security frameworks by using Defender for Cloud

**Skill group:** Manage security posture by using Defender for Cloud

**Microsoft Docs Search query:** Microsoft Learn Evaluate compliance against security frameworks by using Defender for Cloud Manage security posture by using Defender for Cloud

**Verified source:** Security policies in Defender for Cloud (azure-portal) — https://learn.microsoft.com/en-us/azure/defender-for-cloud/security-policy-concept

**Search evidence:**

# Security policies in Defender for Cloud (azure-portal)
Security policies in Microsoft Defender for Cloud define how your cloud resources are evaluated for security across Azure, Amazon Web Services (AWS), and Google Cloud Platform (GCP). A policy specifies the standards, controls, and conditions Defender for Cloud uses to assess resource configurations and identify potential security risks.
Each policy includes [security standards](https://learn.microsoft.com/azure/defender-for-cloud/concept-regulatory-compliance-standards), which define the controls and assessment logic applied to your environment. Defender for Cloud continuously evaluates your resources against these standards. When a resource doesn’t meet a defined control, Defender for Cloud generates a security recommendation that describes the issue and the actions required to remediate it.
This enables Defender for Cloud to continuously assess resources and improve your organization’s security posture.
## Security standards
Security policies in Defender for Cloud can include several types of standards:
1. **Security benchmar
[… page excerpt shortened …]

**Fetched page evidence:**

# Security policies in Defender for Cloud

::: zone pivot="azure-portal"

Security policies in Microsoft Defender for Cloud define how your cloud resources are evaluated for security across Azure, Amazon Web Services (AWS), and Google Cloud Platform (GCP). A policy specifies the standards, controls, and conditions Defender for Cloud uses to assess resource configurations and identify potential security risks.

Each policy includes [security standards](concept-regulatory-compliance-standards), which define the controls and assessment logic applied to your environment. Defender for Cloud continuously evaluates your resources against these standards. When a resource doesn’t meet a defined control, Defender for Cloud generates a security recommendation that describes the issue and the actions required to remediate it.

This enables Defender for Cloud to continuously assess resources and improve your organization’s security posture.

## Security standards

Security policies in Defender for Cloud can include several types of standards:

- **Security benchmarks** – Built-in baselines such as the [Microsoft Cloud Security Benchmark (MCSB)](concept-regulatory-compliance) and cloud-provider benchmarks that define foundational best practices.
- **Regulatory compliance standards** – Frameworks from industry and compliance programs available when you enable a [Defender for Cloud plan](defender-for-cloud-introduction).
- **Custom standards** – Organization-defined standards that include built-in or custom recommendations to align Defender for Cloud assessments with internal security policies.

Learn more about [security standards in Defender for Cloud](concept-regulatory-compliance-standards).

## Security recommendations

Security recommendations are actionable insights generated from assessments against security standards. Each recommendation includes:

- A short description of the issue
- Steps for remediation
- Affected resources
- Severity and risk factors
- Attack path context (when available)

The Defender for Cloud risk model prioritizes recommendations based on exposure, data sensitivity, lateral movement potential, and exploitability.

Important

[Risk prioritization](risk-prioritization) doesn't affect the secure score.

### Custom recommendations

You can create custom recommendations to define your own assessment logic by
[… page excerpt shortened …]


### 4.3 Enable and configure Defender for Cloud workload protection plans

**Skill group:** Manage security posture by using Defender for Cloud

**Microsoft Docs Search query:** Microsoft Learn Enable and configure Defender for Cloud workload protection plans Manage security posture by using Defender for Cloud

**Verified source:** Manage Security Posture by Using Microsoft Defender for Cloud - Training — https://learn.microsoft.com/en-us/training/paths/manage-security-posture-defender-cloud/

**Search evidence:**

![](https://learn.microsoft.com/en-us/training/achievements/generic-trophy.svg)

# Manage security posture by using Microsoft Defender for Cloud

- Learning Path
- 6 Modules

## At a glance

- Level 

[Intermediate](https://learn.microsoft.com/en-us/training/browse/?levels=intermediate&amp;resource_type=learning%20path)
- Skill 

&nbsp;
- Product 

[Azure](https://learn.microsoft.com/en-us/training/browse/?products=azure&amp;resource_type=learning%20path)[Microsoft Defender for Cloud](https://learn.microsoft.com/en-us/training/browse/?products=defender-for-cloud&amp;resource_type=learning%20path)
- Role 

[Administrator](https://learn.microsoft.com/en-us/training/browse/?roles=administrator&amp;resource_type=learning%20path)[Security Engineer](https://learn.microsoft.com/en-us/training/browse/?roles=security-engineer&amp;resource_type=learning%20path)
- Subject 

[Security](https://learn.microsoft.com/en-us/training/browse/?subjects=security&amp;resource_type=learning%20path)[Cloud security](https://learn.microsoft.com/en-us/training/browse/?subjects=cloud-secu
[… page excerpt shortened …]

**Fetched page evidence:**

![](/en-us/training/achievements/generic-trophy.svg)

# Manage security posture by using Microsoft Defender for Cloud

- Learning Path
- 6 Modules

## At a glance

- Level 

[Intermediate](/en-us/training/browse/?levels=intermediate&amp;resource_type=learning%20path)
- Skill 

&nbsp;
- Product 

[Azure](/en-us/training/browse/?products=azure&amp;resource_type=learning%20path)[Microsoft Defender for Cloud](/en-us/training/browse/?products=defender-for-cloud&amp;resource_type=learning%20path)
- Role 

[Administrator](/en-us/training/browse/?roles=administrator&amp;resource_type=learning%20path)[Security Engineer](/en-us/training/browse/?roles=security-engineer&amp;resource_type=learning%20path)
- Subject 

[Security](/en-us/training/browse/?subjects=security&amp;resource_type=learning%20path)[Cloud security](/en-us/training/browse/?subjects=cloud-security&amp;resource_type=learning%20path)[Compliance](/en-us/training/browse/?subjects=compliance&amp;resource_type=learning%20path)

Learn to build and maintain a strong security posture across your hybrid and multicloud estate using Microsoft Defender for Cloud. You start by connecting on-premises, AWS, and GCP environments to establish unified visibility. You then identify and prioritize security risks using Cloud Security Posture Management (CSPM)—including Secure Score, attack path analysis, and Cloud Security Explorer. You extend that posture view outside-in with Microsoft Defender External Attack Surface Management (EASM) to discover unknown internet-facing assets and surface exploitable exposure. You assess your organization's compliance posture against regulatory frameworks and generate audit-ready reports. Finally, you enable Cloud Workload Protection Platform (CWPP) plans to defend servers, storage, databases, and AI workloads against active threats. Then configure Microsoft Defender Vulnerability Management to scan and remediate vulnerabilities on Azure VMs.

## Prerequisites

- Familiarity with Microsoft Defender for Cloud and the Microsoft Defender portal
- Understanding of Azure resource types and Azure role-based access control (RBAC)
- Knowledge of cloud security concepts including misconfigurations, vulnerabilities, and exposure
- Familiarity with cloud identity and access management concepts across Azure, AWS, and GCP

## Get started with Azure

Choose the Azure
[… page excerpt shortened …]



**Additional MCP search:** Defender for Cloud enable workload protection plans

**Additional fetched source:** Enable and Configure Workload Protection Plans in Microsoft Defender for Cloud - Training — https://learn.microsoft.com/en-us/training/modules/enable-configure-workload-protection-plans/

**Search evidence:**

![](https://learn.microsoft.com/en-us/training/achievements/generic-badge.svg)

# Enable and configure workload protection plans in Microsoft Defender for Cloud

- Module
- 7 Units

 Intermediate 

 Security Engineer 

 Microsoft Defender for Cloud 

 Azure 

Enable Cloud Workload Protection Platform (CWPP) plans in Microsoft Defender for Cloud to defend servers, storage, databases, and AI workloads against active threats. You identify the right plan for each workload type — including Defender for AI Services and Defender for APIs — configure plan-specific settings such as the Defender for Servers P1/P2 tier distinction and Defender for Storage malware scanning, and deploy protection at subscription or management group scope. The module concludes by verifying coverage using the Coverage workbook.

## Learning objectives

After completing this module, you will be able to:

- Identify the CWPP plans available in Defender for Cloud and explain what workloads each plan protects — including Defender for AI Services and Defender for APIs
- Enable workload protection plans at the subscription level using Environment Settings in the Azure portal
- Configure Defender for Servers (Plan 1 vs. Plan 2) and Defender for Storage sub-settings for your protection requirements
- Deploy protection plans at scale using management groups and Azure Policy, and verify plan coverage using the Coverage workbook

## Prerequisites

- Familiarity with Microsoft Defender for Cloud at a basic level
- Understanding of Azure resource types and Azure role-based access control (

**Fetched page evidence:**

![](/en-us/training/achievements/generic-badge.svg)

# Enable and configure workload protection plans in Microsoft Defender for Cloud

- Module
- 7 Units

 Intermediate 

 Security Engineer 

 Microsoft Defender for Cloud 

 Azure 

Enable Cloud Workload Protection Platform (CWPP) plans in Microsoft Defender for Cloud to defend servers, storage, databases, and AI workloads against active threats. You identify the right plan for each workload type — including Defender for AI Services and Defender for APIs — configure plan-specific settings such as the Defender for Servers P1/P2 tier distinction and Defender for Storage malware scanning, and deploy protection at subscription or management group scope. The module concludes by verifying coverage using the Coverage workbook.

## Learning objectives

After completing this module, you will be able to:

- Identify the CWPP plans available in Defender for Cloud and explain what workloads each plan protects — including Defender for AI Services and Defender for APIs
- Enable workload protection plans at the subscription level using Environment Settings in the Azure portal
- Configure Defender for Servers (Plan 1 vs. Plan 2) and Defender for Storage sub-settings for your protection requirements
- Deploy protection plans at scale using management groups and Azure Policy, and verify plan coverage using the Coverage workbook

## Prerequisites

- Familiarity with Microsoft Defender for Cloud at a basic level
- Understanding of Azure resource types and Azure role-based access control (RBAC)
- Knowledge of cloud security concepts including threat protection and security posture

## Get started with Azure

Choose the Azure account that's right for you. Pay as you go or try Azure free for up to 30 days. [Sign up.](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)

- [Introduction](1-introduction)
- [Understand the Defender for Cloud CWPP plan catalog](2-explore-workload-protection-plan-catalog)
- [Enable workload protection plans in Environment Settings](3-enable-plans-environment-settings)
- [Configure Defender for Storage and Defender for Databases](4-configure-storage-database-plans)
- [Deploy plans at scale and verify coverage](5-deploy-plans-scale-verify-coverage)
- [Knowledge check](6-knowledge-check)
- [Summary](7-summary)

Take the module assessment

 Module Assessment Results

Assess your understanding of this module. Sign in and answer 

### 4.4 Connect hybrid cloud and multicloud environments to Defender for Cloud, including Amazon Web Services (AWS) and Google Cloud Platform (GCP)

**Skill group:** Manage security posture by using Defender for Cloud

**Microsoft Docs Search query:** Microsoft Learn Connect hybrid cloud and multicloud environments to Defender for Cloud, including Amazon Web Services (AWS) and Google Cloud Platform (GCP) Manage security posture by using Defender for Cloud

**Verified source:** Connect Hybrid and multicloud Environments to Microsoft Defender for Cloud - Training — https://learn.microsoft.com/en-us/training/modules/connect-hybrid-multicloud-environments-defender/

**Search evidence:**

![](https://learn.microsoft.com/en-us/training/achievements/generic-badge.svg)

# Connect hybrid and multicloud environments to Microsoft Defender for Cloud

- Module
- 9 Units

 Intermediate 

 Security Engineer 

 Microsoft Defender for Cloud 

 Azure 

In this module, you connect on-premises servers, AWS accounts, and GCP projects to Microsoft Defender for Cloud to extend unified security coverage across your entire hybrid and multicloud estate. You learn how federated authentication secures connector access without storing long-lived credentials. Then you plan the right connector scope for each environment type, and configure native connectors for AWS and GCP. The module covers both CSPM (agentless) and CWPP (Azure Arc–enabled) coverage extension, and closes by verifying that unified posture and workload protection is active across all connected environments.

## Learning objectives

After completing this module, you'll be able to:

- Explain the multicloud connectivity model in Defender for Cloud, including how federated authentication works for AWS and GCP
[… page excerpt shortened …]

**Fetched page evidence:**

![](/en-us/training/achievements/generic-badge.svg)

# Connect hybrid and multicloud environments to Microsoft Defender for Cloud

- Module
- 9 Units

 Intermediate 

 Security Engineer 

 Microsoft Defender for Cloud 

 Azure 

In this module, you connect on-premises servers, AWS accounts, and GCP projects to Microsoft Defender for Cloud to extend unified security coverage across your entire hybrid and multicloud estate. You learn how federated authentication secures connector access without storing long-lived credentials. Then you plan the right connector scope for each environment type, and configure native connectors for AWS and GCP. The module covers both CSPM (agentless) and CWPP (Azure Arc–enabled) coverage extension, and closes by verifying that unified posture and workload protection is active across all connected environments.

## Learning objectives

After completing this module, you'll be able to:

- Explain the multicloud connectivity model in Defender for Cloud, including how federated authentication works for AWS and GCP connectors
- Plan a connector strategy for hybrid and multicloud environments, including scope, scan interval, and required permissions per environment type
- Connect on-premises machines to Defender for Cloud using Azure Arc-enabled servers
- Connect AWS accounts to Defender for Cloud using the native cloud connector and CloudFormation template
- Connect GCP projects to Defender for Cloud using the native cloud connector and GCloud deployment script
- Verify multicloud connectivity health and confirm CSPM and CWPP coverage surfaces across connected environments

## Prerequisites

- Familiarity with Microsoft Defender for Cloud at a basic level
- Understanding of Azure resource types and Azure role-based access control (RBAC)
- Knowledge of cloud IAM concepts including service accounts, roles, and trust relationships across Azure, AWS, and GCP

## Get started with Azure

Choose the Azure account that's right for you. Pay as you go or try Azure free for up to 30 days. [Sign up.](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)

- [Introduction](1-introduction)
- [Explore the Defender for Cloud multicloud connectivity model](2-explore-multicloud-connectivity-model)
- [Plan a connector strategy for hybrid and multicloud environments](3-plan-connector-strate
[… page excerpt shortened …]


### 4.5 Configure Microsoft Defender Vulnerability Management settings for Azure VMs

**Skill group:** Manage security posture by using Defender for Cloud

**Microsoft Docs Search query:** Microsoft Learn Configure Microsoft Defender Vulnerability Management settings for Azure VMs Manage security posture by using Defender for Cloud

**Verified source:** Configure Microsoft Defender Vulnerability Management Settings for Azure VMs - Training — https://learn.microsoft.com/en-us/training/modules/configure-defender-vulnerability-management/

**Search evidence:**

![](https://learn.microsoft.com/en-us/training/achievements/generic-badge.svg)

# Configure Microsoft Defender Vulnerability Management settings for Azure VMs

- Module
- 7 Units

 Intermediate 

 Security Engineer 

 Microsoft Defender for Cloud 

 Azure 

Configure Microsoft Defender Vulnerability Management for Azure VMs by selecting the appropriate scanning method for your Defender for Servers plan tier, enabling vulnerability assessment at subscription and machine scope, and reviewing findings in the Microsoft Defender portal. Apply Defender for Servers Plan 2 premium capabilities—security baselines assessment and vulnerable application blocking—to enforce ongoing compliance and reduce exploitation risk.

## Learning objectives

After completing this module, you'll be able to:

- Explore how Microsoft Defender Vulnerability Management integrates with Defender for Servers Plan 1 and Plan 2 to provide agent-based and agentless vulnerability scanning for Azure VMs
- Configure vulnerability scanning for Azure VMs at subscription and machine scope using Defender
[… page excerpt shortened …]

**Fetched page evidence:**

![](/en-us/training/achievements/generic-badge.svg)

# Configure Microsoft Defender Vulnerability Management settings for Azure VMs

- Module
- 7 Units

 Intermediate 

 Security Engineer 

 Microsoft Defender for Cloud 

 Azure 

Configure Microsoft Defender Vulnerability Management for Azure VMs by selecting the appropriate scanning method for your Defender for Servers plan tier, enabling vulnerability assessment at subscription and machine scope, and reviewing findings in the Microsoft Defender portal. Apply Defender for Servers Plan 2 premium capabilities—security baselines assessment and vulnerable application blocking—to enforce ongoing compliance and reduce exploitation risk.

## Learning objectives

After completing this module, you'll be able to:

- Explore how Microsoft Defender Vulnerability Management integrates with Defender for Servers Plan 1 and Plan 2 to provide agent-based and agentless vulnerability scanning for Azure VMs
- Configure vulnerability scanning for Azure VMs at subscription and machine scope using Defender for Cloud Environment Settings
- Review vulnerability findings, interpret CVE and severity data, and create disable rules to manage accepted risks in the Defender portal
- Apply Defender for Servers Plan 2 premium capabilities—security baselines assessment and application blocking—to enforce VM security posture

## Prerequisites

- Familiarity with Microsoft Defender for Cloud at a basic level
- Understanding of Defender for Servers Plan 1 and Plan 2 tiers
- Knowledge of Azure resource types and Azure role-based access control (RBAC)
- Familiarity with security recommendations in the Microsoft Defender for Cloud portal

## Get started with Azure

Choose the Azure account that's right for you. Pay as you go or try Azure free for up to 30 days. [Sign up.](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)

- [Introduction](1-introduction)
- [Explore Microsoft Defender Vulnerability Management (MDVM) integration with Defender for Servers](2-explore-vulnerability-management-integration-defender-servers)
- [Configure vulnerability scanning for Azure VMs](3-configure-vulnerability-scanning-azure-vms)
- [Review and manage vulnerability findings](4-review-manage-vulnerability-findings)
- [Apply Plan 2 premium MDVM capabilities](5-apply-premium-vulnerability-manag
[… page excerpt shortened …]


### 4.6 Discover unprotected assets and vulnerabilities by using Microsoft Defender External Attack Surface Management (EASM)

**Skill group:** Manage security posture by using Defender for Cloud

**Microsoft Docs Search query:** Microsoft Learn Discover unprotected assets and vulnerabilities by using Microsoft Defender External Attack Surface Management (EASM) Manage security posture by using Defender for Cloud

**Verified source:** External attack surface management in Defender for Cloud — https://learn.microsoft.com/en-us/azure/defender-for-cloud/concept-easm

**Search evidence:**

# External attack surface management in Defender for Cloud
Microsoft Defender for Cloud has the capability to perform external attack surface management, (outside-in) scans on multicloud environments. Defender for Cloud accomplishes this through its integration with [Microsoft Defender External Attack Surface Management](https://learn.microsoft.com/en-us/azure/external-attack-surface-management/overview). The integration allows organizations to improve their security posture while reducing the potential risk of being attacked by exploring their external attack surface. The integration is included with the Defender Cloud Security Posture Management (CSPM) plan by default and doesn't require a license from Defender External Attack Surface Management or any special configurations.
Defender External Attack Surface Management applies Microsoft’s crawling technology to discover assets that are related to your known online infrastructure, and actively scans these assets to discover new connections over time. Attack Surface Insights are generated by applying vulnerability and infrastructure
[… page excerpt shortened …]

**Fetched page evidence:**

# External attack surface management in Defender for Cloud

Microsoft Defender for Cloud has the capability to perform external attack surface management, (outside-in) scans on multicloud environments. Defender for Cloud accomplishes this through its integration with [Microsoft Defender External Attack Surface Management](/en-us/azure/external-attack-surface-management/overview). The integration allows organizations to improve their security posture while reducing the potential risk of being attacked by exploring their external attack surface. The integration is included with the Defender Cloud Security Posture Management (CSPM) plan by default and doesn't require a license from Defender External Attack Surface Management or any special configurations.

Defender External Attack Surface Management applies Microsoft’s crawling technology to discover assets that are related to your known online infrastructure, and actively scans these assets to discover new connections over time. Attack Surface Insights are generated by applying vulnerability and infrastructure data to showcase the key areas of concern for your organization, such as:

- Discover digital assets, always-on inventory.
- Analyze and prioritize risks and threats.
- Pinpoint attacker-exposed weaknesses, anywhere and on-demand.
- Gain visibility into third-party attack surfaces.

With this information, security and IT teams are able to identify unknowns, prioritize risks, eliminate threats, and extend vulnerability and exposure control beyond the firewall. The attack surface is made up of all the points of access that an unauthorized person could use to enter their system. The larger your attack surface is, the harder it's to protect.

External Attack Surface Management collects data on publicly exposed assets (“outside-in”) which Defender for Cloud's Cloud Security Posture Management (CSPM) (“inside-out”) plan uses to assist with internet-exposure validation and discovery capabilities.

Learn more about [Defender External Attack Surface Management](/en-us/azure/external-attack-surface-management/overview).

## External Attack Surface Management capabilities in Defender CSPM

The [Defender CSPM](concept-cloud-security-posture-management) plan utilizes the data collected through the Defender External Attack Surface Management integration to provide the following capabilities within t
[… page excerpt shortened …]


### 4.7 Create and connect workspaces in Microsoft Sentinel

**Skill group:** Implement activity and event collection in Microsoft Sentinel

**Microsoft Docs Search query:** Microsoft Learn Create and connect workspaces in Microsoft Sentinel Implement activity and event collection in Microsoft Sentinel

**Verified source:** Implement Activity and Event Collection in Microsoft Sentinel - Training — https://learn.microsoft.com/en-us/training/paths/implement-activity-event-collection-sentinel/

**Search evidence:**

![](https://learn.microsoft.com/en-us/training/achievements/generic-trophy.svg)

# Implement activity and event collection in Microsoft Sentinel

- Learning Path
- 8 Modules

## At a glance

- Level 

[Intermediate](https://learn.microsoft.com/en-us/training/browse/?levels=intermediate&amp;resource_type=learning%20path)
- Skill 

&nbsp;
- Product 

[Microsoft Sentinel](https://learn.microsoft.com/en-us/training/browse/?products=microsoft-sentinel&amp;resource_type=learning%20path)[Microsoft Defender XDR](https://learn.microsoft.com/en-us/training/browse/?products=defender-xdr&amp;resource_type=learning%20path)[Azure Log Analytics](https://learn.microsoft.com/en-us/training/browse/?products=azure-log-analytics&amp;resource_type=learning%20path)[Azure Monitor](https://learn.microsoft.com/en-us/training/browse/?products=azure-monitor&amp;resource_type=learning%20path)
- Role 

[Security Engineer](https://learn.microsoft.com/en-us/training/browse/?roles=security-engineer&amp;resource_type=learning%20path)
- Subject 

[Security](https://learn.microsoft.com/en-us/tra
[… page excerpt shortened …]

**Fetched page evidence:**

![](/en-us/training/achievements/generic-trophy.svg)

# Implement activity and event collection in Microsoft Sentinel

- Learning Path
- 8 Modules

## At a glance

- Level 

[Intermediate](/en-us/training/browse/?levels=intermediate&amp;resource_type=learning%20path)
- Skill 

&nbsp;
- Product 

[Microsoft Sentinel](/en-us/training/browse/?products=microsoft-sentinel&amp;resource_type=learning%20path)[Microsoft Defender XDR](/en-us/training/browse/?products=defender-xdr&amp;resource_type=learning%20path)[Azure Log Analytics](/en-us/training/browse/?products=azure-log-analytics&amp;resource_type=learning%20path)[Azure Monitor](/en-us/training/browse/?products=azure-monitor&amp;resource_type=learning%20path)
- Role 

[Security Engineer](/en-us/training/browse/?roles=security-engineer&amp;resource_type=learning%20path)
- Subject 

[Security](/en-us/training/browse/?subjects=security&amp;resource_type=learning%20path)[Cloud security](/en-us/training/browse/?subjects=cloud-security&amp;resource_type=learning%20path)

Build a complete event collection and response architecture in Microsoft Sentinel. In this learning path, you set up and secure a Microsoft Sentinel workspace, deploy Content Hub solutions, and connect Azure resource data. Then you collect Linux and Windows security events with data collection rules, and implement automated response workflows with Logic Apps playbooks. The final stage is to manage data retention and audit log access to meet compliance requirements.

## Prerequisites

- Working knowledge of Azure resource deployment and Azure role-based access control (RBAC)
- Familiarity with Log Analytics workspaces and basic Kusto Query Language (KQL) queries
- Understanding of Windows Server administration and Windows event logs
- Familiarity with networking fundamentals including TCP/UDP and the syslog protocol
- Foundational understanding of security operations concepts including Security Information and Event Management (SIEM), incidents, and alerting

**Achievement Code**

Would you like to request an achievement code?

## Modules in this learning path

[![](/en-us/training/achievements/create-and-manage-azure-sentinel-workspaces.svg)](../../modules/create-manage-azure-sentinel-workspaces/)

![](/en-us/training/achievements/create-and-manage-azure-sentinel-workspaces.svg)

[Create and manage Microso
[… page excerpt shortened …]



**Additional MCP search:** Microsoft Sentinel onboard Log Analytics workspace

**Additional fetched source:** Onboard Microsoft Sentinel to a Log Analytics workspace — https://learn.microsoft.com/en-us/azure/sentinel/quickstart-onboard

**Search evidence:**

# Onboard Microsoft Sentinel to a Log Analytics workspace
## Set up the Azure Activity data connector
Microsoft Sentinel ingests data from services and apps by connecting to the service and forwarding the events and logs to Microsoft Sentinel. For this quickstart, install the data connector to forward data for Azure Activity to Microsoft Sentinel.
1. In Microsoft Sentinel, select **Configuration** > **Data connectors** and search for and select the **Azure Activity** data connector.
2. In the connector details pane, select **Open connector page**. Use the instructions on the **Azure Activity** connector page to set up the data connector.
2.1. Select **Launch Azure Policy Assignment Wizard**.
2.2. On the **Basics** tab, set the **Scope** to the subscription and resource group that has activity to send to Microsoft Sentinel. For example, select the subscription that contains your Microsoft Sentinel instance.
2.3. Select the **Parameters** tab, and set the **Primary Log Analytics workspace**. This should be the workspace where Microsoft Sentinel is installed.
2.4. Select **Review + create** and **Create**.
## Generate activity data
Let's generate some activity data by enabling a rule that was included in the Azure Activity solution for Microsoft Sentinel. This step also shows you how to manage content in the content hub.
1. In Microsoft Sentinel, select **Content hub** and search for and select **Suspicious Resource deployment** rule template in the **Azure Activity** solution.
2. In the details pane, select **Create rule** to create a new rule using the **Analytics rule wizar

**Fetched page evidence:**

# Onboard Microsoft Sentinel to a Log Analytics workspace

In this quickstart, you'll enable Microsoft Sentinel and install a solution from the content hub. Then, you'll set up a data connector to start ingesting data into Microsoft Sentinel. Before you begin, make sure you meet the prerequisites, including an active Azure subscription and the required permissions.

Microsoft Sentinel comes with many data connectors for Microsoft products such as the Microsoft Defender XDR service-to-service connector. You can also enable built-in connectors for non-Microsoft products such as Syslog or Common Event Format (CEF). For this quickstart, you'll use the Azure Activity data connector that's available in the Azure Activity solution for Microsoft Sentinel.

To onboard to Microsoft Sentinel by using the API, see the latest supported version of [Sentinel Onboarding States](/en-us/rest/api/securityinsights/sentinel-onboarding-states).

## Prerequisites

- **Active Azure Subscription**: If you don't have one, create an [Azure free account](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn) before you begin.
- **Permissions**:

    - To enable Microsoft Sentinel, you need **contributor** permissions to the subscription in which the Microsoft Sentinel workspace resides.
    - To use Microsoft Sentinel, you need either **Microsoft Sentinel Contributor** or **Microsoft Sentinel Reader** permissions on the resource group that the workspace belongs to.
    - To install or manage solutions in the content hub, you need the **Microsoft Sentinel Contributor** role on the resource group that the workspace belongs to.
    - If you are a new Microsoft Sentinel customer and have permissions of a subscription [Owner](/en-us/azure/role-based-access-control/built-in-roles#owner) or a [User access administrator](/en-us/azure/role-based-access-control/built-in-roles#user-access-administrator), your workspace is automatically onboarded to the Defender portal. Users of such workspaces use [Microsoft Sentinel in the Defender portal](microsoft-sentinel-defender-portal) only.
- **Microsoft Sentinel is a paid service**: Review the [Microsoft Sentinel pricing options](https://go.microsoft.com/fwlink/?linkid=2104058) and the [Microsoft Sentinel pricing page](https://azure.microsoft.com/pricing/details/azure-sentinel/).
- Before deploying Microsoft Sentinel to a production environment, review the [predeployment activities and prerequisites for dep

### 4.8 Assign roles in Microsoft Sentinel

**Skill group:** Implement activity and event collection in Microsoft Sentinel

**Microsoft Docs Search query:** Microsoft Learn Assign roles in Microsoft Sentinel Implement activity and event collection in Microsoft Sentinel

**Verified source:** Implement Activity and Event Collection in Microsoft Sentinel - Training — https://learn.microsoft.com/en-us/training/paths/implement-activity-event-collection-sentinel/

**Search evidence:**

![](https://learn.microsoft.com/en-us/training/achievements/generic-trophy.svg)

# Implement activity and event collection in Microsoft Sentinel

- Learning Path
- 8 Modules

## At a glance

- Level 

[Intermediate](https://learn.microsoft.com/en-us/training/browse/?levels=intermediate&amp;resource_type=learning%20path)
- Skill 

&nbsp;
- Product 

[Microsoft Sentinel](https://learn.microsoft.com/en-us/training/browse/?products=microsoft-sentinel&amp;resource_type=learning%20path)[Microsoft Defender XDR](https://learn.microsoft.com/en-us/training/browse/?products=defender-xdr&amp;resource_type=learning%20path)[Azure Log Analytics](https://learn.microsoft.com/en-us/training/browse/?products=azure-log-analytics&amp;resource_type=learning%20path)[Azure Monitor](https://learn.microsoft.com/en-us/training/browse/?products=azure-monitor&amp;resource_type=learning%20path)
- Role 

[Security Engineer](https://learn.microsoft.com/en-us/training/browse/?roles=security-engineer&amp;resource_type=learning%20path)
- Subject 

[Security](https://learn.microsoft.com/en-us/tra
[… page excerpt shortened …]

**Fetched page evidence:**

![](/en-us/training/achievements/generic-trophy.svg)

# Implement activity and event collection in Microsoft Sentinel

- Learning Path
- 8 Modules

## At a glance

- Level 

[Intermediate](/en-us/training/browse/?levels=intermediate&amp;resource_type=learning%20path)
- Skill 

&nbsp;
- Product 

[Microsoft Sentinel](/en-us/training/browse/?products=microsoft-sentinel&amp;resource_type=learning%20path)[Microsoft Defender XDR](/en-us/training/browse/?products=defender-xdr&amp;resource_type=learning%20path)[Azure Log Analytics](/en-us/training/browse/?products=azure-log-analytics&amp;resource_type=learning%20path)[Azure Monitor](/en-us/training/browse/?products=azure-monitor&amp;resource_type=learning%20path)
- Role 

[Security Engineer](/en-us/training/browse/?roles=security-engineer&amp;resource_type=learning%20path)
- Subject 

[Security](/en-us/training/browse/?subjects=security&amp;resource_type=learning%20path)[Cloud security](/en-us/training/browse/?subjects=cloud-security&amp;resource_type=learning%20path)

Build a complete event collection and response architecture in Microsoft Sentinel. In this learning path, you set up and secure a Microsoft Sentinel workspace, deploy Content Hub solutions, and connect Azure resource data. Then you collect Linux and Windows security events with data collection rules, and implement automated response workflows with Logic Apps playbooks. The final stage is to manage data retention and audit log access to meet compliance requirements.

## Prerequisites

- Working knowledge of Azure resource deployment and Azure role-based access control (RBAC)
- Familiarity with Log Analytics workspaces and basic Kusto Query Language (KQL) queries
- Understanding of Windows Server administration and Windows event logs
- Familiarity with networking fundamentals including TCP/UDP and the syslog protocol
- Foundational understanding of security operations concepts including Security Information and Event Management (SIEM), incidents, and alerting

**Achievement Code**

Would you like to request an achievement code?

## Modules in this learning path

[![](/en-us/training/achievements/create-and-manage-azure-sentinel-workspaces.svg)](../../modules/create-manage-azure-sentinel-workspaces/)

![](/en-us/training/achievements/create-and-manage-azure-sentinel-workspaces.svg)

[Create and manage Microso
[… page excerpt shortened …]



**Additional MCP search:** Microsoft Sentinel roles permissions least privilege

**Additional fetched source:** Prerequisites to deploy Microsoft Sentinel — https://learn.microsoft.com/en-us/azure/sentinel/prerequisites

**Search evidence:**

# Prerequisites to deploy Microsoft Sentinel
Before deploying Microsoft Sentinel, make sure that your Azure tenant meets the requirements listed in this article. This article is part of the [Deployment guide for Microsoft Sentinel](https://learn.microsoft.com/azure/sentinel/deploy-overview).
## Licensing and subscription requirements
| Requirement | Description| 
|  --- | ---  |
| **Licensing, tenant, or individual account** | A [Microsoft Entra ID license and tenant](https://learn.microsoft.com/en-us/azure/active-directory/develop/quickstart-create-new-tenant), or an [individual account with a valid payment method](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn), are required to access Azure and deploy resources. |
| **Azure subscription** | An [Azure subscription](https://learn.microsoft.com/en-us/azure/cost-management-billing/manage/create-subscription) is required to track resource creation and billing. |
| **Permissions** | Assign [relevant permissions](https://learn.microsoft.com/en-us/azure/role-based-access-control/) to your subscription. For new subscriptions, designate an [owner/contributor](https://learn.microsoft.com/en-us/azure/role-based-access-control/rbac-and-directory-admin-roles). - To maintain the least privileged access, assign roles at resource group level. - For more control over permissions and access, set up custom roles. For more information, see [Role-based access control](https://learn.microsoft.com/en-us/azure/role-based-access-control/custom-roles) (RBAC).- For extra separation between users and security users,

**Fetched page evidence:**

# Prerequisites to deploy Microsoft Sentinel

Before deploying Microsoft Sentinel, make sure that your Azure tenant meets the requirements listed in this article. This article is part of the [Deployment guide for Microsoft Sentinel](deploy-overview).

## Licensing and subscription requirements

| Requirement | Description |
| --- | --- |
| **Licensing, tenant, or individual account** | A [Microsoft Entra ID license and tenant](/en-us/azure/active-directory/develop/quickstart-create-new-tenant), or an [individual account with a valid payment method](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn), are required to access Azure and deploy resources. |
| **Azure subscription** | An [Azure subscription](/en-us/azure/cost-management-billing/manage/create-subscription) is required to track resource creation and billing. |
| **Permissions** | Assign [relevant permissions](/en-us/azure/role-based-access-control/) to your subscription. For new subscriptions, designate an [owner/contributor](/en-us/azure/role-based-access-control/rbac-and-directory-admin-roles). - To maintain the least privileged access, assign roles at resource group level. - For more control over permissions and access, set up custom roles. For more information, see [Role-based access control](/en-us/azure/role-based-access-control/custom-roles) (RBAC).- For extra separation between users and security users, consider [resource-context](resource-context-rbac) or [table-level RBAC](https://techcommunity.microsoft.com/t5/azure-sentinel/table-level-rbac-in-azure-sentinel/ba-p/965043).  For more information about other roles and permissions supported for Microsoft Sentinel, see [Permissions in Microsoft Sentinel](roles). |

## Workspace requirements

A [Log Analytics workspace](/en-us/azure/azure-monitor/logs/quick-create-workspace) is required to house the data that Microsoft Sentinel ingests and analyzes for detections, analytics, and other features. For more information, see [Design a Log Analytics workspace architecture](/en-us/azure/azure-monitor/logs/workspace-design?toc=/azure/sentinel/TOC.json&amp;bc=/azure/sentinel/breadcrumb/toc.json).

The Log Analytics workspace must not have a resource lock applied, and the workspace pricing tier must be pay-as-you-go or a commitment tier. Log Analytics legacy pricing tiers and resource locks aren't supported when enabling Microsoft Sentinel. For more information about pricing tiers, see [Simplified pricing

### 4.9 Implement and use content hub solutions

**Skill group:** Implement activity and event collection in Microsoft Sentinel

**Microsoft Docs Search query:** Microsoft Learn Implement and use content hub solutions Implement activity and event collection in Microsoft Sentinel

**Verified source:** Implement Activity and Event Collection in Microsoft Sentinel - Training — https://learn.microsoft.com/en-us/training/paths/implement-activity-event-collection-sentinel/

**Search evidence:**

![](https://learn.microsoft.com/en-us/training/achievements/generic-trophy.svg)

# Implement activity and event collection in Microsoft Sentinel

- Learning Path
- 8 Modules

## At a glance

- Level 

[Intermediate](https://learn.microsoft.com/en-us/training/browse/?levels=intermediate&amp;resource_type=learning%20path)
- Skill 

&nbsp;
- Product 

[Microsoft Sentinel](https://learn.microsoft.com/en-us/training/browse/?products=microsoft-sentinel&amp;resource_type=learning%20path)[Microsoft Defender XDR](https://learn.microsoft.com/en-us/training/browse/?products=defender-xdr&amp;resource_type=learning%20path)[Azure Log Analytics](https://learn.microsoft.com/en-us/training/browse/?products=azure-log-analytics&amp;resource_type=learning%20path)[Azure Monitor](https://learn.microsoft.com/en-us/training/browse/?products=azure-monitor&amp;resource_type=learning%20path)
- Role 

[Security Engineer](https://learn.microsoft.com/en-us/training/browse/?roles=security-engineer&amp;resource_type=learning%20path)
- Subject 

[Security](https://learn.microsoft.com/en-us/tra
[… page excerpt shortened …]

**Fetched page evidence:**

![](/en-us/training/achievements/generic-trophy.svg)

# Implement activity and event collection in Microsoft Sentinel

- Learning Path
- 8 Modules

## At a glance

- Level 

[Intermediate](/en-us/training/browse/?levels=intermediate&amp;resource_type=learning%20path)
- Skill 

&nbsp;
- Product 

[Microsoft Sentinel](/en-us/training/browse/?products=microsoft-sentinel&amp;resource_type=learning%20path)[Microsoft Defender XDR](/en-us/training/browse/?products=defender-xdr&amp;resource_type=learning%20path)[Azure Log Analytics](/en-us/training/browse/?products=azure-log-analytics&amp;resource_type=learning%20path)[Azure Monitor](/en-us/training/browse/?products=azure-monitor&amp;resource_type=learning%20path)
- Role 

[Security Engineer](/en-us/training/browse/?roles=security-engineer&amp;resource_type=learning%20path)
- Subject 

[Security](/en-us/training/browse/?subjects=security&amp;resource_type=learning%20path)[Cloud security](/en-us/training/browse/?subjects=cloud-security&amp;resource_type=learning%20path)

Build a complete event collection and response architecture in Microsoft Sentinel. In this learning path, you set up and secure a Microsoft Sentinel workspace, deploy Content Hub solutions, and connect Azure resource data. Then you collect Linux and Windows security events with data collection rules, and implement automated response workflows with Logic Apps playbooks. The final stage is to manage data retention and audit log access to meet compliance requirements.

## Prerequisites

- Working knowledge of Azure resource deployment and Azure role-based access control (RBAC)
- Familiarity with Log Analytics workspaces and basic Kusto Query Language (KQL) queries
- Understanding of Windows Server administration and Windows event logs
- Familiarity with networking fundamentals including TCP/UDP and the syslog protocol
- Foundational understanding of security operations concepts including Security Information and Event Management (SIEM), incidents, and alerting

**Achievement Code**

Would you like to request an achievement code?

## Modules in this learning path

[![](/en-us/training/achievements/create-and-manage-azure-sentinel-workspaces.svg)](../../modules/create-manage-azure-sentinel-workspaces/)

![](/en-us/training/achievements/create-and-manage-azure-sentinel-workspaces.svg)

[Create and manage Microso
[… page excerpt shortened …]



**Additional MCP search:** Microsoft Sentinel content hub solutions install

**Additional fetched source:** Enhance threat detection with Global Secure Access in Microsoft Sentinel — https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-sentinel-integration

**Search evidence:**

# Enhance threat detection with Global Secure Access in Microsoft Sentinel
## Install the Global Secure Access solution from the Sentinel content hub
The Global Secure Access solution includes three workbooks and seven analytics rules. To install the solution:
1. Sign in to the [Microsoft Defender portal](https://security.microsoft.com/).
2. Browse to **Microsoft Sentinel** > **Content management** > **Content hub**.
3. In the **Search** field, enter **Global Secure Access** to filter the catalog. [![Screenshot of the Global Secure Access solution as a search result.](https://learn.microsoft.com/entra/global-secure-access/media/how-to-sentinel-integration/solution-search-result.png)](media/how-to-sentinel-integration/solution-search-result.png#lightbox)
4. Select the **Global Secure Access** solution. Its description opens.
5. Select **Install** to add the solution to your workspace. [![Screenshot of the solution description with the Install button highlighted.](https://learn.microsoft.com/entra/global-secure-access/media/how-to-sentinel-integration/install-solution.png)](media/how-to-sentinel-integration/install-solution-expanded.png#lightbox)
After the solution installs, you can enable its workbooks and analytics rules. The **Network Traffic Insights** and **MCP Servers Dashboard** workbooks need only the Global Secure Access diagnostic settings you already configured. The **Enriched Microsoft 365 logs** workbook also requires Microsoft 365 audit data, which you enable through a separate Sentinel data connector. See the next section.
### Enable enriched Microsoft 365 logs

**Fetched page evidence:**

# Enhance threat detection with Global Secure Access in Microsoft Sentinel

Global Secure Access integrates with Microsoft Sentinel, so organizations can stream network traffic logs, audit logs, and alerts directly into Sentinel. This integration uses Microsoft Entra diagnostic settings and a Global Secure Access content hub package with preconfigured workbooks and analytics rules to enhance security monitoring and visualization. Organizations can use this integration to correlate Global Secure Access data with other Microsoft security services to improve threat detection and response across their environments.

## Prerequisites

To integrate Global Secure Access with Microsoft Sentinel, you need the following configurations and permissions:

- Microsoft Sentinel, enabled on a Log Analytics workspace. For more information, see [create a Log Analytics workspace](/en-us/azure/azure-monitor/logs/quick-create-workspace).
- Global Secure Access, configured with traffic forwarding profiles such as Microsoft 365, Internet Access, and Private Access.
- A Microsoft Entra ID data connector, configured according to the instructions in [Send data to Microsoft Sentinel using the Microsoft Entra ID data connector](/en-us/azure/sentinel/connect-azure-active-directory).
- An active Azure subscription.
- **Microsoft Entra Security Administrator** role to configure diagnostic settings.
- **Microsoft Sentinel Contributor** permissions for the resource group that the workspace belongs to, to install or manage solutions and configure analytics in the content hub.
- **Contributor** permissions for the subscription where the Microsoft Sentinel workspace resides to enable Microsoft Sentinel.

## Configure Microsoft Entra diagnostic settings

To configure Microsoft Entra diagnostic settings so Global Secure Access can stream data to your Log Analytics workspace:

1. Sign in to the [Microsoft Entra admin center](https://entra.microsoft.com/) as at least a [Security Administrator](../identity/role-based-access-control/permissions-reference#security-administrator).
2. Browse to **Entra ID** &gt; **Monitoring & health** &gt; **Diagnostic settings**. The **General** settings appear by default.
3. Select **Add diagnostic setting** to create a new setting.
4. Enter a **Diagnostic setting name**.
5. In the **Logs** section, select the following **Categories**:

    | Diagnostic setting category | Sentinel or Log Analytics table | Microsoft Entra navigation | What


**Additional fetched source:** Discover and manage Microsoft Sentinel content — https://learn.microsoft.com/en-us/azure/sentinel/sentinel-solutions-deploy

**Fetched page evidence:**

# Discover and manage Microsoft Sentinel out-of-the-box content

The Microsoft Sentinel Content hub is your centralized location to discover and manage out-of-the-box (built-in) content. In the Content hub, you find packaged solutions for end-to-end products by domain or industry. You have access to the vast number of standalone contributions hosted in our GitHub repository and feature blades.

- Discover solutions and standalone content with a consistent set of filtering capabilities based on status, content type, support, provider, and category.
- Install content in your workspace all at once or individually.
- View content in list view and quickly see which solutions have updates. Update solutions all at once while standalone content updates automatically.
- Manage a solution to install its content types and get the latest changes.
- Configure standalone content to create new active items based on the most up-to-date template.

If you're a partner who wants to create your own solution, see the [Microsoft Sentinel Solutions Build Guide](https://aka.ms/sentinelsolutionsbuildguide) for solution authoring and publishing.

Important

After **March 31, 2027**, Microsoft Sentinel will no longer be supported in the Azure portal and will be available only in the Microsoft Defender portal. All customers using Microsoft Sentinel in the Azure portal will be [redirected to the Defender portal and will use Microsoft Sentinel in the Defender portal only](overview#microsoft-sentinel-in-the-azure-portal-retirement-timeline).

If you're still using Microsoft Sentinel in the Azure portal, we recommend that you start planning your [transition to the Defender portal](move-to-defender) to ensure a smooth transition and take full advantage of the [unified security operations experience offered by Microsoft Defender](/en-us/defender-xdr/isoc-overview).

## Prerequisites

To install, update, or delete standalone content or solutions in content hub, you need the **Microsoft Sentinel Contributor** role at the resource group level.

For more information about other roles and permissions supported for Microsoft Sentinel, see [Permissions in Microsoft Sentinel](roles).

## Discover content

The content hub offers the best way to find new content or manage the solutions you already installed.

1. For Microsoft Sentinel in the [Defender portal](https://security.microsoft.com/), select **Microsoft Sentinel** &gt; **Content management** &gt; **Content hub**. For Microsoft Sentinel in the [Azure portal](https://portal.azure.com), under **Content management**, select **Content hub**.

    The **Content hub** page displays a searchable grid or a list of solutions and standalone content.
2. Search for the solutions or standalone content items that you need. Either select specific values from the filters, or enter a search term into the **Search** box. Searches use AI to support fuzzy searches and approximate vocabulary.

    Press **ENTER** to start the search. Results are limited to 50 items, including solutions and content items within solutions. If you don't find what you need, refine your search or try different filters.

    For more information, see [Categories for Microsoft Sentinel out-of-the-box content and solutions](sentinel-solutions#categories-for-microsoft-sentinel-out-of-the-box-content-and-solutions).
3. In the list view (![](media/sentinel-solutions-deploy/list-view.png) ), select a solution from the list to view infor

### 4.10 Configure and use Microsoft data connectors for Azure resources

**Skill group:** Implement activity and event collection in Microsoft Sentinel

**Microsoft Docs Search query:** Microsoft Learn Configure and use Microsoft data connectors for Azure resources Implement activity and event collection in Microsoft Sentinel

**Verified source:** Onboard Microsoft Sentinel to a Log Analytics workspace — https://learn.microsoft.com/en-us/azure/sentinel/quickstart-onboard

**Search evidence:**

# Onboard Microsoft Sentinel to a Log Analytics workspace
## Set up the Azure Activity data connector
Microsoft Sentinel ingests data from services and apps by connecting to the service and forwarding the events and logs to Microsoft Sentinel. For this quickstart, install the data connector to forward data for Azure Activity to Microsoft Sentinel.
1. In Microsoft Sentinel, select **Configuration** > **Data connectors** and search for and select the **Azure Activity** data connector.
2. In the connector details pane, select **Open connector page**. Use the instructions on the **Azure Activity** connector page to set up the data connector.
2.1. Select **Launch Azure Policy Assignment Wizard**.
2.2. On the **Basics** tab, set the **Scope** to the subscription and resource group that has activity to send to Microsoft Sentinel. For example, select the subscription that contains your Microsoft Sentinel instance.
2.3. Select the **Parameters** tab, and set the **Primary Log Analytics workspace**. This should be the workspace where Microsoft Sentinel is installed.
2.4. Select **Review + crea
[… page excerpt shortened …]

**Fetched page evidence:**

# Onboard Microsoft Sentinel to a Log Analytics workspace

In this quickstart, you'll enable Microsoft Sentinel and install a solution from the content hub. Then, you'll set up a data connector to start ingesting data into Microsoft Sentinel. Before you begin, make sure you meet the prerequisites, including an active Azure subscription and the required permissions.

Microsoft Sentinel comes with many data connectors for Microsoft products such as the Microsoft Defender XDR service-to-service connector. You can also enable built-in connectors for non-Microsoft products such as Syslog or Common Event Format (CEF). For this quickstart, you'll use the Azure Activity data connector that's available in the Azure Activity solution for Microsoft Sentinel.

To onboard to Microsoft Sentinel by using the API, see the latest supported version of [Sentinel Onboarding States](/en-us/rest/api/securityinsights/sentinel-onboarding-states).

## Prerequisites

- **Active Azure Subscription**: If you don't have one, create an [Azure free account](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn) before you begin.
- **Permissions**:

    - To enable Microsoft Sentinel, you need **contributor** permissions to the subscription in which the Microsoft Sentinel workspace resides.
    - To use Microsoft Sentinel, you need either **Microsoft Sentinel Contributor** or **Microsoft Sentinel Reader** permissions on the resource group that the workspace belongs to.
    - To install or manage solutions in the content hub, you need the **Microsoft Sentinel Contributor** role on the resource group that the workspace belongs to.
    - If you are a new Microsoft Sentinel customer and have permissions of a subscription [Owner](/en-us/azure/role-based-access-control/built-in-roles#owner) or a [User access administrator](/en-us/azure/role-based-access-control/built-in-roles#user-access-administrator), your workspace is automatically onboarded to the Defender portal. Users of such workspaces use [Microsoft Sentinel in the Defender portal](microsoft-sentinel-defender-portal) only.
- **Microsoft Sentinel is a paid service**: Review the [Microsoft Sentinel pricing options](https://go.microsoft.com/fwlink/?linkid=2104058) and the [Microsoft Sentinel pricing page](https://azure.microsoft.com/pricing/details/azure-sentinel/).
- Before deploying Microsoft
[… page excerpt shortened …]


### 4.11 Implement and configure syslog and Common Event Format (CEF) event collections

**Skill group:** Implement activity and event collection in Microsoft Sentinel

**Microsoft Docs Search query:** Microsoft Learn Implement and configure syslog and Common Event Format (CEF) event collections Implement activity and event collection in Microsoft Sentinel

**Verified source:** Implement Activity and Event Collection in Microsoft Sentinel - Training — https://learn.microsoft.com/en-us/training/paths/implement-activity-event-collection-sentinel/

**Search evidence:**

![](https://learn.microsoft.com/en-us/training/achievements/generic-trophy.svg)

# Implement activity and event collection in Microsoft Sentinel

- Learning Path
- 8 Modules

## At a glance

- Level 

[Intermediate](https://learn.microsoft.com/en-us/training/browse/?levels=intermediate&amp;resource_type=learning%20path)
- Skill 

&nbsp;
- Product 

[Microsoft Sentinel](https://learn.microsoft.com/en-us/training/browse/?products=microsoft-sentinel&amp;resource_type=learning%20path)[Microsoft Defender XDR](https://learn.microsoft.com/en-us/training/browse/?products=defender-xdr&amp;resource_type=learning%20path)[Azure Log Analytics](https://learn.microsoft.com/en-us/training/browse/?products=azure-log-analytics&amp;resource_type=learning%20path)[Azure Monitor](https://learn.microsoft.com/en-us/training/browse/?products=azure-monitor&amp;resource_type=learning%20path)
- Role 

[Security Engineer](https://learn.microsoft.com/en-us/training/browse/?roles=security-engineer&amp;resource_type=learning%20path)
- Subject 

[Security](https://learn.microsoft.com/en-us/tra
[… page excerpt shortened …]

**Fetched page evidence:**

![](/en-us/training/achievements/generic-trophy.svg)

# Implement activity and event collection in Microsoft Sentinel

- Learning Path
- 8 Modules

## At a glance

- Level 

[Intermediate](/en-us/training/browse/?levels=intermediate&amp;resource_type=learning%20path)
- Skill 

&nbsp;
- Product 

[Microsoft Sentinel](/en-us/training/browse/?products=microsoft-sentinel&amp;resource_type=learning%20path)[Microsoft Defender XDR](/en-us/training/browse/?products=defender-xdr&amp;resource_type=learning%20path)[Azure Log Analytics](/en-us/training/browse/?products=azure-log-analytics&amp;resource_type=learning%20path)[Azure Monitor](/en-us/training/browse/?products=azure-monitor&amp;resource_type=learning%20path)
- Role 

[Security Engineer](/en-us/training/browse/?roles=security-engineer&amp;resource_type=learning%20path)
- Subject 

[Security](/en-us/training/browse/?subjects=security&amp;resource_type=learning%20path)[Cloud security](/en-us/training/browse/?subjects=cloud-security&amp;resource_type=learning%20path)

Build a complete event collection and response architecture in Microsoft Sentinel. In this learning path, you set up and secure a Microsoft Sentinel workspace, deploy Content Hub solutions, and connect Azure resource data. Then you collect Linux and Windows security events with data collection rules, and implement automated response workflows with Logic Apps playbooks. The final stage is to manage data retention and audit log access to meet compliance requirements.

## Prerequisites

- Working knowledge of Azure resource deployment and Azure role-based access control (RBAC)
- Familiarity with Log Analytics workspaces and basic Kusto Query Language (KQL) queries
- Understanding of Windows Server administration and Windows event logs
- Familiarity with networking fundamentals including TCP/UDP and the syslog protocol
- Foundational understanding of security operations concepts including Security Information and Event Management (SIEM), incidents, and alerting

**Achievement Code**

Would you like to request an achievement code?

## Modules in this learning path

[![](/en-us/training/achievements/create-and-manage-azure-sentinel-workspaces.svg)](../../modules/create-manage-azure-sentinel-workspaces/)

![](/en-us/training/achievements/create-and-manage-azure-sentinel-workspaces.svg)

[Create and manage Microso
[… page excerpt shortened …]



**Additional MCP search:** Microsoft Sentinel CEF syslog Azure Monitor Agent data collection rules

**Additional fetched source:** Ingest syslog and CEF messages to Microsoft Sentinel with the Azure Monitor Agent — https://learn.microsoft.com/en-us/azure/sentinel/connect-cef-syslog-ama

**Search evidence:**

# Ingest syslog and CEF messages to Microsoft Sentinel with the Azure Monitor Agent
## Configure the data connector
### **Azure or Defender portal**
Use the Azure or Defender portal to create a data collection rule (DCR) and install the Azure Monitor Agent on your log forwarder.
### Create data collection rule (DCR)
To get started, open either the **Syslog via AMA** or **Common Event Format (CEF) via AMA** data connector in Microsoft Sentinel and create a data collection rule (DCR).
1. For Microsoft Sentinel in the [Azure portal](https://portal.azure.com), under **Configuration**, select **Data connectors**. For Microsoft Sentinel in the [Defender portal](https://security.microsoft.com/), select **Microsoft Sentinel** > **Configuration** > **Data connectors**.
2. For syslog, type *Syslog* in the **Search** box. From the results, select the **Syslog via AMA** connector. For CEF, type *CEF* in the **Search** box. From the results, select the **Common Event Format (CEF) via AMA** connector.
3. Select **Open connector page** on the details pane.
4. In the **Configuration** area, select **+Create data collection rule**.
 [![Screenshot showing the Syslog via AMA connector page.](https://learn.microsoft.com/azure/sentinel/media/connect-cef-ama/syslog-connector-page-create-dcr.png)](media/connect-cef-ama/syslog-connector-page-create-dcr.png#lightbox)
 [![Screenshot showing the CEF via AMA connector page.](https://learn.microsoft.com/azure/sentinel/media/connect-cef-ama/cef-connector-page-create-dcr.png)](media/connect-cef-ama/cef-connector-page-create-dcr.png#lightbox)
5. In the **

**Fetched page evidence:**

# Ingest syslog and CEF messages to Microsoft Sentinel with the Azure Monitor Agent

This article shows you how to use the **Syslog via AMA** and **Common Event Format (CEF) via AMA** connectors to filter and ingest syslog and CEF messages from Linux machines, network devices, and security appliances. Before you begin, make sure you have the required permissions, agents, and log forwarder setup as described in the Prerequisites. To learn more about these data connectors, see [Syslog and Common Event Format (CEF) via AMA connectors for Microsoft Sentinel](cef-syslog-ama-overview).

Note

Container Insights supports automatic collection of syslog events from Linux nodes in your AKS clusters. Learn more in [Syslog collection with Container Insights](/en-us/azure/azure-monitor/containers/container-insights-syslog).

## Prerequisites

Before you begin, review the following Microsoft Sentinel, log forwarder, and machine security prerequisites to ensure you have the resources configured and the appropriate permissions assigned as described in the Microsoft Sentinel prerequisites, Log forwarder prerequisites, and Machine security prerequisites sections.

### Microsoft Sentinel prerequisites

Install the appropriate Microsoft Sentinel solution and make sure you have the permissions to complete the steps in this article.

- Install the appropriate solution from the **Content hub** in Microsoft Sentinel. For more information, see [Discover and manage Microsoft Sentinel out-of-the-box content](sentinel-solutions-deploy).
- Identify which data connector the Microsoft Sentinel solution requires **Syslog via AMA** or **Common Event Format (CEF) via AMA** and whether you need to install the **Syslog** or **Common Event Format** solution. To fulfill this prerequisite,

    - In the **Content hub**, select **Manage** on the installed solution and review the data connector listed.
    - If either **Syslog via AMA** or **Common Event Format (CEF) via AMA** isn't installed with the solution, identify whether you need to install the **Syslog** or **Common Event Format** solution by finding your appliance or device from one of the following articles:

        - [CEF via AMA data connector - Configure specific appliance or device for Microsoft Sentinel data ingestion](unified-connector-cef-device)
        - [Syslog via AMA data connector - Configure specific appliance or device for Microsoft Sentinel data ingestion](unified-connector-syslog-device)

     

### 4.12 Implement and configure collection of Windows Security events by using data collection rules, including Windows Event Forwarding (WEF)

**Skill group:** Implement activity and event collection in Microsoft Sentinel

**Microsoft Docs Search query:** Microsoft Learn Implement and configure collection of Windows Security events by using data collection rules, including Windows Event Forwarding (WEF) Implement activity and event collection in Microsoft Sentinel

**Verified source:** Connect Microsoft Sentinel to other Microsoft services with a Windows agent-based data connector — https://learn.microsoft.com/en-us/azure/sentinel/connect-services-windows-based

**Search evidence:**

# Connect Microsoft Sentinel to other Microsoft services with a Windows agent-based data connector
## Prerequisites
1. You must have read and write permissions on the Microsoft Sentinel workspace.
2. To collect events from any system that is not an Azure virtual machine, the system must have [**Azure Arc**](https://learn.microsoft.com/en-us/azure/azure-monitor/agents/azure-monitor-agent-manage) installed and enabled *before* you enable the Azure Monitor Agent-based connector.
  This includes:
2.1. Windows servers installed on physical machines
2.2. Windows servers installed on on-premises virtual machines
2.3. Windows servers installed on virtual machines in non-Azure clouds
3. For the Windows Forwarded Events data connector:
3.1. You must have Windows Event Collection (WEC) enabled and running, with the Azure Monitor Agent installed on the WEC machine.
3.2. We recommend installing the [Advanced Security Information Model (ASIM)](https://learn.microsoft.com/azure/sentinel/normalization) parsers to ensure full support for data normalization. You can deploy these parsers from the [`Azu
[… page excerpt shortened …]

**Fetched page evidence:**

# Connect Microsoft Sentinel to other Microsoft services with a Windows agent-based data connector

This article describes how to connect Microsoft Sentinel to other Microsoft services Windows agent-based connections. Microsoft Sentinel uses the Azure Monitor Agent to provide built-in, service-to-service support for data ingestion from many Azure and Microsoft 365 services, Amazon Web Services, and various Windows Server services.

The [Azure Monitor Agent](/en-us/azure/azure-monitor/agents/azure-monitor-agent-overview) uses **Data collection rules (DCRs)** to define the data to collect from each agent. Data collection rules offer you two distinct advantages:

- **Manage collection settings at scale** while still allowing unique, scoped configurations for subsets of machines. They are independent of the workspace and independent of the virtual machine, which means they can be defined once and reused across machines and environments. See [Configure data collection for the Azure Monitor Agent](/en-us/azure/azure-monitor/agents/azure-monitor-agent-data-collection).
- **Build custom filters** to choose the exact events you want to ingest. The Azure Monitor Agent uses these rules to filter the data *at the source* and ingest only the events you want, while leaving everything else behind. This can save you a lot of money in data ingestion costs!

Note

For information about feature availability in US Government clouds, see the Microsoft Sentinel tables in [Cloud feature availability for US Government customers](/en-us/azure/security/fundamentals/feature-availability).

Important

Some connectors based on the Azure Monitor Agent (AMA) are currently in **PREVIEW**. See the [Supplemental Terms of Use for Microsoft Azure Previews](https://azure.microsoft.com/support/legal/preview-supplemental-terms/) for additional legal terms that apply to Azure features that are in beta, preview, or otherwise not yet released into general availability.

## Prerequisites

- You must have read and write permissions on the Microsoft Sentinel workspace.
- To collect events from any system that is not an Azure virtual machine, the system must have [**Azure Arc**](/en-us/azure/azure-monitor/agents/azure-monitor-agent-manage) installed and enabled *before* you enable the Azure Monitor Agent-based connector.

    This includes:

    - Windows servers installed on phy
[… page excerpt shortened …]



**Supplemental fetched source:** Microsoft Sentinel KQL detection samples — https://learn.microsoft.com/en-us/azure/sentinel/migration-arcsight-detection-rules

**Fetched page evidence:**

# Migrate ArcSight detection rules to Microsoft Sentinel

This article describes how to identify, compare, and migrate your ArcSight detection rules to Microsoft Sentinel analytics rules.

## Identify and migrate rules

Microsoft Sentinel uses machine learning analytics to create high-fidelity and actionable incidents, and some of your existing detections may be redundant in Microsoft Sentinel. Therefore, don't migrate all of your detection and analytics rules blindly. Review the following considerations as you identify your existing detection rules.

- Make sure to select use cases that justify rule migration, considering business priority and efficiency.
- Check that you [understand Microsoft Sentinel rule types](threat-detection).
- Check that you understand the rule terminology.
- Review any rules that haven't triggered any alerts in the past six to 12 months, and determine whether they're still relevant.
- Eliminate low-level threats or alerts that you routinely ignore.
- Use existing functionality, and check whether Microsoft Sentinel’s [built-in analytics rules](https://github.com/Azure/Azure-Sentinel/tree/master/Detections) might address your current use cases. Because Microsoft Sentinel uses machine learning analytics to produce high-fidelity and actionable incidents, it’s likely that some of your existing detections won’t be required anymore.
- Confirm connected data sources and review your data connection methods. Revisit data collection conversations to ensure data depth and breadth across the use cases you plan to detect.
- Explore community resources such as the [SOC Prime Threat Detection Marketplace](https://my.socprime.com/platform-overview/) to check whether your rules are available.
- Consider whether an online query converter such as Uncoder.io might work for your rules.
- If rules aren’t available or can’t be converted, they need to be created manually, using a KQL query. Review the rules mapping to create new queries.

Learn more about [best practices for migrating detection rules](https://techcommunity.microsoft.com/t5/microsoft-sentinel-blog/best-practices-for-migrating-detection-rules-from-arcsight/ba-p/2216417).

**To migrate your analytics rules to Microsoft Sentinel**:

1. Verify that you have a testing system in place for each rule you want to migrate.

    1. **Prepare a validation process** for your migrated rules, including full test scenarios and scripts.
    2. **Ensure that your team has useful r

### 4.13 Create custom log tables in the workspace to store ingested data

**Skill group:** Implement activity and event collection in Microsoft Sentinel

**Microsoft Docs Search query:** Microsoft Learn Create custom log tables in the workspace to store ingested data Implement activity and event collection in Microsoft Sentinel

**Verified source:** Implement Activity and Event Collection in Microsoft Sentinel - Training — https://learn.microsoft.com/en-us/training/paths/implement-activity-event-collection-sentinel/

**Search evidence:**

![](https://learn.microsoft.com/en-us/training/achievements/generic-trophy.svg)

# Implement activity and event collection in Microsoft Sentinel

- Learning Path
- 8 Modules

## At a glance

- Level 

[Intermediate](https://learn.microsoft.com/en-us/training/browse/?levels=intermediate&amp;resource_type=learning%20path)
- Skill 

&nbsp;
- Product 

[Microsoft Sentinel](https://learn.microsoft.com/en-us/training/browse/?products=microsoft-sentinel&amp;resource_type=learning%20path)[Microsoft Defender XDR](https://learn.microsoft.com/en-us/training/browse/?products=defender-xdr&amp;resource_type=learning%20path)[Azure Log Analytics](https://learn.microsoft.com/en-us/training/browse/?products=azure-log-analytics&amp;resource_type=learning%20path)[Azure Monitor](https://learn.microsoft.com/en-us/training/browse/?products=azure-monitor&amp;resource_type=learning%20path)
- Role 

[Security Engineer](https://learn.microsoft.com/en-us/training/browse/?roles=security-engineer&amp;resource_type=learning%20path)
- Subject 

[Security](https://learn.microsoft.com/en-us/tra
[… page excerpt shortened …]

**Fetched page evidence:**

![](/en-us/training/achievements/generic-trophy.svg)

# Implement activity and event collection in Microsoft Sentinel

- Learning Path
- 8 Modules

## At a glance

- Level 

[Intermediate](/en-us/training/browse/?levels=intermediate&amp;resource_type=learning%20path)
- Skill 

&nbsp;
- Product 

[Microsoft Sentinel](/en-us/training/browse/?products=microsoft-sentinel&amp;resource_type=learning%20path)[Microsoft Defender XDR](/en-us/training/browse/?products=defender-xdr&amp;resource_type=learning%20path)[Azure Log Analytics](/en-us/training/browse/?products=azure-log-analytics&amp;resource_type=learning%20path)[Azure Monitor](/en-us/training/browse/?products=azure-monitor&amp;resource_type=learning%20path)
- Role 

[Security Engineer](/en-us/training/browse/?roles=security-engineer&amp;resource_type=learning%20path)
- Subject 

[Security](/en-us/training/browse/?subjects=security&amp;resource_type=learning%20path)[Cloud security](/en-us/training/browse/?subjects=cloud-security&amp;resource_type=learning%20path)

Build a complete event collection and response architecture in Microsoft Sentinel. In this learning path, you set up and secure a Microsoft Sentinel workspace, deploy Content Hub solutions, and connect Azure resource data. Then you collect Linux and Windows security events with data collection rules, and implement automated response workflows with Logic Apps playbooks. The final stage is to manage data retention and audit log access to meet compliance requirements.

## Prerequisites

- Working knowledge of Azure resource deployment and Azure role-based access control (RBAC)
- Familiarity with Log Analytics workspaces and basic Kusto Query Language (KQL) queries
- Understanding of Windows Server administration and Windows event logs
- Familiarity with networking fundamentals including TCP/UDP and the syslog protocol
- Foundational understanding of security operations concepts including Security Information and Event Management (SIEM), incidents, and alerting

**Achievement Code**

Would you like to request an achievement code?

## Modules in this learning path

[![](/en-us/training/achievements/create-and-manage-azure-sentinel-workspaces.svg)](../../modules/create-manage-azure-sentinel-workspaces/)

![](/en-us/training/achievements/create-and-manage-azure-sentinel-workspaces.svg)

[Create and manage Microso
[… page excerpt shortened …]



**Additional MCP search:** Azure Monitor custom logs table logs ingestion API data collection rule

**Additional fetched source:** Logs Ingestion API in Azure Monitor — https://learn.microsoft.com/en-us/azure/azure-monitor/logs/logs-ingestion-api-overview

**Search evidence:**

# Logs Ingestion API in Azure Monitor
## Data collection rule
When you [create a custom table](https://learn.microsoft.com/azure/azure-monitor/logs/create-custom-table#create-a-custom-table) in a Log Analytics workspace using the Azure portal, a DCR that can be used with the Logs ingestion API is created for you. If you're sending data to a table that already exists, create the DCR by using the methods in [Create and edit data collection rules (DCRs) in Azure Monitor](https://learn.microsoft.com/azure/azure-monitor/data-collection/data-collection-rule-create-edit).
Note
The following JSON example is the request body for the [`Data Collection Rules - Create`](https://learn.microsoft.com/azure/azure-monitor/fundamentals/azure-monitor-rest-api-index#op-monitor-data-collection-rules) REST API operation, not an ARM deployment template.
1. The destination table must already exist, and its schema must match the transformation output.
2. Use the same region for the DCR, Log Analytics workspace, and DCE if you use one.
3. When adapting the example to an existing DCR, retain the stream declarations, destinations, data flows, identity, and other configuration that you still need. A create-or-update request isn't a partial property update.

**Fetched page evidence:**

# Logs Ingestion API in Azure Monitor

The Logs Ingestion API in Azure Monitor lets you send data to a Log Analytics workspace by using either a REST API call or client libraries. Use the API to send data to supported Azure tables or to [custom tables that you create](create-custom-table#create-a-custom-table). The API lets you [extend the schema of Azure tables with custom columns](create-custom-table#add-or-delete-a-custom-column) to accept more data.

Important

Starting March 1, 2026, the [Logs Ingestion API](../fundamentals/azure-monitor-network-access#logs-ingestion-api-endpoints) will enforce TLS 1.2 or higher connections. For more information, see [Secure Logs data in transit](../fundamentals/best-practices-security#secure-logs-data-in-transit).

## Basic operation

Send data to the Logs Ingestion API from any application that can make a REST API call. This application might be a custom application that you create, or an application or agent that already understands how to send data to the API. The application specifies a [data collection rule (DCR)](../data-collection/data-collection-rule-overview) that includes the target table and workspace, and it authenticates as an identity that has access to the specified DCR. It sends the data to an endpoint specified by the DCR, or to a [data collection endpoint (DCE)](../data-collection/data-collection-endpoint-overview) if you're using private link.

Your application must format the data it sends to the API in JSON and match the structure expected by the DCR. The data doesn't need to match the structure of the target table because the DCR can include a [transformation](../data-collection/data-collection-transformations) to convert the data to match the table's structure. Modify the target table and workspace by modifying the DCR, without changing the API call or source data.

By default, the transformation can use only properties declared in the DCR's input stream. By using [schemaless ingestion (preview)](../data-collection/data-collection-transformations#schemaless-ingestion-preview), you can also capture undeclared top-level properties in a declared `dynamic` overflow column. The destination schema remains explicit; capture doesn't automatically create table columns.

[![Diagram that shows an overview of logs ingestion API.](media/logs-ingestion-api-overview/overview-log-ingestion-api.png)](media/logs-ingestion-api-overview/overview-log-ingestion-api.png#lightbox)

## Configuration


### 4.14 Implement automation rules and playbooks in Microsoft Sentinel

**Skill group:** Implement activity and event collection in Microsoft Sentinel

**Microsoft Docs Search query:** Microsoft Learn Implement automation rules and playbooks in Microsoft Sentinel Implement activity and event collection in Microsoft Sentinel

**Verified source:** Implement Activity and Event Collection in Microsoft Sentinel - Training — https://learn.microsoft.com/en-us/training/paths/implement-activity-event-collection-sentinel/

**Search evidence:**

![](https://learn.microsoft.com/en-us/training/achievements/generic-trophy.svg)

# Implement activity and event collection in Microsoft Sentinel

- Learning Path
- 8 Modules

## At a glance

- Level 

[Intermediate](https://learn.microsoft.com/en-us/training/browse/?levels=intermediate&amp;resource_type=learning%20path)
- Skill 

&nbsp;
- Product 

[Microsoft Sentinel](https://learn.microsoft.com/en-us/training/browse/?products=microsoft-sentinel&amp;resource_type=learning%20path)[Microsoft Defender XDR](https://learn.microsoft.com/en-us/training/browse/?products=defender-xdr&amp;resource_type=learning%20path)[Azure Log Analytics](https://learn.microsoft.com/en-us/training/browse/?products=azure-log-analytics&amp;resource_type=learning%20path)[Azure Monitor](https://learn.microsoft.com/en-us/training/browse/?products=azure-monitor&amp;resource_type=learning%20path)
- Role 

[Security Engineer](https://learn.microsoft.com/en-us/training/browse/?roles=security-engineer&amp;resource_type=learning%20path)
- Subject 

[Security](https://learn.microsoft.com/en-us/tra
[… page excerpt shortened …]

**Fetched page evidence:**

![](/en-us/training/achievements/generic-trophy.svg)

# Implement activity and event collection in Microsoft Sentinel

- Learning Path
- 8 Modules

## At a glance

- Level 

[Intermediate](/en-us/training/browse/?levels=intermediate&amp;resource_type=learning%20path)
- Skill 

&nbsp;
- Product 

[Microsoft Sentinel](/en-us/training/browse/?products=microsoft-sentinel&amp;resource_type=learning%20path)[Microsoft Defender XDR](/en-us/training/browse/?products=defender-xdr&amp;resource_type=learning%20path)[Azure Log Analytics](/en-us/training/browse/?products=azure-log-analytics&amp;resource_type=learning%20path)[Azure Monitor](/en-us/training/browse/?products=azure-monitor&amp;resource_type=learning%20path)
- Role 

[Security Engineer](/en-us/training/browse/?roles=security-engineer&amp;resource_type=learning%20path)
- Subject 

[Security](/en-us/training/browse/?subjects=security&amp;resource_type=learning%20path)[Cloud security](/en-us/training/browse/?subjects=cloud-security&amp;resource_type=learning%20path)

Build a complete event collection and response architecture in Microsoft Sentinel. In this learning path, you set up and secure a Microsoft Sentinel workspace, deploy Content Hub solutions, and connect Azure resource data. Then you collect Linux and Windows security events with data collection rules, and implement automated response workflows with Logic Apps playbooks. The final stage is to manage data retention and audit log access to meet compliance requirements.

## Prerequisites

- Working knowledge of Azure resource deployment and Azure role-based access control (RBAC)
- Familiarity with Log Analytics workspaces and basic Kusto Query Language (KQL) queries
- Understanding of Windows Server administration and Windows event logs
- Familiarity with networking fundamentals including TCP/UDP and the syslog protocol
- Foundational understanding of security operations concepts including Security Information and Event Management (SIEM), incidents, and alerting

**Achievement Code**

Would you like to request an achievement code?

## Modules in this learning path

[![](/en-us/training/achievements/create-and-manage-azure-sentinel-workspaces.svg)](../../modules/create-manage-azure-sentinel-workspaces/)

![](/en-us/training/achievements/create-and-manage-azure-sentinel-workspaces.svg)

[Create and manage Microso
[… page excerpt shortened …]



**Additional MCP search:** Microsoft Sentinel automation rules playbooks Logic Apps incident

**Additional fetched source:** Implement Automation Rules and Playbooks in Microsoft Sentinel - Training — https://learn.microsoft.com/en-us/training/modules/implement-automation-rules-playbooks-sentinel/

**Search evidence:**

![](https://learn.microsoft.com/en-us/training/achievements/generic-badge.svg)

# Implement automation rules and playbooks in Microsoft Sentinel

- Module
- 7 Units

 Intermediate 

 Security Engineer 

 Microsoft Sentinel 

 Microsoft Defender XDR 

 Azure Logic Apps 

Automate incident management in Microsoft Sentinel using automation rules and Logic Apps playbooks. Create automation rules to triage and route incidents, activate a prebuilt response playbook from Content Hub, and author a custom playbook. The process implements an automated notification and response workflow.

## Learning objectives

After completing this module, you'll be able to:

- Explain the difference between automation rules and playbooks in Microsoft Sentinel
- Create automation rules to automate incident management tasks
- Configure and activate a prebuilt playbook from the Microsoft Sentinel Content Hub
- Author a custom Logic Apps playbook and connect it to an automation rule

## Prerequisites

- Experience setting up a Microsoft Sentinel workspace and connecting data sources
- Familiarity with Microsoft Sentinel incidents and analytics rules
- Basic understanding of Azure Logic Apps concepts

- [Introduction](https://learn.microsoft.com/training/modules/implement-automation-rules-playbooks-sentinel/1-introduction)
- [Understand Microsoft Sentinel automation options](https://learn.microsoft.com/training/modules/implement-automation-rules-playbooks-sentinel/2-understand-automation-options)
- [Create automation rules in Microsoft Sentinel](https://learn.microsof

**Fetched page evidence:**

![](/en-us/training/achievements/generic-badge.svg)

# Implement automation rules and playbooks in Microsoft Sentinel

- Module
- 7 Units

 Intermediate 

 Security Engineer 

 Microsoft Sentinel 

 Microsoft Defender XDR 

 Azure Logic Apps 

Automate incident management in Microsoft Sentinel using automation rules and Logic Apps playbooks. Create automation rules to triage and route incidents, activate a prebuilt response playbook from Content Hub, and author a custom playbook. The process implements an automated notification and response workflow.

## Learning objectives

After completing this module, you'll be able to:

- Explain the difference between automation rules and playbooks in Microsoft Sentinel
- Create automation rules to automate incident management tasks
- Configure and activate a prebuilt playbook from the Microsoft Sentinel Content Hub
- Author a custom Logic Apps playbook and connect it to an automation rule

## Prerequisites

- Experience setting up a Microsoft Sentinel workspace and connecting data sources
- Familiarity with Microsoft Sentinel incidents and analytics rules
- Basic understanding of Azure Logic Apps concepts

- [Introduction](1-introduction)
- [Understand Microsoft Sentinel automation options](2-understand-automation-options)
- [Create automation rules in Microsoft Sentinel](3-create-automation-rules)
- [Configure and activate a Content Hub playbook](4-configure-content-hub-playbook)
- [Author a custom playbook with Azure Logic Apps](5-author-custom-playbook)
- [Knowledge check](6-knowledge-check)
- [Summary](7-summary)

Take the module assessment

 Module Assessment Results

Assess your understanding of this module. Sign in and answer all questions correctly to earn a pass designation on your profile.

Start

### 4.15 Implement data retention in Microsoft Sentinel data stores

**Skill group:** Implement activity and event collection in Microsoft Sentinel

**Microsoft Docs Search query:** Microsoft Learn Implement data retention in Microsoft Sentinel data stores Implement activity and event collection in Microsoft Sentinel

**Verified source:** Implement Activity and Event Collection in Microsoft Sentinel - Training — https://learn.microsoft.com/en-us/training/paths/implement-activity-event-collection-sentinel/

**Search evidence:**

![](https://learn.microsoft.com/en-us/training/achievements/generic-trophy.svg)

# Implement activity and event collection in Microsoft Sentinel

- Learning Path
- 8 Modules

## At a glance

- Level 

[Intermediate](https://learn.microsoft.com/en-us/training/browse/?levels=intermediate&amp;resource_type=learning%20path)
- Skill 

&nbsp;
- Product 

[Microsoft Sentinel](https://learn.microsoft.com/en-us/training/browse/?products=microsoft-sentinel&amp;resource_type=learning%20path)[Microsoft Defender XDR](https://learn.microsoft.com/en-us/training/browse/?products=defender-xdr&amp;resource_type=learning%20path)[Azure Log Analytics](https://learn.microsoft.com/en-us/training/browse/?products=azure-log-analytics&amp;resource_type=learning%20path)[Azure Monitor](https://learn.microsoft.com/en-us/training/browse/?products=azure-monitor&amp;resource_type=learning%20path)
- Role 

[Security Engineer](https://learn.microsoft.com/en-us/training/browse/?roles=security-engineer&amp;resource_type=learning%20path)
- Subject 

[Security](https://learn.microsoft.com/en-us/tra
[… page excerpt shortened …]

**Fetched page evidence:**

![](/en-us/training/achievements/generic-trophy.svg)

# Implement activity and event collection in Microsoft Sentinel

- Learning Path
- 8 Modules

## At a glance

- Level 

[Intermediate](/en-us/training/browse/?levels=intermediate&amp;resource_type=learning%20path)
- Skill 

&nbsp;
- Product 

[Microsoft Sentinel](/en-us/training/browse/?products=microsoft-sentinel&amp;resource_type=learning%20path)[Microsoft Defender XDR](/en-us/training/browse/?products=defender-xdr&amp;resource_type=learning%20path)[Azure Log Analytics](/en-us/training/browse/?products=azure-log-analytics&amp;resource_type=learning%20path)[Azure Monitor](/en-us/training/browse/?products=azure-monitor&amp;resource_type=learning%20path)
- Role 

[Security Engineer](/en-us/training/browse/?roles=security-engineer&amp;resource_type=learning%20path)
- Subject 

[Security](/en-us/training/browse/?subjects=security&amp;resource_type=learning%20path)[Cloud security](/en-us/training/browse/?subjects=cloud-security&amp;resource_type=learning%20path)

Build a complete event collection and response architecture in Microsoft Sentinel. In this learning path, you set up and secure a Microsoft Sentinel workspace, deploy Content Hub solutions, and connect Azure resource data. Then you collect Linux and Windows security events with data collection rules, and implement automated response workflows with Logic Apps playbooks. The final stage is to manage data retention and audit log access to meet compliance requirements.

## Prerequisites

- Working knowledge of Azure resource deployment and Azure role-based access control (RBAC)
- Familiarity with Log Analytics workspaces and basic Kusto Query Language (KQL) queries
- Understanding of Windows Server administration and Windows event logs
- Familiarity with networking fundamentals including TCP/UDP and the syslog protocol
- Foundational understanding of security operations concepts including Security Information and Event Management (SIEM), incidents, and alerting

**Achievement Code**

Would you like to request an achievement code?

## Modules in this learning path

[![](/en-us/training/achievements/create-and-manage-azure-sentinel-workspaces.svg)](../../modules/create-manage-azure-sentinel-workspaces/)

![](/en-us/training/achievements/create-and-manage-azure-sentinel-workspaces.svg)

[Create and manage Microso
[… page excerpt shortened …]



**Additional MCP search:** Microsoft Sentinel data retention workspace table

**Additional fetched source:** Manage tables, tiers, and retention in Sentinel — https://learn.microsoft.com/en-us/azure/sentinel/manage-table-tiers-retention

**Search evidence:**

# Manage tables, tiers, and retention in Sentinel
## Manage table settings
To configure table retention and tier settings in the Microsoft Defender portal, follow these steps:
1. Select **Microsoft Sentinel** > **Configuration** > **Tables** from the left navigation pane.
 The **Tables** page lists all the tables you can manage in the Microsoft Defender portal and each table's current settings.
 [![Screenshot that shows the Tables screen in the Defender portal.](https://learn.microsoft.com/azure/sentinel/media/manage-data-overview/view-table-properties-microsoft-defender-portal.png)](media/manage-data-overview/view-table-properties-microsoft-defender-portal.png#lightbox)
 The workspace column shows the Microsoft Sentinel workspace where a Microsoft Sentinel or custom table is stored.
2. To manage Microsoft Sentinel and custom tables in a different Microsoft Sentinel workspace, select the workspace name at the top left corner of the screen to switch between workspaces.
3. Select a table on the **Tables** screen.
 Selecting a table opens the table details side panel with more information about the table, including data sources, table description, tier, and retention details.
 [![Screenshot that shows the table details side panel for the CommonSecurityLog table, including data sources, on the Table Management screen in the Defender portal.](https://learn.microsoft.com/azure/sentinel/media/manage-data-overview/table-management-microsoft-defender-portal.png)](media/manage-data-overview/table-management-microsoft-defender-portal.png#lightbox)
4. Select **Manage table**.
 The **Ma

**Fetched page evidence:**

# Manage tables, tiers, and retention in Sentinel

The Microsoft Defender portal provides a centralized experience for configuring table-level data retention and tier settings across Microsoft Sentinel and Microsoft Defender XDR. You can view and manage retention settings, switch between Analytics and Data Lake tiers, and optimize storage based on operational and cost requirements.

For an overview of the **Data & connectors** experience, see [Manage data in Microsoft Sentinel and Defender](manage-data-overview).

Note

If you use Integrated Security Operations Center (ISOC), see [Manage tables, tiers, and retention in ISOC](manage-table-tiers-retention-isoc). Review [Data ingestion and billing for ISOC in Microsoft Defender](/en-us/defender-xdr/integrated-security-operations-data-billing-retention) for eligibility and included retention before changing table settings. The general retention ranges in this article don't establish which settings are supported for an individual ISOC XDR table. The XDR retention thresholds and cost examples describe the existing Microsoft Sentinel XDR ingestion experience, not the ISOC retention benefit.

## Prerequisites

- To use data lake retention, your workspace must be in a [supported region](geographical-availability-data-residency#supported-regions).
- To manage Defender XDR hunting tables, you need to onboard to Microsoft Sentinel in the Defender portal. For more information, see [Connect Microsoft Sentinel to the Microsoft Defender portal](/en-us/azure/sentinel/microsoft-sentinel-onboard).
- To use Table insights, you need read access to the Tables page in your workspace. Table insights requires the same permissions as viewing table settings. For more information, see [Table insights permissions](manage-data-overview#table-insights-permissions).

## Permissions required

Microsoft Sentinel workspace permissions let you view or manage tables in specific Microsoft Sentinel workspaces, while unified role-based access control (RBAC) permissions apply to all Microsoft Sentinel workspaces in the Defender portal.

### Permissions to manage table settings

The following table lists the permissions required to view or configure table settings.

| Action | Unified RBAC in the Defender portal | Microsoft Sentinel workspace permissions |
| --- | --- | --- |
| View table settings | `Security data basics (read)` permissions under the `Security operations` permissions group | `Microsoft.OperationalInsights

### 4.16 Query Microsoft Purview Audit in Defender XDR

**Skill group:** Implement activity and event collection in Microsoft Sentinel

**Microsoft Docs Search query:** Microsoft Learn Query Microsoft Purview Audit in Defender XDR Implement activity and event collection in Microsoft Sentinel

**Verified source:** Implement Activity and Event Collection in Microsoft Sentinel - Training — https://learn.microsoft.com/en-us/training/paths/implement-activity-event-collection-sentinel/

**Search evidence:**

![](https://learn.microsoft.com/en-us/training/achievements/generic-trophy.svg)

# Implement activity and event collection in Microsoft Sentinel

- Learning Path
- 8 Modules

## At a glance

- Level 

[Intermediate](https://learn.microsoft.com/en-us/training/browse/?levels=intermediate&amp;resource_type=learning%20path)
- Skill 

&nbsp;
- Product 

[Microsoft Sentinel](https://learn.microsoft.com/en-us/training/browse/?products=microsoft-sentinel&amp;resource_type=learning%20path)[Microsoft Defender XDR](https://learn.microsoft.com/en-us/training/browse/?products=defender-xdr&amp;resource_type=learning%20path)[Azure Log Analytics](https://learn.microsoft.com/en-us/training/browse/?products=azure-log-analytics&amp;resource_type=learning%20path)[Azure Monitor](https://learn.microsoft.com/en-us/training/browse/?products=azure-monitor&amp;resource_type=learning%20path)
- Role 

[Security Engineer](https://learn.microsoft.com/en-us/training/browse/?roles=security-engineer&amp;resource_type=learning%20path)
- Subject 

[Security](https://learn.microsoft.com/en-us/tra
[… page excerpt shortened …]

**Fetched page evidence:**

![](/en-us/training/achievements/generic-trophy.svg)

# Implement activity and event collection in Microsoft Sentinel

- Learning Path
- 8 Modules

## At a glance

- Level 

[Intermediate](/en-us/training/browse/?levels=intermediate&amp;resource_type=learning%20path)
- Skill 

&nbsp;
- Product 

[Microsoft Sentinel](/en-us/training/browse/?products=microsoft-sentinel&amp;resource_type=learning%20path)[Microsoft Defender XDR](/en-us/training/browse/?products=defender-xdr&amp;resource_type=learning%20path)[Azure Log Analytics](/en-us/training/browse/?products=azure-log-analytics&amp;resource_type=learning%20path)[Azure Monitor](/en-us/training/browse/?products=azure-monitor&amp;resource_type=learning%20path)
- Role 

[Security Engineer](/en-us/training/browse/?roles=security-engineer&amp;resource_type=learning%20path)
- Subject 

[Security](/en-us/training/browse/?subjects=security&amp;resource_type=learning%20path)[Cloud security](/en-us/training/browse/?subjects=cloud-security&amp;resource_type=learning%20path)

Build a complete event collection and response architecture in Microsoft Sentinel. In this learning path, you set up and secure a Microsoft Sentinel workspace, deploy Content Hub solutions, and connect Azure resource data. Then you collect Linux and Windows security events with data collection rules, and implement automated response workflows with Logic Apps playbooks. The final stage is to manage data retention and audit log access to meet compliance requirements.

## Prerequisites

- Working knowledge of Azure resource deployment and Azure role-based access control (RBAC)
- Familiarity with Log Analytics workspaces and basic Kusto Query Language (KQL) queries
- Understanding of Windows Server administration and Windows event logs
- Familiarity with networking fundamentals including TCP/UDP and the syslog protocol
- Foundational understanding of security operations concepts including Security Information and Event Management (SIEM), incidents, and alerting

**Achievement Code**

Would you like to request an achievement code?

## Modules in this learning path

[![](/en-us/training/achievements/create-and-manage-azure-sentinel-workspaces.svg)](../../modules/create-manage-azure-sentinel-workspaces/)

![](/en-us/training/achievements/create-and-manage-azure-sentinel-workspaces.svg)

[Create and manage Microso
[… page excerpt shortened …]



**Additional MCP search:** Microsoft Purview Audit Defender XDR advanced hunting audit logs

**Additional fetched source:** Investigate data loss prevention alerts with Microsoft Defender XDR — https://learn.microsoft.com/en-us/defender-xdr/dlp-investigate-alerts-defender

**Search evidence:**

# Investigate data loss prevention alerts with Microsoft Defender XDR
## Investigate DLP alerts in the Microsoft Defender portal
The **CloudAppEvents** table contains all audit logs across all locations like SharePoint, OneDrive, Exchange and Devices.
#### Before you begin
If you're new to Microsoft Defender advanced hunting, review [Get started with advanced hunting](https://learn.microsoft.com/defender-xdr/advanced-hunting-overview).
Before you can use advanced hunting you must have [access to the **CloudAppEvents** table](https://learn.microsoft.com/en-us/defender-cloud-apps/protect-office-365#connect-microsoft-365-to-microsoft-defender-for-cloud-apps) that contains Microsoft Purview DLP audit data.
#### Use built-in advanced hunting queries for DLP investigations
Important
This feature is in preview. Preview features aren't meant for production use and may have restricted functionality. These features are available before an official release so that customers can get early access and provide feedback.
The Defender portal offers multiple built-in queries you can use to help with your DLP alert investigation.
1. Go to the Microsoft Defender portal, and select **Incidents & alerts** in the left hand navigation menu to open the incidents page. Select **Incidents**.
2. Select **Filters** on the top right, and choose **Service Source : Data Loss Prevention** to view all incidents with DLP alerts.
3. Open a DLP incident.
4. Select on an alert to view its associated events.
5. Select an event.
6. In the event details pane, select the **Go Hunt**control.
6.1. Defender shows you 

**Fetched page evidence:**

# Investigate data loss prevention alerts with Microsoft Defender XDR

Note

A built-in alert tuning rule for DLP signals took effect in early October 2026. In Microsoft Defender XDR, the rule sets these signals as behaviors instead of alerts, so they don't generate alerts or appear in the incident queue. The signals remain available for advanced hunting in the [`BehaviorInfo`](advanced-hunting-behaviorinfo-table) and [`BehaviorEntities`](advanced-hunting-behaviorentities-table) tables. To continue seeing DLP signals as alerts in Microsoft Defender XDR, disable the rule in **Settings** &gt; **Microsoft Defender XDR** &gt; **Alert tuning**. For more information, see [Built-in alert tuning rules](alert-tuning#built-in-alert-tuning-rules).

When the built-in DLP alert tuning rule is disabled, you can manage and respond to Microsoft Purview Data Loss Prevention (DLP) alerts and incidents in the Microsoft Defender portal. Open **Incidents & alerts** &gt; **Incidents** on the quick launch of the [Microsoft Defender portal](https://go.microsoft.com/fwlink/p/?linkid=2077139). From this page, you can:

- View all your DLP alerts grouped under incidents in the Microsoft Defender XDR incident queue.
- View DLP alerts correlated with other DLP alerts, or with alerts from other solutions (Defender for Endpoint, Defender for Office 365, Microsoft Sentinel, and so on), under a single incident.
- Hunt for security threats, using queries combining compliance logs with security logs, under Advanced Hunting.
- Take remediation actions in-place on users, files, and devices.
- Associate custom tags to DLP incidents and filter by them.
- Filter the unified incident queue by DLP policy name, tag, date, service source, incident status, and user.

## Prerequisites

Review the following licensing, role, and setup requirements before investigating DLP alerts.

### Licensing requirements

To investigate Microsoft Purview Data Loss Prevention incidents in the Microsoft Defender portal, you need a license from one of the following subscriptions:

- Microsoft Office 365 E5/A5
- Microsoft 365 E5/A5
- Microsoft 365 E5/A5 Compliance
- Microsoft 365 E5/A5 Information Protection and Governance

### Roles

It's best practice to only grant minimal permissions to alerts in the Microsoft Defender portal. You can create a custom role with these roles and assign it to the users who need to investigate DLP alerts.

| Permission | Defender Alert Access |
| --- | --- 


**Additional fetched source:** Search the audit log in Microsoft Defender XDR — https://learn.microsoft.com/en-us/defender-xdr/microsoft-xdr-auditing

**Fetched page evidence:**

# Search the audit log for events in Microsoft Defender XDR

The audit log helps you investigate specific activities across Microsoft 365 services. In the Microsoft Defender portal, Microsoft Defender XDR and Microsoft Defender for Endpoint activities are audited.

Some of the audited activities include:

- Changes to data retention settings
- Changes to advanced features
- Creation of indicators of compromise
- Isolation of devices
- Add\edit\deletion of security roles
- Create\edit custom detection rules
- Assign user to an incidents

For a complete list of Microsoft Defender activities that are audited, see Microsoft Defender activities and Microsoft Defender for Endpoint activities.

Auditing is automatically turned on for Microsoft Defender. Features that are audited are logged in the audit log automatically. Auditing can also collect audit logs from GCC environments.

## Prerequisites

To access the audit log, you need to have the **View-Only Audit Logs** or **Audit Logs** role in Exchange Online. By default, those roles are assigned to the Compliance Management and Organization Management role groups.

Note

Global administrators in Office 365 and Microsoft 365 are automatically added as members of the Organization Management role group in Exchange Online.

Microsoft Defender uses the [Microsoft Purview auditing solution](/en-us/purview/audit-solutions-overview). Before you can look at the audit data in the Microsoft Defender portal, you need to turn on auditing in the Microsoft Purview portal. For more information, see [Turn auditing on or off](/en-us/purview/audit-log-enable-disable).

Important

Global Administrator is a highly privileged role that should be limited to scenarios when you can't use an existing role. Microsoft recommends that you use roles with the fewest permissions. Using accounts with lower permissions helps improve security for your organization.

## Search the audit log

You can search the audit log from the Microsoft Defender portal or the Microsoft Purview compliance portal. For detailed compliance portal instructions, see [Search the audit log in the compliance portal](/en-us/purview/audit-new-search). Audit log record retention is based on Microsoft Purview retention policies. For more information, see [Manage audit log retention policies](/en-us/purview/audit-log-retention-policies).

Follow these steps to search the audit log:

1. Go to the [Microsoft Defender portal's Audit page](https://security.microsoft.com/auditlogsearch). You can also open the [Purview compliance portal](https://purview.microsoft.com) and select **Audit**.

    [![Screenshot of the unified audit log page in Microsoft Defender XDR ](media/microsoft-xdr-auditing/unified-audit-log-xdr.png)](media/microsoft-xdr-auditing/unified-audit-log-xdr.png#lightbox)
2. On the **New Search** page, filter the activities, dates, and users you want to audit.
3. Select **Search**

    [![Screenshot of the unified audit log search options in Microsoft Defender XDR ](media/microsoft-xdr-auditing/unified-audit-search.png)](media/microsoft-xdr-auditing/unified-audit-search.png#lightbox)
4. Export your results to Excel for further analysis.

For step-by-step instructions, see [Search the audit log in the compliance portal](/en-us/purview/audit-new-search).

How long audit log records are kept depends on your Microsoft Purview retention policies. To learn more, see [Manage audit log retention policies](/en

### 4.17 Configure workspaces for Security Copilot

**Skill group:** Implement Microsoft Security Copilot

**Microsoft Docs Search query:** Microsoft Learn Configure workspaces for Security Copilot Implement Microsoft Security Copilot

**Verified source:** Configure workspaces for Microsoft Security Copilot - Training — https://learn.microsoft.com/en-us/training/modules/configure-security-copilot-workspaces/

**Search evidence:**

![](https://learn.microsoft.com/en-us/learn/achievements/generic-badge.svg)

# Configure workspaces for Microsoft Security Copilot

- Module
- 8 Units

 Intermediate 

 Security Engineer 

 Microsoft Security Copilot 

In this module, you plan and configure Security Copilot workspaces for enterprise segmentation. You learn how to set capacity with Security Compute Units (SCUs), select data storage locations for compliance. Then you assign workspace roles, configure workspace-level plugins and owner settings, assign workspaces for integrated Microsoft Security Copilot agents, and monitor capacity usage.

## Learning objectives

By the end of this module, you're able to:

- Plan a workspace deployment by evaluating capacity, data residency, and role requirements
- Create a Security Copilot workspace with appropriate SCUs, geo selection, and data sharing settings
- Assign and manage roles and permissions within a workspace
- Configure workspace-level owner settings and plugins
- Assign workspaces for integrated Microsoft Security Copilot agents
- Monitor and adju
[… page excerpt shortened …]

**Fetched page evidence:**

![](/en-us/learn/achievements/generic-badge.svg)

# Configure workspaces for Microsoft Security Copilot

- Module
- 8 Units

 Intermediate 

 Security Engineer 

 Microsoft Security Copilot 

In this module, you plan and configure Security Copilot workspaces for enterprise segmentation. You learn how to set capacity with Security Compute Units (SCUs), select data storage locations for compliance. Then you assign workspace roles, configure workspace-level plugins and owner settings, assign workspaces for integrated Microsoft Security Copilot agents, and monitor capacity usage.

## Learning objectives

By the end of this module, you're able to:

- Plan a workspace deployment by evaluating capacity, data residency, and role requirements
- Create a Security Copilot workspace with appropriate SCUs, geo selection, and data sharing settings
- Assign and manage roles and permissions within a workspace
- Configure workspace-level owner settings and plugins
- Assign workspaces for integrated Microsoft Security Copilot agents
- Monitor and adjust workspace capacity usage

## Prerequisites

- Familiarity with Microsoft Security Copilot concepts and features
- Understanding of Azure RBAC and Azure subscription management
- Knowledge of Microsoft Entra role-based access control
- Completion of [Describe the core features of Microsoft Security Copilot](/en-us/training/modules/security-copilot-describe-core-features/) is recommended

- [Introduction](1-introduction)
- [Plan a workspace deployment](2-plan-workspace-deployment)
- [Create a Security Copilot workspace](3-create-workspace)
- [Configure workspace access and settings](4-configure-workspace-access-settings)
- [Assign workspaces for integrated agents](5-assign-workspaces-integrated-agents)
- [Monitor and manage workspace capacity](6-monitor-manage-workspace-capacity)
- [Knowledge check](7-knowledge-check)
- [Summary](8-summary)

Take the module assessment

 Module Assessment Results

Assess your understanding of this module. Sign in and answer all questions correctly to earn a pass designation on your profile.

Start



**Additional MCP search:** Microsoft Security Copilot workspaces configure capacity

**Additional fetched source:** Onboarding to Security Copilot for non-Microsoft 365 E5 and E7 customers — https://learn.microsoft.com/en-us/copilot/security/manual-onboarding

**Search evidence:**

# Onboarding to Security Copilot for non-Microsoft 365 E5 and E7 customers
## Minimum requirements
3. Set up a workspace. A workspace is a scoped, tenant-bound environment where users, automations, and agents operate. Enter a workspace name following the workspace naming convention, then select **Continue**. For more information, see [Naming rules and restrictions for Azure resources](https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/resource-name-rules).
 ![Screenshot of Workspace info.](https://learn.microsoft.com/copilot/security/media/workspace-info-fre.png)
4. Set up your security capacity: Select the Azure subscription, associate capacity to a resource group, add a name to the capacity, select the prompt evaluation location, and specify the number of Security Compute Units (SCUs). You can also specify the number of overage units. These units offer the flexibility to have additional security compute units available when the initially provisioned SCUs are depleted during usage spikes.
 [![Screenshot of set-up your security capacity.](https://learn.microsoft.com/copilot/security/media/set-up-capacity.png)](media/set-up-capacity.png#lightbox)
 Note
 The number of SCUs is provisioned on an hourly basis, and the estimated monthly cost is displayed.
 If your selected geo location is too busy, you can also evaluate the prompts anywhere in the world. This can be done by selecting the appropriate option in the capacity creation screen.
5. Select among the data sharing options. Select **Continue**. For more information on data sharing, see [Privacy and da

**Fetched page evidence:**

# Onboarding to Security Copilot for non-Microsoft 365 E5 and E7 customers

Note

The following steps are only applicable for customers who are **NOT** Microsoft 365 E5 and E7 customers.  If you're a Microsoft 365 E5 and E7 included customer and have been notified that you're eligible to use Security Copilot these steps don't apply to you. Microsoft will automatically provision and onboard you, so that you can immediately get started with Security Copilot. For more information, see [Understand how Security Copilot is auto provisioned for Microsoft 365 E5 and E7 customers](auto-provisioning-security-copilot).

If Security Copilot isn't included in your license, you need to provision SCUs.

You can choose from the following options to provision capacity:

- Option 1 (Recommended): Provision capacity within Security Copilot
- Option 2: Provision capacity through Azure

Note

Regardless of the method you choose, you'll need to purchase a minimum of 1 provisioned SCU. You can purchase up to a maximum of 100 SCUs. The recommended number of units to conduct an introductory exploration of Security Copilot is 3 units with overage set to unlimited overage. You can use the usage monitoring dashboard to keep track of usage and adjust capacity based on workload. For more information, see [Manage usage](manage-usage).

## Minimum requirements

- **Azure subscription**: Required to purchase SCUs. [Create your free Azure account](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn).
- **Supported roles**: Anyone with the supported [Microsoft Entra or Microsoft Purview roles](manual-onboarding#microsoft-entra-and-microsoft-purview-roles) can complete onboarding steps. For more information, see [Security Copilot roles](authentication#security-copilot-roles).

### Microsoft Entra and Microsoft Purview roles

The following Microsoft Entra and Microsoft Purview roles automatically inherit **Copilot owner** access, ensuring Security Copilot always has at least two owners.

**Microsoft Entra roles:**

- Billing Administrator
- Entra Compliance Administrator
- Global Administrator
- Intune Administrator
- Security Administrator

For more information on continuity in Microsoft Entra, see [Manage emergency access accounts](/en-us/entra/identity/role-based-access-control/security-emergency-access).

**Microsoft Purview roles:**

- Purview Compliance Administrator
- Purview Data Governance Administrator
- Purview O

### 4.18 Manage permissions and roles in Security Copilot

**Skill group:** Implement Microsoft Security Copilot

**Microsoft Docs Search query:** Microsoft Learn Manage permissions and roles in Security Copilot Implement Microsoft Security Copilot

**Verified source:** Security and access control with Microsoft Security Copilot — https://learn.microsoft.com/en-us/entra/security-copilot/entra-security-access-control

**Search evidence:**

# Security and access control with Microsoft Security Copilot
Microsoft Security Copilot empowers administrators to implement and manage comprehensive security controls in Microsoft Entra using natural language queries. This capability helps you control access to resources, configure authentication methods, manage privileged roles, and assess application risks to strengthen your organization's security posture.
This article describes how to use Microsoft Security Copilot to undertake a security assessment by evaluating role-based access controls, authentication methods, conditional access policies, and device compliance across an organization. Specifically, for the following use cases in the Microsoft Entra admin center;
1. Investigate and manage role assignments
2. Configure authentication methods and policies
3. Analyze conditional access policies
4. Monitor and manage device compliance

**Fetched page evidence:**

# Security and access control with Microsoft Security Copilot

Microsoft Security Copilot empowers administrators to implement and manage comprehensive security controls in Microsoft Entra using natural language queries. This capability helps you control access to resources, configure authentication methods, manage privileged roles, and assess application risks to strengthen your organization's security posture.

This article describes how to use Microsoft Security Copilot to undertake a security assessment by evaluating role-based access controls, authentication methods, conditional access policies, and device compliance across an organization. Specifically, for the following use cases in the Microsoft Entra admin center;

- Investigate and manage role assignments
- Configure authentication methods and policies
- Analyze conditional access policies
- Monitor and manage device compliance

## Prerequisites

- A tenant with Security Copilot enabled. Refer to [Get started with Microsoft Security Copilot](/en-us/copilot/security/get-started-security-copilot#option-2-provision-capacity-in-azure) for more information.
- The following roles and licenses are required for different security and access control use cases:

    | Use case | Role | License | Tenant |
    | --- | --- | --- | --- |
    | **Role management** | [Directory Reader](/en-us/entra/identity/role-based-access-control/permissions-reference#directory-readers) or [Global Reader](/en-us/entra/identity/role-based-access-control/permissions-reference#global-reader) | Any Microsoft Entra ID license | Any tenant |
    | **Device management** | Available to any user | Free Microsoft Entra ID license | Any tenant |
    | **Authentication management** | [Authentication Policy Administrator](/en-us/entra/identity/role-based-access-control/permissions-reference#authentication-policy-administrator) (tenant) or [Privileged Authentication Administrator](/en-us/entra/identity/role-based-access-control/permissions-reference#privileged-authentication-administrator) (user) | Any Microsoft Entra ID license | Any tenant |
    | **Conditional Access** | [Security Administrator](/en-us/entra/identity/role-based-access-control/permissions-reference#security-administrator), [Global Reader](/en-us/entra/identity/role-based-access-control/permissions-reference#global-reader), or [Security Reader](/en-us/e
[… page excerpt shortened …]



**Supplemental fetched source:** Security Copilot authentication and roles — https://learn.microsoft.com/en-us/copilot/security/authentication

**Fetched page evidence:**

# Understand authentication in Microsoft Security Copilot

Copilot uses on-behalf-of authentication to access security-related data through active Microsoft plugins. Specific Security Copilot roles must be assigned in order for a group or individual to access the [Security Copilot platform](https://securitycopilot.microsoft.com/). After you're authenticated to the platform, your Microsoft Entra and Azure Role Based Access Control (RBAC) determines what plugins are available in prompts. Your Security Copilot role controls what other activities you have access to on the platform, such as configuring settings, assigning permissions, and performing tasks.

**Security Copilot RBAC** roles are not Microsoft Entra roles. Security Copilot roles are defined and managed within Copilot and only grant access to Security Copilot features.

**Microsoft Entra RBAC** grants access across the Microsoft portfolio of products including services that contain security data. These roles are managed through the Microsoft Entra admin center. For more information, see [Assign Microsoft Entra roles to users](/en-us/entra/identity/role-based-access-control/manage-roles-portal).

**Azure RBAC** controls access to Azure resources like Security Capacity Units (SCU) in a resource group, or Microsoft Sentinel enabled workspaces. For more information, see [Assign Azure roles](/en-us/azure/role-based-access-control/role-assignments-portal).

## Access Security Copilot platform

After Security Copilot is [onboarded](manual-onboarding) for your organization, configure Security Copilot RBAC to determine users' access to the Security Copilot platform. Then layer your security coverage with conditional access policies. For more information about securing access to the Security Copilot platform beyond RBAC, see [Protect AI with Conditional Access policy](/en-us/entra/identity/conditional-access/policy-all-users-copilot-ai-security).

### Security Copilot roles

Security Copilot introduces two roles that function like access groups but aren't Microsoft Entra ID roles. Instead, they only control access to the capabilities of the Security Copilot platform and provide no access by themselves to security data.

- Security Copilot owner
- Security Copilot contributor

Note

To prevent accidental removal of owners, Security Copilot enforces retention of two owners at all times. These two owners cannot be removed.

### Microsoft Entra, Microsoft Intune, and Microsoft Purview rol

### 4.19 Enable and configure plugins

**Skill group:** Implement Microsoft Security Copilot

**Microsoft Docs Search query:** Microsoft Learn Enable and configure plugins Implement Microsoft Security Copilot

**Verified source:** Use plugins in Microsoft Security Copilot — https://learn.microsoft.com/en-us/copilot/security/use-plugins

**Search evidence:**

# Use plugins in Microsoft Security Copilot
Security Copilot includes many preinstalled plugins for Microsoft security services and other commonly used services and websites. Additionally, depending on how your administrator has configured plugins, you might be able to to add, delete, update, and manage both preinstalled and custom plugins.
Note
Microsoft processes and stores data from these plugins according to our [Privacy and Data](https://learn.microsoft.com/copilot/security/privacy-data-security) policies.
Watch the following video to learn more about plugins:
## Control plugins
To personalize the way Security Copilot interacts with you, there are two ways to configure the plugins on your list:
1. Turn any plugin on or off
2. Apply filters
3. Personalize plugin settings
### Enable or disable plugins
Copilot uses on-behalf-of authentication to access security-related data through active Microsoft plugins. If a plugin requires its own authentication setup though, the plugin determines the authentication instead of on-behalf-of. For more information, see [Understand authentication]
[… page excerpt shortened …]

**Fetched page evidence:**

# Use plugins in Microsoft Security Copilot

Security Copilot includes many preinstalled plugins for Microsoft security services and other commonly used services and websites. Additionally, depending on how your administrator has configured plugins, you might be able to to add, delete, update, and manage both preinstalled and custom plugins.

Note

Microsoft processes and stores data from these plugins according to our [Privacy and Data](privacy-data-security) policies.

Watch the following video to learn more about plugins:

## Control plugins

To personalize the way Security Copilot interacts with you, there are two ways to configure the plugins on your list:

- Turn any plugin on or off
- Apply filters
- Personalize plugin settings

### Enable or disable plugins

Copilot uses on-behalf-of authentication to access security-related data through active Microsoft plugins. If a plugin requires its own authentication setup though, the plugin determines the authentication instead of on-behalf-of. For more information, see [Understand authentication](authentication#access-the-capabilities-of-microsoft-plugins).

Plugin sources are separated into these plugin categories:

- **Microsoft**
- **Non-Microsoft**
- **Websites**
- **Custom**

Select which plugins Security Copilot uses as a data source by turning service toggles on or off.

1. Select the **Security Copilot sources** icon.
2. Select the plugin you'd like to use by turning the toggle on or off. Custom plugins you don't have access to won't appear. Preinstalled plugins you don't have access to will indicate they're *Restricted*.

    [![Screenshot that shows Turn on or off toggles for plugins.](media/manage-plugin-toggles-update-small.png)](media/manage-plugin-toggles-update.png#lightbox)

### Apply filters

You can apply filters to improve discoverability and quickly find the plugin that suits your needs. By applying filters, you can narrow down plugins based on **state**, such as active or inactive, and by **category**. You can also apply multiple filters to better refine your search, helping you see the most relevant plugins for your workflow. For example, you can select all active custom plugins.

[![Screenshot plugin filters.](media/plugin-filters.png)](media/plugin-filters.png#lightbox)

### Personalize plugin settings

Personalize Security Copilot plugin exp
[… page excerpt shortened …]


### 4.20 Enable and configure Microsoft agents and Security Store agents

**Skill group:** Implement Microsoft Security Copilot

**Microsoft Docs Search query:** Microsoft Learn Enable and configure Microsoft agents and Security Store agents Implement Microsoft Security Copilot

**Verified source:** Get agents in Microsoft Security Store — https://learn.microsoft.com/en-us/security/store/customers/get-agents-in-security-store

**Search evidence:**

# Get agents in Microsoft Security Store
## Get an agent
1. Go to the [Security Store](https://aka.ms/MicrosoftSecurityStore) portal.
2. Select **Explore agents** from the **Security agents** card in the Security Store portal.
3. Search for agents by typing a search query or filter by Microsoft Security product, publisher, ratings, or other criteria.
4. To view details, select an agent.
5. Review the agent details page to understand what the agent does and what it requires. To start the purchase and deployment flow, select **Get solution**.
6. Select the Azure billing subscription, resource group, and name for the agent purchase information.
7. Select **Next** to view the agent's deployment resource information. If the agent has Microsoft Sentinel data lake resources, you can select the Microsoft Sentinel workspace.
8. Select **Next** to review the order and deployment details. You can view the publisher's **Terms of use** and **Privacy policy**.
9. Select **Place order** to start the purchase and deployment process.
10. Wait for the purchase and deployment process to complete. This
[… page excerpt shortened …]

**Fetched page evidence:**

# Get agents in Microsoft Security Store

Follow these steps to discover and deploy modular agents that automate tasks like triage, remediation, and enrichment across Microsoft Security products.

## Prerequisites

- A Contributor or Owner role on the Azure billing subscription. For more information about required roles, see [Roles and permissions](/en-us/marketplace/roles-permissions).
- A [Security Copilot owner or contributor role](/en-us/copilot/security/authentication) to set up the agent.
- Possibly, a [Microsoft Entra Global Administrator](/en-us/entra/identity/role-based-access-control/permissions-reference) role to grant the agent permissions.

Note

Microsoft recommends that you use roles with the fewest permissions. This strategy helps improve security for your organization. Global Administrator is a highly privileged role that should be limited to emergency scenarios when you can't use an existing role.

## Get an agent

1. Go to the [Security Store](https://aka.ms/MicrosoftSecurityStore) portal.
2. Select **Explore agents** from the **Security agents** card in the Security Store portal.
3. Search for agents by typing a search query or filter by Microsoft Security product, publisher, ratings, or other criteria.
4. To view details, select an agent.
5. Review the agent details page to understand what the agent does and what it requires. To start the purchase and deployment flow, select **Get solution**.
6. Select the Azure billing subscription, resource group, and name for the agent purchase information.
7. Select **Next** to view the agent's deployment resource information. If the agent has Microsoft Sentinel data lake resources, you can select the Microsoft Sentinel workspace.
8. Select **Next** to review the order and deployment details. You can view the publisher's **Terms of use** and **Privacy policy**.
9. Select **Place order** to start the purchase and deployment process.
10. Wait for the purchase and deployment process to complete. This process creates billing resources and resources needed to run the agent, including the agent instance in Copilot, applicable Microsoft Sentinel data lake notebook jobs, and Azure resources. After it completes, select **Open Microsoft Security Copilot** to open Security Copilot and configure the agent.

    Note

    Setting up the agent requires a [Security Copilot owner or cont
[… page excerpt shortened …]
