# Domain 1 research

Research is grouped by objective.

## 1.1.5 Manage and troubleshoot Flexible Single-Master Operations (FSMO) roles

Operations master roles serialize specific directory operations so domain controllers do not independently perform conflicting changes.

- Schema master and domain naming master are forest-wide. RID master, PDC emulator, and infrastructure master are per domain.
- The RID master allocates pools of relative identifiers to domain controllers. The PDC emulator handles account lockouts and receives preferential replication of password changes.
- The forest-root PDC emulator is the forest's authoritative Windows Time source. The infrastructure master manages cross-domain references; placement considerations change when all domain controllers are global catalogs or AD Recycle Bin is enabled.

Sources:
- https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-fsmo-roles


## 1.1.1 Deploy and manage domain controllers locally

A domain controller hosts AD DS and authenticates directory principals. Installing the role and promoting a server are separate steps.

- Choose a new forest, a new domain, or an additional domain controller for an existing domain during promotion.
- Plan DNS resolution, site placement, and a Directory Services Restore Mode password before promotion.

Sources:
- https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/deploy/install-active-directory-domain-services--level-100-

## 1.1.2 Deploy and manage domain controllers in Azure

An Azure VM can host AD DS and DNS as a domain controller, either in a new forest or as part of an existing directory.

- When extending on-premises AD DS, configure the virtual network's DNS to resolve existing directory resources before promotion.
- Microsoft's deployment example assigns a static private IP at the Azure virtual network layer and uses an AD DS data disk with caching disabled.

Sources:
- https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/deploy/virtual-dc/adds-on-azure-vm

## 1.1.3 Deploy Read-Only Domain Controllers (RODCs)

An RODC hosts a read-only directory replica and is useful at a branch where physical security or local administration is constrained.

- A staged installation first creates an unoccupied RODC account and then attaches a server to it.
- RODC directory replication is inbound from writable DCs; updates are not replicated outward from the RODC.

Sources:
- https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/deploy/rodc/install-a-windows-server-2012-active-directory-read-only-domain-controller--rodc---level-200-

## 1.1.4 Manage account security on an RODC

The password replication policy (PRP) controls which account credentials may be cached on an RODC.

- A denied account cannot have its password cached even if another membership permits caching.
- Prepopulation can cache permitted account credentials in advance; accounts not permitted by policy cannot be prepopulated.

Sources:
- https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/deploy/rodc/install-a-windows-server-2012-active-directory-read-only-domain-controller--rodc---level-200-

## 1.2.1 Configure domain and forest trust relationships

Trusts let identities authenticated in one domain or forest be recognized for access to resources in another, subject to authorization.

- A trust may be one-way or two-way; a one-way trust has distinct trusting and trusted sides.
- Forest trusts extend trust between forests but do not by themselves grant users resource permissions.

Sources:
- https://learn.microsoft.com/en-us/entra/identity/domain-services/concepts-forest-trust

## 1.2.2 Configure and manage AD DS sites

AD DS sites model network locations to help clients locate directory services and to organize replication across the network.

- Subnet objects map IP address ranges to sites.
- A site can include DCs from multiple domains, and a domain can span multiple sites.

Sources:
- https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/get-started/replication/active-directory-replication-concepts

## 1.2.3 Configure and manage AD DS replication

AD DS replicates directory partitions between domain controllers; the Knowledge Consistency Checker (KCC) generates the connection topology.

- Connection objects represent inbound replication from a source to a destination DC.
- Site links describe logical intersite paths and their cost and schedule; the underlying network must provide actual connectivity.

Sources:
- https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/get-started/replication/active-directory-replication-concepts

## 1.3.1 Create and manage AD DS users and groups

AD DS users represent identities, while security groups collect principals for assigning permissions.

- Security groups can be used in access control; distribution groups are intended for email distribution and are not security-enabled.
- Group scope affects membership and where a group can be used.

Sources:
- https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-security-groups

## 1.3.2 Manage users and groups in multi-domain or multi-forest environments

In multi-domain designs, group scope governs which principals can be members and where permissions can be assigned.

- Global groups collect accounts from their own domain; universal groups can include principals from multiple domains in the forest.
- Domain local groups can include principals from trusted domains and are used to grant permissions within their own domain.

Sources:
- https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-security-groups

## 1.3.3 Select and manage service accounts

A group managed service account (gMSA) provides a shared service identity with automatic password management for supported services on multiple hosts.

- The domain controller manages its password and authorized hosts retrieve it; a KDS root key is required.
- The password change interval is chosen when the gMSA is created; changing it requires a new gMSA.

Sources:
- https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-managed-service-accounts/group-managed-service-accounts/manage-group-managed-service-accounts

## 1.4.1 Implement Group Policy

Domain-based Group Policy applies centrally managed user and computer settings according to GPO links and scope.

- A GPO has an AD container and a template stored in SYSVOL; both portions need healthy replication.
- GPOs can be linked to sites, domains, and organizational units; computer and user settings target different contexts.

Sources:
- https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-overview

## 1.4.2 Implement Group Policy preferences

Group Policy preferences deploy configurable items such as mapped drives and can use item-level targeting to select recipients.

- Preference items normally refresh with Group Policy, but apply-once mode avoids subsequent reapplication.
- Item-level targeting can combine conditions with AND or OR and is evaluated for the individual item.

Sources:
- https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-preferences
