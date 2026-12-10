# AZ-305 Domain 1 research pack

## Design identity, governance, and monitoring solutions — 25–30%

**Blueprint:** https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-305 (Skills measured as of April 17, 2026).

This objective-mapped pack was prepared using Microsoft Learn MCP search for each product/architecture area and Microsoft Learn MCP fetch for high-value reference pages. Notes are concise paraphrases; citations are the public Learn URLs retrieved and used for the corresponding objective. The official blueprint was fetched directly from Microsoft Learn. No commercial courseware, exam dumps, or third-party study material was used.

## 1.1 Design solutions for logging and monitoring

### 1.1.1 Recommend a logging solution (`obj-1-1-1`)

- **Research note:** A regulated platform needs one place to investigate application, platform, and hybrid resource events. Send the relevant logs to a Log Analytics workspace; use Azure Monitor for collection and analysis.
- **Objective facts:** Log Analytics stores log and trace data queryable with KQL. Metrics and logs use distinct stores and are queried with different tools.

**Sources:**
- [Azure Monitor overview](https://learn.microsoft.com/azure/azure-monitor/overview)
- [Diagnostic settings in Azure Monitor](https://learn.microsoft.com/azure/azure-monitor/essentials/diagnostic-settings)

### 1.1.2 Recommend a solution for routing logs (`obj-1-1-2`)

- **Research note:** Operations must retain logs centrally while a security system also consumes selected events. Use per-resource diagnostic settings to route selected categories to Log Analytics, Storage, or Event Hubs.
- **Objective facts:** Each diagnostic setting selects categories and one or more destinations. A diagnostic setting is configured on the emitting resource; not every resource emits every log category.

**Sources:**
- [Diagnostic settings in Azure Monitor](https://learn.microsoft.com/azure/azure-monitor/essentials/diagnostic-settings)
- [Azure Monitor overview](https://learn.microsoft.com/azure/azure-monitor/overview)

### 1.1.3 Recommend a monitoring solution (`obj-1-1-3`)

- **Research note:** A customer-facing service must detect health regressions and trigger response before users report an outage. Combine Azure Monitor metrics and logs, Application Insights telemetry, alert rules, and action groups.
- **Objective facts:** Metrics suit time-sensitive numerical signals; logs support rich event investigation. Application Insights is Azure Monitor's application performance monitoring capability.

**Sources:**
- [Azure Monitor overview](https://learn.microsoft.com/azure/azure-monitor/overview)
- [Diagnostic settings in Azure Monitor](https://learn.microsoft.com/azure/azure-monitor/essentials/diagnostic-settings)

## 1.2 Design authentication and authorization solutions

### 1.2.1 Recommend an authentication solution (`obj-1-2-1`)

- **Research note:** Employees and external partners need secure sign-in to cloud applications with policy-driven controls. Use Microsoft Entra ID authentication with federation and Conditional Access aligned to user and device risk.
- **Objective facts:** Authentication verifies an identity; Conditional Access evaluates sign-in context. Authorization is a separate decision and is not supplied merely by successful sign-in.

**Sources:**
- [Microsoft Entra authentication overview](https://learn.microsoft.com/entra/identity/authentication/overview-authentication)
- [What is Conditional Access?](https://learn.microsoft.com/entra/identity/conditional-access/overview)

### 1.2.2 Recommend an identity management solution (`obj-1-2-2`)

- **Research note:** A hybrid workforce needs consistent identities across on-premises directories and Azure-hosted applications. Use Microsoft Entra ID with a supported hybrid identity and provisioning design that fits the source directory.
- **Objective facts:** Identity lifecycle, synchronization, and authentication topology are separate design decisions. Cloud identity synchronization does not automatically grant authorization to every target resource.

**Sources:**
- [Microsoft Entra hybrid identity](https://learn.microsoft.com/entra/identity/hybrid/connect/whatis-azure-ad-connect)
- [What is managed identities for Azure resources?](https://learn.microsoft.com/entra/identity/managed-identities-azure-resources/overview)

### 1.2.3 Recommend a solution for authorizing access to Azure resources (`obj-1-2-3`)

- **Research note:** Teams need narrowly scoped control-plane permissions over a subscription estate. Assign Azure RBAC roles to users, groups, or managed identities at the narrowest suitable scope.
- **Objective facts:** An RBAC assignment combines principal, role definition, and scope. Azure RBAC permissions inherit down the management-group, subscription, resource-group, and resource hierarchy.

**Sources:**
- [What is Azure role-based access control?](https://learn.microsoft.com/azure/role-based-access-control/overview)
- [What are Azure management groups?](https://learn.microsoft.com/azure/governance/management-groups/overview)

### 1.2.4 Recommend a solution for authorizing access to on-premises resources (`obj-1-2-4`)

- **Research note:** A cloud-connected workforce must continue to use existing file and application permissions in a datacenter. Retain the on-premises resource authorization model, typically AD DS groups and ACLs, and integrate identities as required.
- **Objective facts:** Azure RBAC governs Azure Resource Manager resources, not arbitrary on-premises file ACLs. Hybrid identity synchronizes or federates identity; it does not replace target-side authorization.

**Sources:**
- [Microsoft Entra application proxy](https://learn.microsoft.com/entra/identity/app-proxy/overview-what-is-app-proxy)
- [Microsoft Entra hybrid identity](https://learn.microsoft.com/entra/identity/hybrid/connect/whatis-azure-ad-connect)

### 1.2.5 Recommend a solution to manage secrets, certificates, and keys (`obj-1-2-5`)

- **Research note:** Applications need centrally governed credentials and cryptographic keys without embedding them in code. Use Azure Key Vault with Microsoft Entra authentication, least-privilege data access, and managed identities where supported.
- **Objective facts:** Key Vault manages secrets, keys, and certificates; access uses authentication plus authorization. A managed identity can eliminate application-held credentials but still requires an access grant.

**Sources:**
- [About Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/overview)
- [What is managed identities for Azure resources?](https://learn.microsoft.com/entra/identity/managed-identities-azure-resources/overview)

## 1.3 Design governance

### 1.3.1 Recommend a structure for management groups, subscriptions, and resource groups, and a strategy for resource tagging (`obj-1-3-1`)

- **Research note:** A large estate needs inherited policy and access controls plus cost and ownership reporting. Use management groups for policy boundaries, subscriptions for billing and isolation, resource groups for lifecycle, and a governed tag taxonomy.
- **Objective facts:** Management-group assignments can inherit through child scopes. Tags are metadata, not an authorization boundary; tag inheritance and supported tag scopes have limits.

**Sources:**
- [What are Azure management groups?](https://learn.microsoft.com/azure/governance/management-groups/overview)
- [Use tags to organize your Azure resources](https://learn.microsoft.com/azure/azure-resource-manager/management/tag-resources)

### 1.3.2 Recommend a solution for managing compliance (`obj-1-3-2`)

- **Research note:** Auditors need to measure configuration drift and remediate noncompliant Azure resources at scale. Assign Azure Policy definitions or initiatives at the appropriate scope and review compliance and remediation results.
- **Objective facts:** Policy can audit, deny, append, or deploy configurations depending on its effect. A policy assignment reports compliance; it doesn't itself prove that a workload meets every regulatory obligation.

**Sources:**
- [What is Azure Policy?](https://learn.microsoft.com/azure/governance/policy/overview)
- [What are Azure management groups?](https://learn.microsoft.com/azure/governance/management-groups/overview)

### 1.3.3 Recommend a solution for identity governance (`obj-1-3-3`)

- **Research note:** Access to sensitive applications must be approved, time-bound, periodically reviewed, and removed when no longer needed. Use Microsoft Entra ID Governance capabilities such as entitlement management, access reviews, lifecycle workflows, and PIM.
- **Objective facts:** Access packages can package requestable access and approval or expiration policies. Privileged Identity Management governs eligible privileged access; it is not a replacement for workload RBAC design.

**Sources:**
- [What is Microsoft Entra ID Governance?](https://learn.microsoft.com/entra/id-governance/identity-governance-overview)
- [What is Azure role-based access control?](https://learn.microsoft.com/azure/role-based-access-control/overview)
