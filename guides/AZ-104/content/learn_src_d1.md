# AZ-104 Domain 1 — Manage Azure identities and governance: Microsoft Learn source pack

Research was grounded in public Microsoft Learn search results and fetched first-party pages. The notes below are concise paraphrases for authoring; objective labels quote the official Skills Measured outline.

## 1.1 Manage Microsoft Entra users and groups

### 1.1.1 — Create users and groups
Create cloud users directly or add synchronized identities; use groups to assign access and licenses consistently across members.

Sources:
- https://learn.microsoft.com/en-us/entra/fundamentals/how-to-create-delete-users
- https://learn.microsoft.com/en-us/entra/fundamentals/how-to-manage-groups

### 1.1.2 — Manage user and group properties
Maintain identity attributes, membership, ownership, and lifecycle state; group type and membership type determine how membership is maintained.

Sources:
- https://learn.microsoft.com/en-us/entra/fundamentals/how-to-create-delete-users
- https://learn.microsoft.com/en-us/entra/fundamentals/how-to-manage-groups

### 1.1.3 — Manage licenses in Microsoft Entra ID
Assign available product licenses directly or through group-based licensing; resolve assignment errors and verify service plans and usage location.

Sources:
- https://learn.microsoft.com/en-us/entra/identity/users/licensing-groups-assign

### 1.1.4 — Manage external users
Invite a guest through Microsoft Entra B2B collaboration and govern the guest identity and resource access in your tenant.

Sources:
- https://learn.microsoft.com/en-us/entra/external-id/what-is-b2b

### 1.1.5 — Configure self-service password reset (SSPR)
Enable SSPR for the intended user scope, select authentication methods and registration requirements, and monitor password reset activity.

Sources:
- https://learn.microsoft.com/en-us/entra/identity/authentication/concept-sspr-howitworks

## 1.2 Manage access to Azure resources

### 1.2.1 — Manage built-in Azure roles
Select a built-in role whose allowed management or data actions match the job; Owner, Contributor, and Reader differ in access-management capability.

Sources:
- https://learn.microsoft.com/en-us/azure/role-based-access-control/built-in-roles

### 1.2.2 — Assign roles at different scopes
Create a role assignment by selecting a security principal, role definition, and scope; narrower scopes reduce the resources affected.

Sources:
- https://learn.microsoft.com/en-us/azure/role-based-access-control/scope-overview
- https://learn.microsoft.com/en-us/azure/role-based-access-control/role-assignments-portal

### 1.2.3 — Interpret access assignments
Effective access combines applicable assignments inherited from parent scopes; group membership, deny assignments, conditions, and data actions affect the result.

Sources:
- https://learn.microsoft.com/en-us/azure/role-based-access-control/overview
- https://learn.microsoft.com/en-us/azure/role-based-access-control/role-assignments-portal

## 1.3 Manage Azure subscriptions and governance

### 1.3.1 — Implement and manage Azure Policy
Use policy definitions and initiatives with assignments to audit or enforce requirements; evaluate compliance and remediate where supported.

Sources:
- https://learn.microsoft.com/en-us/azure/governance/policy/overview
- https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/lock-resources

### 1.3.2 — Configure resource locks
ReadOnly and CanNotDelete locks protect the management plane and inherit to child resources; a lock can block operations even when RBAC permits them.

Sources:
- https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/lock-resources

### 1.3.3 — Apply and manage tags on resources
Use name/value metadata to organize resources and support reporting; tags do not automatically inherit to child resources.

Sources:
- https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/tag-resources

### 1.3.4 — Manage resource groups
Use resource groups as lifecycle and access-management containers; resources in a group can have different regions and can be moved subject to service constraints.

Sources:
- https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/manage-resource-groups-portal

### 1.3.5 — Manage subscriptions
Subscriptions are billing and access boundaries; manage subscription access and resource organization, and account for subscription-level quotas and limits.

Sources:
- https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/overview

### 1.3.6 — Manage costs by using alerts, budgets, and Azure Advisor recommendations
Budgets and cost alerts notify when actual or forecast spend crosses configured thresholds; Azure Advisor provides recommendations, not automatic spend caps.

Sources:
- https://learn.microsoft.com/en-us/azure/cost-management-billing/costs/tutorial-acm-create-budgets
- https://learn.microsoft.com/en-us/azure/advisor/advisor-overview

### 1.3.7 — Configure management groups
Management groups organize subscriptions in a hierarchy so policy and role assignments can be applied above individual subscriptions.

Sources:
- https://learn.microsoft.com/en-us/azure/governance/management-groups/overview
