# SC-500 research — Domain 2: Secure storage, databases, and networking (25–30%)

Research gathered from public Microsoft Learn using `microsoft_docs_search` followed by `microsoft_docs_fetch`. Each objective lists a search result and evidence from its fetched page. Page excerpts are research notes, not guide prose; published explanations are independently paraphrased.

### 2.1 Implement and configure security for storage accounts

**Skill group:** Implement security for storage accounts

**Microsoft Docs Search query:** Microsoft Learn Implement and configure security for storage accounts Implement security for storage accounts

**Verified source:** Plan and implement security for storage - Training — https://learn.microsoft.com/en-us/training/modules/security-storage/

**Search evidence:**

![](https://learn.microsoft.com/en-us/training/achievements/azure-module.svg)

# Plan and implement security for storage

- Module
- 13 Units

 Intermediate 

 Administrator 

 Security Engineer 

 Azure 

 Azure Blob Storage 

 Azure Disk Storage 

 Azure Files 

 Azure Storage 

 Azure Storage Accounts 

This module is designed to provide administrators with the knowledge and skills required to plan and implement comprehensive security measures for Azure storage resources, safeguarding data integrity, confidentiality, and availability.

## Learning objectives

By the end of this module, participants will be able to:

- Develop security strategies for Azure storage resources, ensuring data protection during rest and transit.
- Manage storage account access with effective access control and secure key lifecycle management.
- Tailor access methods for Azure Files, Blob Storage, Tables, and Queues to specific use cases.
- Strengthen data security with soft delete, backups, versioning, immutable storage, BYOK, and double encryption.

## Prerequisites
[… page excerpt shortened …]

**Fetched page evidence:**

![](/en-us/training/achievements/azure-module.svg)

# Plan and implement security for storage

- Module
- 13 Units

 Intermediate 

 Administrator 

 Security Engineer 

 Azure 

 Azure Blob Storage 

 Azure Disk Storage 

 Azure Files 

 Azure Storage 

 Azure Storage Accounts 

This module is designed to provide administrators with the knowledge and skills required to plan and implement comprehensive security measures for Azure storage resources, safeguarding data integrity, confidentiality, and availability.

## Learning objectives

By the end of this module, participants will be able to:

- Develop security strategies for Azure storage resources, ensuring data protection during rest and transit.
- Manage storage account access with effective access control and secure key lifecycle management.
- Tailor access methods for Azure Files, Blob Storage, Tables, and Queues to specific use cases.
- Strengthen data security with soft delete, backups, versioning, immutable storage, BYOK, and double encryption.

## Prerequisites

- None

## Get started with Azure

Choose the Azure account that's right for you. Pay as you go or try Azure free for up to 30 days. [Sign up.](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)

- [Introduction](1-introduction)
- [Azure Storage](2-azure-storage)
- [Configure access control for storage accounts](3-authorize-requests-azure-storage)
- [Manage life cycle for storage account access keys](4-manage-storage-account-access-keys)
- [Select and configure an appropriate method for access to Azure Files](5-select-configure-access-azure-files)
- [Select and configure an appropriate method for access to Azure Blobs](6-authorize-access-blobs-use-microsoft-entra-id)
- [Select and configure an appropriate method for access to Azure Tables](7-authorize-access-tables-use-microsoft-entra-id)
- [Select and configure an appropriate method for access to Azure Queues](8-authorize-access-queue-data-azure-portal)
- [Select and configure appropriate methods for protecting against data security threats, including soft delete, backups, versioning, and immutable storage](9-recommendations-basic-data-protection)
- [Configure Bring your own key (BYOK)](10-bring-your-own-key-specification)
- [Enable double encryption at the Azure Storage infrastructure level](11-enable-in
[… page excerpt shortened …]



**Additional MCP search:** Azure Blob soft delete protection deleted blob enable

**Additional fetched source:** Enable soft delete for blobs — https://learn.microsoft.com/en-us/azure/storage/blobs/soft-delete-blob-enable

**Search evidence:**

# Enable soft delete for blobs
Blob soft delete protects an individual blob and its versions, snapshots, and metadata from accidental deletes or overwrites by maintaining the deleted data in the system for a specified period of time. During the retention period, you can restore the blob to its state at deletion. After the retention period has expired, the blob is permanently deleted. For more information about blob soft delete, see [Soft delete for blobs](https://learn.microsoft.com/azure/storage/blobs/soft-delete-blob-overview).
Blob soft delete is part of a comprehensive data protection strategy for blob data. To learn more about Microsoft's recommendations for data protection, see [Data protection overview](https://learn.microsoft.com/azure/storage/blobs/data-protection-overview).
## Enable blob soft delete
You can enable or disable soft delete for a storage account at any time by using Azure built-in-policy, Azure portal, PowerShell, or Azure CLI.
To enable blob and container soft delete at scale via Azure built-in policy, reference [Configure soft delete for blobs and containers on storage accounts](https://portal.azure.com/#view/Microsoft_Azure_Policy/PolicyDetail.ReactView/id/%2Fproviders%2FMicrosoft.Authorization%2FpolicyDefinitions%2F9fbd64e3-67b8-489b-98e5-fa0007d17e76).
### **Portal**
Blob soft delete is enabled by default when you create a new storage account with the Azure portal. The setting to enable or disable blob soft delete when you create a new storage account is on the **Data protection** tab. For more information about creating a storage account, see [

**Fetched page evidence:**

# Enable soft delete for blobs

Blob soft delete protects an individual blob and its versions, snapshots, and metadata from accidental deletes or overwrites by maintaining the deleted data in the system for a specified period of time. During the retention period, you can restore the blob to its state at deletion. After the retention period has expired, the blob is permanently deleted. For more information about blob soft delete, see [Soft delete for blobs](soft-delete-blob-overview).

Blob soft delete is part of a comprehensive data protection strategy for blob data. To learn more about Microsoft's recommendations for data protection, see [Data protection overview](data-protection-overview).

## Enable blob soft delete

You can enable or disable soft delete for a storage account at any time by using Azure built-in-policy, Azure portal, PowerShell, or Azure CLI.

To enable blob and container soft delete at scale via Azure built-in policy, reference [Configure soft delete for blobs and containers on storage accounts](https://portal.azure.com/#view/Microsoft_Azure_Policy/PolicyDetail.ReactView/id/%2Fproviders%2FMicrosoft.Authorization%2FpolicyDefinitions%2F9fbd64e3-67b8-489b-98e5-fa0007d17e76).

# [Portal](#tab/azure-portal)
Blob soft delete is enabled by default when you create a new storage account with the Azure portal. The setting to enable or disable blob soft delete when you create a new storage account is on the **Data protection** tab. For more information about creating a storage account, see [Create a storage account](../common/storage-account-create).

To enable blob soft delete for an existing storage account by using the Azure portal, follow these steps:

1. In the [Azure portal](https://portal.azure.com/), navigate to your storage account.
2. Locate the **Data Protection** option under **Data management**.
3. In the **Recovery** section, select **Turn on soft delete for blobs**.
4. Enter a retention period between 1 and 365 days. Microsoft recommends a minimum retention period of seven days.
5. Save your changes.

![Screenshot showing how to enable soft delete in the Azure portal](media/soft-delete-blob-enable/blob-soft-delete-configuration-portal.png)

# [PowerShell](#tab/azure-powershell)
Blob soft delete isn't enabled when you create a new storage account with PowerShell. You can enable blob soft delete after the new account is created.

To enable blob soft delete for an existing storage account with PowerShell, ca

### 2.2 Configure Azure Storage firewall rules

**Skill group:** Implement security for storage accounts

**Microsoft Docs Search query:** Microsoft Learn Configure Azure Storage firewall rules Implement security for storage accounts

**Verified source:** Azure Storage network security — https://learn.microsoft.com/en-us/azure/storage/common/storage-network-security-overview

**Search evidence:**

# Azure Storage network security
## Public endpoints
The *public endpoint* of your storage account is accessed through a public IP address. You can secure the public endpoint of your storage account by using firewall rules or by adding your storage account to a network security perimeter.
### Firewall rules
Firewall rules enable you to limit traffic to your public endpoint. They don't affect traffic to a private endpoint.
You must enable firewall rules before you can configure them. Enabling firewall rules blocks all incoming requests by default. Requests are permitted only if they originate from a client or service that operates within a source that you specify. You enable firewall rules by setting the default public network access rule of the storage account. To learn how to do this, see [Set the default public network access rule of an Azure Storage account](https://learn.microsoft.com/azure/storage/common/storage-network-security-set-default-access).
Use firewall rules to allow traffic from any of the following sources:
1. Specific subnets in one or more Azure Virtual networks
2.
[… page excerpt shortened …]

**Fetched page evidence:**

# Azure Storage network security

Azure Storage provides multiple layers of network security to protect your data and control access to your storage accounts. This article provides an overview of the key network security features and configuration options available for Azure Storage accounts. You can secure your storage account by requiring HTTPS connections, implementing private endpoints for maximum isolation, or configuring public endpoint access through firewall rules and network security perimeters. Each approach offers different levels of security and complexity, allowing you to choose the right combination based on your specific requirements, network architecture, and security policies.

Note

Clients that make requests from allowed sources must also meet the authorization requirements of the storage account. To learn more about account authorization, see [Authorize access to data in Azure Storage](authorize-data-access).

## Secure connections (HTTPS)

By default, storage accounts accept requests over HTTPS only. Any requests made over HTTP are rejected. We recommend that you require secure transfer for all of your storage accounts, except when NFS Azure file shares are used with network-level security. To verify that your account accepts requests only from secure connections, ensure that the **Secure transfer required** property of the storage account is enabled. To learn more, see [Require secure transfer to ensure secure connections](storage-require-secure-transfer).

## Private endpoints

Where possible, create private links to your storage account to secure access through a *private endpoint*. A private endpoint assigns a private IP address from your virtual network to your storage account. Clients connect to your storage account using the private link. Traffic is routed over the Microsoft backbone network, ensuring it doesn't travel over the public internet. You can fine-tune access rules using [Network policies for private endpoints](../../private-link/disable-private-endpoint-network-policy). To permit traffic only from private links, you can block all access over the public endpoint. Private endpoints incur extra costs but provide maximum network isolation. To learn more, see [Use private endpoints for Azure Storage](storage-private-endpoints).

## Public endpoints

The *public endpoint* of your storage account is accessed
[… page excerpt shortened …]


### 2.3 Implement Defender for Storage threat protection configurations

**Skill group:** Implement security for storage accounts

**Microsoft Docs Search query:** Microsoft Learn Implement Defender for Storage threat protection configurations Implement security for storage accounts

**Verified source:** Implement Security for Azure Storage for the Cloud and AI Security Engineer - Training — https://learn.microsoft.com/en-us/training/paths/implement-azure-storage-security/

**Search evidence:**

![](https://learn.microsoft.com/en-us/training/achievements/generic-trophy.svg)

# Implement security for Azure Storage for the cloud and AI security engineer

- Learning Path
- 4 Modules

## At a glance

- Level 

[Intermediate](https://learn.microsoft.com/en-us/training/browse/?levels=intermediate&amp;resource_type=learning%20path)
- Skill 

&nbsp;
- Product 

[Azure](https://learn.microsoft.com/en-us/training/browse/?products=azure&amp;resource_type=learning%20path)[Azure Storage](https://learn.microsoft.com/en-us/training/browse/?products=azure-storage&amp;resource_type=learning%20path)[Azure Blob Storage](https://learn.microsoft.com/en-us/training/browse/?products=azure-blob-storage&amp;resource_type=learning%20path)[Azure Files](https://learn.microsoft.com/en-us/training/browse/?products=azure-files&amp;resource_type=learning%20path)[Microsoft Defender for Cloud](https://learn.microsoft.com/en-us/training/browse/?products=defender-for-cloud&amp;resource_type=learning%20path)
- Role 

[Security Engineer](https://learn.microsoft.com/en-us/training/browse/?role
[… page excerpt shortened …]

**Fetched page evidence:**

![](/en-us/training/achievements/generic-trophy.svg)

# Implement security for Azure Storage for the cloud and AI security engineer

- Learning Path
- 4 Modules

## At a glance

- Level 

[Intermediate](/en-us/training/browse/?levels=intermediate&amp;resource_type=learning%20path)
- Skill 

&nbsp;
- Product 

[Azure](/en-us/training/browse/?products=azure&amp;resource_type=learning%20path)[Azure Storage](/en-us/training/browse/?products=azure-storage&amp;resource_type=learning%20path)[Azure Blob Storage](/en-us/training/browse/?products=azure-blob-storage&amp;resource_type=learning%20path)[Azure Files](/en-us/training/browse/?products=azure-files&amp;resource_type=learning%20path)[Microsoft Defender for Cloud](/en-us/training/browse/?products=defender-for-cloud&amp;resource_type=learning%20path)
- Role 

[Security Engineer](/en-us/training/browse/?roles=security-engineer&amp;resource_type=learning%20path)
- Subject 

[Security](/en-us/training/browse/?subjects=security&amp;resource_type=learning%20path)[Cloud security](/en-us/training/browse/?subjects=cloud-security&amp;resource_type=learning%20path)

Implement a defense-in-depth security strategy for Azure Storage. In this learning path, you harden storage accounts against common attack vectors, and govern access with Microsoft Entra ID managed identities and stored access policies. Next you configure network perimeter controls using firewall rules and private endpoints, and enable Microsoft Defender for Storage to detect threats including malicious file uploads and compromised AI agent credentials.

## Prerequisites

- Familiarity with Azure Storage accounts including Blob Storage and Azure Files
- Understanding of Azure role-based access control (RBAC) and managed identities
- Familiarity with Microsoft Defender for Cloud at a foundational level

## Get started with Azure

Choose the Azure account that's right for you. Pay as you go or try Azure free for up to 30 days. [Sign up.](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)

**Achievement Code**

Would you like to request an achievement code?

## Modules in this learning path

[![](/en-us/training/achievements/describe-azure-storage-services.svg)](../../modules/describe-azure-storage-services/)

![](/en-us/training/achievements/describe-azure-storage-services.svg)

[Descr
[… page excerpt shortened …]



**Additional MCP search:** Defender for Storage threat protection alerts enable

**Additional fetched source:** Alerts for Azure Storage — https://learn.microsoft.com/en-us/azure/defender-for-cloud/alerts-azure-storage

**Search evidence:**

# Alerts for Azure Storage
## Azure Storage alerts
**Applies to**: Azure Blob (Standard general-purpose v2, Azure Data Lake Storage Gen2, Azure, Azure Blob Premium v2, Azure File Standard) storage accounts with the new Defender for Storage plan with the malware scanning feature enabled.
**[MITRE tactics](https://learn.microsoft.com/azure/defender-for-cloud/alerts-reference#mitre-attck-tactics)**: Lateral Movement
**Severity**: High
### **Malicious blob was downloaded from a storage account**
Storage.Blob\_MalwareDownload
**Description**: The alert indicates that a malicious blob was downloaded from a storage account. Potential causes might include malware that was uploaded to the storage account and not removed or quarantined, thereby enabling a threat actor to download it, or an unintentional download of the malware by legitimate users or applications.
**Applies to**: Azure Blob (Standard general-purpose v2, Azure Data Lake Storage Gen2 or premium block blobs) storage accounts with the new Defender for Storage plan with the malware scanning feature enabled.
**[MITRE tactics](https://learn.microsoft.com/azure/defender-for-cloud/alerts-reference#mitre-attck-tactics)**: Lateral Movement
**Severity**: High, if Eicar - low
### **Suspected exposure of Azure Storage account key in a distributed client-side application**
Storage.AccountKey\_PubliclyLeaked
**Description**: The access key of this storage account was used by a large number of distinct client IP addresses across multiple countries. This usage pattern is consistent with the storage account key being embedded in a distr

**Fetched page evidence:**

# Alerts for Azure Storage

This article lists the security alerts you might get for Azure Storage from Microsoft Defender for Cloud and any Microsoft Defender plans you enabled. The alerts shown in your environment depend on the resources and services you're protecting, and your customized configuration.

Note

Some of the recently added alerts powered by Microsoft Defender Threat Intelligence and Microsoft Defender for Endpoint might be undocumented.

[Learn how to respond to these alerts](manage-respond-alerts).

[Learn how to export alerts](continuous-export).

Note

Alerts from different sources might take different amounts of time to appear. For example, alerts that require analysis of network traffic might take longer to appear than alerts related to suspicious processes running on virtual machines.

## Azure Storage alerts

[Further details and notes](defender-for-storage-introduction)

### **Access from a suspicious application**

(Storage.Blob\_SuspiciousApp)

**Description**: Indicates that a suspicious application has successfully accessed a container of a storage account with authentication. This might indicate that an attacker has obtained the credentials necessary to access the account, and is exploiting it. This could also be an indication of a penetration test carried out in your organization.

**Applies to**: Azure Blob Storage, Azure Data Lake Storage Gen2

**[MITRE tactics](alerts-reference#mitre-attck-tactics)**: Initial Access

**Severity**: High/Medium

### **Access from a suspicious IP address**

(Storage.Blob\_SuspiciousIp Storage.Files\_SuspiciousIp)

**Description**: Indicates that this storage account has been successfully accessed from an IP address that is considered suspicious. This alert is powered by Microsoft Threat Intelligence. Learn more about [Microsoft's threat intelligence capabilities](https://www.microsoft.com/security/business/siem-and-xdr/microsoft-defender-threat-intelligence/).

**Applies to**: Azure Blob Storage, Azure Files, Azure Data Lake Storage Gen2

**[MITRE tactics](alerts-reference#mitre-attck-tactics)**: Pre Attack

**Severity**: High/Medium/Low

### **Phishing content hosted on a storage account**

(Storage.Blob\_PhishingContent Storage.Files\_PhishingContent)

**Description**: A URL used in a phishing attack points to your Azure Storage account. This URL was part of a phishing attack affecting users of Microsoft 365. Typically, content hosted on such p

### 2.4 Manage access to storage, including access policies

**Skill group:** Implement security for storage accounts

**Microsoft Docs Search query:** Microsoft Learn Manage access to storage, including access policies Implement security for storage accounts

**Verified source:** Implement Security and Manage Access for Azure Storage - Training — https://learn.microsoft.com/en-us/training/modules/implement-storage-account-security/

**Search evidence:**

![](https://learn.microsoft.com/en-us/training/achievements/generic-badge.svg)

# Implement security and manage access for Azure Storage

- Module
- 7 Units

 Intermediate 

 Security Engineer 

 Azure 

 Azure Storage 

 Azure Blob Storage 

Implement account-level security controls and access governance for Azure Storage. Configure secure transfer settings, choose appropriate authorization models, apply stored access policies for SAS lifecycle management, and enforce Shared Key disable using Azure Policy to protect storage accounts used by AI agents and enterprise workloads.

## Learning objectives

After completing this module, you'll be able to:

- Configure storage account security settings including secure transfer, minimum Transport Layer Security (TLS), and anonymous access controls
- Select an appropriate authorization model for different access scenarios including managed identity for AI agent workloads
- Create and manage stored access policies to control SAS token lifecycle
- Disable Shared Key authorization and enforce compliance using Azure Pol
[… page excerpt shortened …]

**Fetched page evidence:**

![](/en-us/training/achievements/generic-badge.svg)

# Implement security and manage access for Azure Storage

- Module
- 7 Units

 Intermediate 

 Security Engineer 

 Azure 

 Azure Storage 

 Azure Blob Storage 

Implement account-level security controls and access governance for Azure Storage. Configure secure transfer settings, choose appropriate authorization models, apply stored access policies for SAS lifecycle management, and enforce Shared Key disable using Azure Policy to protect storage accounts used by AI agents and enterprise workloads.

## Learning objectives

After completing this module, you'll be able to:

- Configure storage account security settings including secure transfer, minimum Transport Layer Security (TLS), and anonymous access controls
- Select an appropriate authorization model for different access scenarios including managed identity for AI agent workloads
- Create and manage stored access policies to control SAS token lifecycle
- Disable Shared Key authorization and enforce compliance using Azure Policy

## Prerequisites

- Familiarity with Azure Storage accounts
- Understanding of Azure role-based access control (RBAC) and managed identities
- Basic understanding of Microsoft Entra ID

## Get started with Azure

Choose the Azure account that's right for you. Pay as you go or try Azure free for up to 30 days. [Sign up.](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)

- [Introduction](1-introduction)
- [Configure storage account security settings](2-configure-storage-account-security)
- [Select an authorization model for Azure Storage](3-select-authorization-model)
- [Manage access with stored access policies](4-manage-stored-access-policies)
- [Disable Shared Key authorization and enforce with Azure Policy](5-disable-shared-key-enforce-policy)
- [Knowledge check](6-knowledge-check)
- [Summary](7-summary)

Take the module assessment

 Module Assessment Results

Assess your understanding of this module. Sign in and answer all questions correctly to earn a pass designation on your profile.

Start



**Supplemental fetched source:** Create a service SAS — https://learn.microsoft.com/en-us/rest/api/storageservices/create-service-sas

**Fetched page evidence:**

# Create a service SAS

Important

For optimal security, Microsoft recommends using Microsoft Entra ID with managed identities to authorize requests against blob, queue, and table data, whenever possible. Authorization with Microsoft Entra ID and managed identities provides superior security and ease of use over Shared Key authorization. To learn more, see [Authorize with Microsoft Entra ID](authorize-with-azure-active-directory). To learn more about managed identities, see [What are managed identities for Azure resources](/en-us/entra/identity/managed-identities-azure-resources/overview).

For resources hosted outside of Azure, such as on-premises applications, you can use managed identities through Azure Arc. For example, apps running on Azure Arc-enabled servers can use managed identities to connect to Azure services. To learn more, see [Authenticate against Azure resources with Azure Arc-enabled servers](/en-us/azure/azure-arc/servers/managed-identity-authentication).

For scenarios where shared access signatures (SAS) are used, Microsoft recommends using a user delegation SAS. A user delegation SAS is secured with Microsoft Entra credentials instead of the account key. To learn about shared access signatures, see [Create a user delegation SAS](create-user-delegation-sas).

A service shared access signature (SAS) delegates access to a resource in just one of the storage services: Blob Storage (including Data Lake Storage and `dfs` endpoints), Queue Storage, Table Storage, or Azure Files. The URI for a service-level SAS consists of the URI to the resource for which the SAS will delegate access, followed by the SAS token.

The SAS token is the query string that includes all the information that's required to authorize a request. The token specifies the resource that a client may access, the permissions granted, and the time period during which the signature is valid.

A SAS can also specify the supported IP address or address range from which requests can originate, the supported protocol with which a request can be made, or an optional access policy identifier that's associated with the request.

Finally, every SAS token includes a signature.

Caution

Shared access signatures are keys that grant permissions to storage resources, and you should protect them just as you would protect an account key. It's important to protect a SAS from malicious or unintended use. Use discretion in distributing a SAS, and have a plan in place for revo

### 2.5 Implement platform-level security configurations in Azure SQL

**Skill group:** Implement security for databases

**Microsoft Docs Search query:** Microsoft Learn Implement platform-level security configurations in Azure SQL Implement security for databases

**Verified source:** Configure Platform-Level Security for Azure SQL - Training — https://learn.microsoft.com/en-us/training/modules/configure-azure-sql-platform-security/

**Search evidence:**

![](https://learn.microsoft.com/en-us/training/achievements/generic-badge.svg)

# Configure platform-level security for Azure SQL

- Module
- 7 Units

 Intermediate 

 Security Engineer 

 Azure 

 Azure SQL Database 

 Azure SQL Managed Instance 

Configure authentication, network isolation, encryption, and access controls for Azure SQL Database and SQL Managed Instance. Implement Microsoft Entra ID–only authentication with managed identity access for AI workloads, deploy private endpoints, and apply transparent data encryption, dynamic data masking, and row-level security to protect sensitive financial data.

## Learning objectives

After completing this module, you'll be able to:

- Configure Microsoft Entra ID authentication and disable SQL authentication on Azure SQL
- Implement network isolation for Azure SQL using private endpoints and firewall rules
- Enable transparent data encryption and configure customer-managed keys for regulated workloads
- Apply dynamic data masking and row-level security to restrict access to sensitive data

## Prerequisite
[… page excerpt shortened …]

**Fetched page evidence:**

![](/en-us/training/achievements/generic-badge.svg)

# Configure platform-level security for Azure SQL

- Module
- 7 Units

 Intermediate 

 Security Engineer 

 Azure 

 Azure SQL Database 

 Azure SQL Managed Instance 

Configure authentication, network isolation, encryption, and access controls for Azure SQL Database and SQL Managed Instance. Implement Microsoft Entra ID–only authentication with managed identity access for AI workloads, deploy private endpoints, and apply transparent data encryption, dynamic data masking, and row-level security to protect sensitive financial data.

## Learning objectives

After completing this module, you'll be able to:

- Configure Microsoft Entra ID authentication and disable SQL authentication on Azure SQL
- Implement network isolation for Azure SQL using private endpoints and firewall rules
- Enable transparent data encryption and configure customer-managed keys for regulated workloads
- Apply dynamic data masking and row-level security to restrict access to sensitive data

## Prerequisites

- Familiarity with Microsoft Entra ID and Azure role-based access control (RBAC)
- Understanding of Azure networking concepts including virtual networks, subnets, and private endpoints
- Familiarity with Azure Key Vault at a conceptual level

## Get started with Azure

Choose the Azure account that's right for you. Pay as you go or try Azure free for up to 30 days. [Sign up.](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)

- [Introduction](1-introduction)
- [Configure authentication and managed identity access](2-configure-authentication-managed-identity)
- [Implement network isolation](3-implement-network-isolation)
- [Encrypt and protect data in transit and at rest](4-encrypt-protect-data)
- [Apply data masking and row-level security](5-apply-data-masking-row-level-security)
- [Knowledge check](6-knowledge-check)
- [Summary](7-summary)

Take the module assessment

 Module Assessment Results

Assess your understanding of this module. Sign in and answer all questions correctly to earn a pass designation on your profile.

Start



**Additional MCP search:** Azure SQL server firewall rules client public IP configure

**Additional fetched source:** Tutorial: Secure a database in Azure SQL Database — https://learn.microsoft.com/en-us/azure/azure-sql/database/secure-database-tutorial?view=azuresql

**Search evidence:**

# Tutorial: Secure a database in Azure SQL Database
## Create firewall rules
3. Select **Add client IP** on the toolbar to add your current IP address to a new IP firewall rule. An IP firewall rule can open port 1433 for a single IP address or a range of IP addresses.
4. Select **OK** to save your firewall settings.
You can now connect to any database in the server with the specified IP address or IP address range.
### Set up database firewall rules
Database-level firewall rules only apply to individual databases. The database will retain these rules during a server failover. Database-level firewall rules can only be configured using Transact-SQL (T-SQL) statements, and only after you've configured a server-level firewall rule.
To set up a database-level firewall rule:
1. Connect to the database, for example using [SQL Server Management Studio](https://learn.microsoft.com/azure/azure-sql/database/connect-query-ssms?view=azuresql).
2. In **Object Explorer**, right-click the database and select **New Query**.
3. In the query window, add this statement and modify the IP address to your public IP address:
```sql
 EXECUTE sp_set_database_firewall_rule N'Example DB Rule','0.0.0.4','0.0.0.4';
```
4. On the toolbar, select **Execute** to create the firewall rule.
Note
You can also create a server-level firewall rule in SSMS by using the [sp_set_firewall_rule](https://learn.microsoft.com/en-us/sql/relational-databases/system-stored-procedures/sp-set-firewall-rule-azure-sql-database?view=azuresqldb-current&preserve-view=true) command, though you must be connected to the *master* data

**Fetched page evidence:**

# Tutorial: Secure a database in Azure SQL Database

**Applies to:**![](../media/applies-to/yes-icon.svg?view=azuresql)[Azure SQL Database](/en-us/sql/sql-server/sql-docs-navigation-guide#applies-to)

In this tutorial you learn how to:

- Create server-level and database-level firewall rules
- Configure a Microsoft Entra administrator
- Manage user access with SQL authentication, Microsoft Entra authentication, and secure connection strings
- Enable security features, such as Microsoft Defender for SQL, auditing, data masking, and encryption

Note

[Microsoft Entra ID](/en-us/entra/fundamentals/new-name) was previously known as Azure Active Directory (Azure AD).

Azure SQL Database secures data by allowing you to:

- Limit access using firewall rules
- Use authentication mechanisms that require identity
- Use authorization with role-based memberships and permissions
- Enable security features

Note

Azure SQL Managed Instance is secured using network security rules and private endpoints as described in [Azure SQL Managed Instance](../managed-instance/sql-managed-instance-paas-overview?view=azuresql) and [Connectivity architecture](../managed-instance/connectivity-architecture-overview?view=azuresql).

To learn more, see the [Azure SQL Database security overview](security-overview?view=azuresql) and [Capabilities](security-overview?view=azuresql) articles.

Tip

This free Learn module shows you how to [Secure your database in Azure SQL Database](/en-us/training/modules/secure-your-azure-sql-database/).

## Prerequisites

To complete the tutorial, make sure you have the following prerequisites:

- [SQL Server Management Studio](/en-us/ssms/sql-server-management-studio-ssms)
- A [server](logical-servers?view=azuresql)and a single database
    - Create them with the [Azure portal](single-database-create-quickstart?view=azuresql), [CLI](az-cli-script-samples-content-guide?view=azuresql), or [PowerShell](powershell-script-content-guide?view=azuresql)

If you don't have an Azure subscription, [create a free account](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn) before you begin.

## Sign in to the Azure portal

For all steps in the tutorial, sign in to the [Azure portal](https://portal.azure.com/)

## Create firewall rules

Databases in SQL Database are protected by firewalls in Azure. By default, all connections to the server and database are rejected. To learn more, see [Server

### 2.6 Configure database auditing for Azure SQL Database and Azure SQL Managed Instance

**Skill group:** Implement security for databases

**Microsoft Docs Search query:** Microsoft Learn Configure database auditing for Azure SQL Database and Azure SQL Managed Instance Implement security for databases

**Verified source:** Implement Security for Azure SQL Databases for the Cloud and AI Security Engineer - Training — https://learn.microsoft.com/en-us/training/paths/implement-azure-sql-database-security/

**Search evidence:**

![](https://learn.microsoft.com/en-us/training/achievements/generic-trophy.svg)

# Implement security for Azure SQL databases

- Learning Path
- 3 Modules

## At a glance

- Level 

[Intermediate](https://learn.microsoft.com/en-us/training/browse/?levels=intermediate&amp;resource_type=learning%20path)
- Skill 

&nbsp;
- Product 

[Azure](https://learn.microsoft.com/en-us/training/browse/?products=azure&amp;resource_type=learning%20path)[Azure SQL Database](https://learn.microsoft.com/en-us/training/browse/?products=azure-sql-database&amp;resource_type=learning%20path)[Azure SQL Managed Instance](https://learn.microsoft.com/en-us/training/browse/?products=azure-sql-managed-instance&amp;resource_type=learning%20path)[Microsoft Defender](https://learn.microsoft.com/en-us/training/browse/?products=microsoft-defender&amp;resource_type=learning%20path)
- Role 

[Security Engineer](https://learn.microsoft.com/en-us/training/browse/?roles=security-engineer&amp;resource_type=learning%20path)
- Subject 

[Security](https://learn.microsoft.com/en-us/training/browse/?subje
[… page excerpt shortened …]

**Fetched page evidence:**

![](/en-us/training/achievements/generic-trophy.svg)

# Implement security for Azure SQL databases

- Learning Path
- 3 Modules

## At a glance

- Level 

[Intermediate](/en-us/training/browse/?levels=intermediate&amp;resource_type=learning%20path)
- Skill 

&nbsp;
- Product 

[Azure](/en-us/training/browse/?products=azure&amp;resource_type=learning%20path)[Azure SQL Database](/en-us/training/browse/?products=azure-sql-database&amp;resource_type=learning%20path)[Azure SQL Managed Instance](/en-us/training/browse/?products=azure-sql-managed-instance&amp;resource_type=learning%20path)[Microsoft Defender](/en-us/training/browse/?products=microsoft-defender&amp;resource_type=learning%20path)
- Role 

[Security Engineer](/en-us/training/browse/?roles=security-engineer&amp;resource_type=learning%20path)
- Subject 

[Security](/en-us/training/browse/?subjects=security&amp;resource_type=learning%20path)[Cloud security](/en-us/training/browse/?subjects=cloud-security&amp;resource_type=learning%20path)[Databases](/en-us/training/browse/?subjects=databases&amp;resource_type=learning%20path)

Implement end-to-end security for Azure SQL Database and SQL Managed Instance. Configure Entra ID authentication with managed identity access, deploy private endpoints, and apply encryption and access controls to protect sensitive financial data. Establish compliant audit trails and enable Microsoft Defender for Databases to detect SQL injection, anomalous access, and vulnerability exposures.

## Prerequisites

- Familiarity with Microsoft Entra ID and Azure role-based access control (RBAC)
- Understanding of Azure networking concepts including virtual networks, subnets, and private endpoints
- Familiarity with Azure Key Vault at a conceptual level
- Understanding of Microsoft Defender for Cloud at a conceptual level

## Get started with Azure

Choose the Azure account that's right for you. Pay as you go or try Azure free for up to 30 days. [Sign up.](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)

**Achievement Code**

Would you like to request an achievement code?

## Modules in this learning path

[![](/en-us/training/achievements/generic-badge.svg)](../../modules/configure-azure-sql-platform-security/)

![](/en-us/training/achievements/generic-badge.svg)

[Configure platform-level security for A
[… page excerpt shortened …]



**Additional MCP search:** Azure SQL Database managed instance auditing configure destination

**Additional fetched source:** Configure Auditing for Azure SQL Database and SQL Managed Instance - Training — https://learn.microsoft.com/en-us/training/modules/configure-azure-sql-auditing/

**Search evidence:**

![](https://learn.microsoft.com/en-us/training/achievements/generic-badge.svg)

# Configure auditing for Azure SQL Database and SQL Managed Instance

- Module
- 7 Units

 Intermediate 

 Security Engineer 

 Azure 

 Azure SQL Database 

 Azure SQL Managed Instance 

 Azure Monitor 

Configure audit logging for Azure SQL Database and SQL Managed Instance to create tamper-resistant compliance records. Set audit action groups, route logs to Azure Monitor, Event Hubs, and immutable blob storage, and configure SQL Managed Instance–specific auditing to meet financial regulatory audit requirements.

## Learning objectives

After completing this module, you'll be able to:

- Describe Azure SQL auditing capabilities and select appropriate audit action groups
- Configure audit log destinations for Azure SQL Database
- Configure auditing for SQL Managed Instance
- Design a compliant audit strategy using multiple log destinations

## Prerequisites

- Familiarity with Microsoft Entra ID and Azure role-based access control (RBAC)
- Understanding of Azure Monitor and Log Analytics at a conceptual level
- Completion of Configure platform-level security for Azure SQL or equivalent experience

## Get started with Azure

Choose the Azure account that's right for you. Pay as you go or try Azure free for up to 30 days. [Sign up.](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)

- [Introduction](https://learn.microsoft.com/training/modules/configure-azure-sql-auditing/1-introduction)
- [Describe Azure SQL auditing capab

**Fetched page evidence:**

![](/en-us/training/achievements/generic-badge.svg)

# Configure auditing for Azure SQL Database and SQL Managed Instance

- Module
- 7 Units

 Intermediate 

 Security Engineer 

 Azure 

 Azure SQL Database 

 Azure SQL Managed Instance 

 Azure Monitor 

Configure audit logging for Azure SQL Database and SQL Managed Instance to create tamper-resistant compliance records. Set audit action groups, route logs to Azure Monitor, Event Hubs, and immutable blob storage, and configure SQL Managed Instance–specific auditing to meet financial regulatory audit requirements.

## Learning objectives

After completing this module, you'll be able to:

- Describe Azure SQL auditing capabilities and select appropriate audit action groups
- Configure audit log destinations for Azure SQL Database
- Configure auditing for SQL Managed Instance
- Design a compliant audit strategy using multiple log destinations

## Prerequisites

- Familiarity with Microsoft Entra ID and Azure role-based access control (RBAC)
- Understanding of Azure Monitor and Log Analytics at a conceptual level
- Completion of Configure platform-level security for Azure SQL or equivalent experience

## Get started with Azure

Choose the Azure account that's right for you. Pay as you go or try Azure free for up to 30 days. [Sign up.](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)

- [Introduction](1-introduction)
- [Describe Azure SQL auditing capabilities](2-describe-azure-sql-auditing-capabilities)
- [Configure audit destinations for Azure SQL Database](3-configure-audit-destinations)
- [Configure auditing for SQL Managed Instance](4-configure-auditing-sql-managed-instance)
- [Design a compliant audit strategy](5-design-compliant-audit-strategy)
- [Knowledge check](6-knowledge-check)
- [Summary](7-summary)

Take the module assessment

 Module Assessment Results

Assess your understanding of this module. Sign in and answer all questions correctly to earn a pass designation on your profile.

Start

### 2.7 Configure Defender for Databases protection across Azure database services

**Skill group:** Implement security for databases

**Microsoft Docs Search query:** Microsoft Learn Configure Defender for Databases protection across Azure database services Implement security for databases

**Verified source:** Implement Microsoft Defender for Databases - Training — https://learn.microsoft.com/en-us/training/modules/implement-defender-databases/

**Search evidence:**

![](https://learn.microsoft.com/en-us/training/achievements/generic-badge.svg)

# Implement Microsoft Defender for Databases

- Module
- 8 Units

 Intermediate 

 Security Engineer 

 Azure 

 Azure SQL Database 

 Azure SQL Managed Instance 

 Microsoft Defender 

Enable Microsoft Defender for Databases to detect SQL injection, anomalous query patterns, and vulnerability exposures across Azure SQL services. Enable protection at subscription scope using Azure Policy, configure vulnerability assessment baselines, and route security alerts to the security operations team.

## Learning objectives

After completing this module, you'll be able to:

- Describe Microsoft Defender for Databases plans and threat detection capabilities
- Enable Defender for Azure SQL Databases at subscription scope
- Enable Defender for open-source relational databases
- Configure vulnerability assessment to establish security baselines for Azure SQL
- Configure alert routing to deliver Defender detections to the security operations team

## Prerequisites

- Familiarity with Mi
[… page excerpt shortened …]

**Fetched page evidence:**

![](/en-us/training/achievements/generic-badge.svg)

# Implement Microsoft Defender for Databases

- Module
- 8 Units

 Intermediate 

 Security Engineer 

 Azure 

 Azure SQL Database 

 Azure SQL Managed Instance 

 Microsoft Defender 

Enable Microsoft Defender for Databases to detect SQL injection, anomalous query patterns, and vulnerability exposures across Azure SQL services. Enable protection at subscription scope using Azure Policy, configure vulnerability assessment baselines, and route security alerts to the security operations team.

## Learning objectives

After completing this module, you'll be able to:

- Describe Microsoft Defender for Databases plans and threat detection capabilities
- Enable Defender for Azure SQL Databases at subscription scope
- Enable Defender for open-source relational databases
- Configure vulnerability assessment to establish security baselines for Azure SQL
- Configure alert routing to deliver Defender detections to the security operations team

## Prerequisites

- Familiarity with Microsoft Defender for Cloud at a conceptual level
- Understanding of Azure subscription and resource management
- Completion of Configure platform-level security for Azure SQL or equivalent experience

## Get started with Azure

Choose the Azure account that's right for you. Pay as you go or try Azure free for up to 30 days. [Sign up.](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)

- [Introduction](1-introduction)
- [Explore Microsoft Defender for Databases capabilities](2-explore-defender-databases-capabilities)
- [Enable Defender for Azure SQL Databases at subscription scope](3-enable-defender-azure-sql-databases)
- [Enable Defender for open-source relational databases](4-enable-defender-open-source-databases)
- [Configure vulnerability assessment](5-configure-vulnerability-assessment)
- [Configure alert routing and validate coverage](6-configure-alert-routing-validate-coverage)
- [Knowledge check](7-knowledge-check)
- [Summary](8-summary)

Take the module assessment

 Module Assessment Results

Assess your understanding of this module. Sign in and answer all questions correctly to earn a pass designation on your profile.

Start


### 2.8 Implement and manage network security groups (NSGs) and application security groups (ASGs)

**Skill group:** Implement security for Azure network services

**Microsoft Docs Search query:** Microsoft Learn Implement and manage network security groups (NSGs) and application security groups (ASGs) Implement security for Azure network services

**Verified source:** Network security groups and application security groups (modernize) — https://learn.microsoft.com/en-us/azure/networking/design-guide/network-application-security-groups

**Search evidence:**

# Network security groups and application security groups (modernize)
## Prerequisites
Before you implement NSGs and ASGs, make sure you have:
1. **A virtual network with subnets:** NSGs attach to subnets or NICs within a virtual network. See [Virtual networks and subnets](https://learn.microsoft.com/azure/networking/design-guide/vnets-subnets) for planning guidance.
2. **An IP addressing plan:** NSG rules reference IP addresses and ranges. An IP plan ensures you can write precise rules. See [IP address planning](https://learn.microsoft.com/azure/networking/design-guide/ip-planning) for guidance.
3. **A list of required traffic flows:** Document which resources need to communicate, on which ports, and in which direction before writing rules.
## Security considerations
Important
**Default-deny is the correct posture.** The default inbound rules in Azure deny all internet traffic that isn't explicitly allowed. Don't weaken this posture by creating broad allow rules.
### Never allow 0.0.0.0/0 on administrative ports
Caution
Never create an NSG rule that allows inbound traffic from `0.0.
[… page excerpt shortened …]

**Fetched page evidence:**

# Network security groups and application security groups

This article explains how to control network traffic in Azure virtual networks by using network security groups (NSGs) for traffic filtering. It also covers application security groups (ASGs) for logical grouping of network interfaces.

## What this article covers

Network security groups let you filter inbound and outbound traffic for resources in an Azure virtual network. Application security groups let you group network interfaces by role. Write NSG rules that reference logical groups instead of individual IP addresses.

## Who needs this article

Read this article if you:

- Deploy any resource that connects to an Azure virtual network.
- Need to control the traffic that flows between subnets, virtual machines, or Azure services.
- Want to simplify rule management for environments where VMs scale frequently or IP addresses change.
- Are building a security baseline for a new Azure workload.

::: zone pivot="lift-shift"

**Lift-and-shift focus:** Recreate your on-premises firewall and segmentation rules as NSGs between subnets, mirroring the tier-to-tier flows your applications already use.

::: zone-end

::: zone pivot="modernize"

**Modernize focus:** Use application security groups to express rules by workload role instead of IP address, and pair subnet NSGs with a hub firewall and user-defined routes that force inspected egress.

::: zone-end

::: zone pivot="cross-cloud"

**Cross-cloud focus:** Mirror the security group rules from AWS and Google Cloud into Azure NSGs so traffic policy stays consistent as workloads move between clouds.

::: zone-end

## Azure services and features

The following table describes the services and features used for network traffic filtering in Azure virtual networks.

| Service or feature | What it provides | When to use it |
| --- | --- | --- |
| **Network security group (NSG)** | A set of inbound and outbound security rules applied to a subnet or network interface. Rules are evaluated by priority: lowest number wins. | Control traffic at the subnet or individual VM level. Apply to every workload that uses a virtual network. |
| **Application security group (ASG)** | A logical grouping of network interfaces. Use ASGs as source or destination in NSG rules instead of IP addresses. | You have multiple VMs that serve the sam
[… page excerpt shortened …]


### 2.9 Implement and configure network access policies by using Azure Virtual Network Manager

**Skill group:** Implement security for Azure network services

**Microsoft Docs Search query:** Microsoft Learn Implement and configure network access policies by using Azure Virtual Network Manager Implement security for Azure network services

**Verified source:** Common use cases for Azure Virtual Network Manager — https://learn.microsoft.com/en-us/azure/virtual-network-manager/concept-use-cases

**Search evidence:**

# Common use cases for Azure Virtual Network Manager
## Security
By using Azure Virtual Network Manager, you can create [security admin rules](https://learn.microsoft.com/azure/virtual-network-manager/concept-security-admins) to enforce security policies across virtual networks in your organization. Security admin rules take precedence over network security group (NSG) rules. For details on how Azure Virtual Network Manager evaluates security admin rules against NSGs, see [Security admin rules](https://learn.microsoft.com/azure/virtual-network-manager/concept-security-admins#how-security-admin-rules-and-network-security-groups-nsgs-are-evaluated).
Common uses include:
1. Standard rules that must be applied and enforced on all existing virtual networks and newly created virtual networks.
2. Security rules that can't be modified and enforce organizational-level rules.
3. Enforced security protection to prevent users from opening high-risk ports.
4. Default rules for everyone in the organization so administrators can prevent security threats caused by misconfiguration or unintended gaps
[… page excerpt shortened …]

**Fetched page evidence:**

# Common use cases for Azure Virtual Network Manager

Learn about use cases for Azure Virtual Network Manager, including managing the connectivity of virtual networks, helping to secure network traffic, and routing traffic among your network resources.

## Connectivity configuration

You can use a connectivity configuration to create various network topologies based on your network needs. You create a connectivity configuration by adding new or existing virtual networks into [network groups](concept-network-groups) and creating a topology that meets your needs. A connectivity configuration offers two topology options: mesh and hub-and-spoke. You can also create a hub-and-spoke topology with direct connectivity between spoke virtual networks.

### Mesh topology

When you deploy a [mesh topology](concept-connectivity-configuration), all virtual networks have direct connectivity with each other. They don't need to go through other hops on the network to communicate. A mesh topology is useful when all the virtual networks need to communicate directly with each other.

One common scenario is to mesh specific spoke virtual networks to boost latency and throughput. You don't have to mesh all the spoke virtual networks. You can also mesh spoke virtual networks connected to Virtual WAN hubs, allowing for direct communication and improved latency while still using the hubs to communicate with other virtual networks.

### Hub-and-spoke topology

We recommend a [hub-and-spoke topology](concept-connectivity-configuration#hub-and-spoke-topology) when you're deploying central infrastructure services in a hub virtual network that are shared by spoke virtual networks. This topology can be more efficient than having these common components in all spoke virtual networks.

### Hub-and-spoke topology with direct connectivity

A hub-and-spoke topology with direct connectivity combines the two preceding topologies. We recommend it when you have common central infrastructure in the hub, and you want direct communication between all spokes. [Direct connectivity](concept-connectivity-configuration#enable-direct-connectivity) helps you reduce the latency that extra network hops cause when they're going through a hub.

### Maintaining a virtual network topology

When you make changes to your infrastructure, Azure Virtual Network Manager automatically maintains t
[… page excerpt shortened …]


### 2.10 Configure security for an Azure Virtual WAN

**Skill group:** Implement security for Azure network services

**Microsoft Docs Search query:** Microsoft Learn Configure security for an Azure Virtual WAN Implement security for Azure network services

**Verified source:** Secure your Azure Virtual WAN deployment — https://learn.microsoft.com/en-us/azure/virtual-wan/secure-virtual-wan

**Search evidence:**

# Secure your Azure Virtual WAN deployment
## Network security
6. **Configure routing intent for centralized inspection**: Use routing intent and routing policies to automatically route internet-bound traffic and private traffic through Azure Firewall, eligible Network Virtual Appliances, or software as a service (SaaS) security solutions deployed in the virtual hub. Each hub can have one internet traffic routing policy and one private traffic routing policy, each with a single next hop resource. Private traffic routing policies can inspect branch-to-branch, branch-to-virtual network, virtual network-to-branch, and inter-hub traffic. For more information, see [Configure Virtual WAN Hub routing intent and routing policies](https://learn.microsoft.com/azure/virtual-wan/how-to-routing-policies).
7. **Implement network segmentation with routing policies**: Use Virtual WAN's custom routing capabilities to implement network segmentation and control traffic flow between different network segments. Configure route tables, routing policies, and propagation labels to ensure that traffic flows
[… page excerpt shortened …]

**Fetched page evidence:**

# Secure your Azure Virtual WAN deployment

Azure Virtual WAN is a networking service that brings many networking, security, and routing functionalities together to provide a single operational interface. Virtual WAN helps organizations connect and secure branch offices, remote users, and Azure resources through a global transit network architecture. When deploying Virtual WAN for mission-critical connectivity, implement comprehensive security controls to protect your network infrastructure and data in transit.

This article provides security recommendations for Azure Virtual WAN.

The security recommendations in this article implement Zero Trust principles: "Verify explicitly", "Use least privilege access", and "Assume breach". For comprehensive Zero Trust guidance, see the [Zero Trust Guidance Center](/en-us/security/zero-trust/).

## Network security

Network security for Virtual WAN focuses on protecting data in transit, securing connectivity between on-premises and cloud resources, and implementing proper traffic inspection and segmentation for all network communications.

- **Choose Standard Virtual WAN for secure transit scenarios**: Use Standard Virtual WAN when your deployment requires User VPN, ExpressRoute, inter-hub transit, virtual network-to-virtual network transit, Azure Firewall, or Network Virtual Appliances. Basic Virtual WAN supports site-to-site VPN only. You can upgrade from Basic to Standard but can't revert from Standard to Basic. For more information, see [What is Azure Virtual WAN?](virtual-wan-about#basicstandard)
- **Configure IPsec over ExpressRoute with Virtual WAN**: Use an IPsec/IKE VPN connection over ExpressRoute private peering to secure data between on-premises networks and Azure virtual networks. This configuration provides encrypted transit without requiring traffic to traverse the public internet or use public IP addresses. For more information, see [ExpressRoute encryption: IPsec over ExpressRoute for Virtual WAN](vpn-over-expressroute).
- **Configure secure site-to-site VPN connections**: Implement IPsec VPN connections with strong encryption protocols for site-to-site connectivity. Virtual WAN supports custom IPsec policies that let you configure IKE/IPsec encryption, integrity, DH group, PFS group, and SA lifetime settings. For more information, see [Default policies for IPsec connectivity](virtual-wan-
[… page excerpt shortened …]


### 2.11 Implement and configure security for virtual private network (VPN) connections

**Skill group:** Implement security for Azure network services

**Microsoft Docs Search query:** Microsoft Learn Implement and configure security for virtual private network (VPN) connections Implement security for Azure network services

**Verified source:** Network Security — https://learn.microsoft.com/en-us/security/benchmark/azure/mcsb-v2-network-security

**Search evidence:**

# Network Security
## NS-2: Secure cloud native services with network controls
Private connectivity eliminates public internet exposure for cloud services by establishing direct network paths within your virtual infrastructure. Private Link creates private endpoints with dedicated IP addresses inside your virtual networks, ensuring traffic to cloud services never traverses the public internet while maintaining DNS-based access patterns. This approach significantly reduces attack surface and prevents data exfiltration through publicly accessible endpoints.
Implement private connectivity for cloud services through these steps:
1. **Deploy private endpoints for supported services:** Create [private endpoints](https://learn.microsoft.com/en-us/azure/private-link/private-endpoint-overview) within your virtual network for Azure resources [supporting Private Link](https://learn.microsoft.com/en-us/azure/private-link/availability) (e.g., Azure Storage, Azure SQL Database, Azure Key Vault), establishing private IP addresses (e.g., 10.0.2.4) accessible only from your VNet.
2. **Configure priva
[… page excerpt shortened …]

**Fetched page evidence:**

# Network Security

Note

This article contains recommended guidance and is not intended to serve as a certification standard, compliance attestation, or statement of required controls. The content was last reviewed on December 1, 2025, and might not reflect the latest developments in network security and segmentation practices.

Network security protects cloud workloads from threats like unauthorized access, data breaches, and service disruption by controlling traffic at multiple boundaries. Unlike traditional perimeter-focused defenses, modern cloud environments demand defense-in-depth strategies with segmentation, private connectivity, and edge protection to address dynamic attack surfaces including exposed services, lateral movement pathways, and command-and-control channels. Organizations implementing comprehensive network controls maintain secure-by-default environments, while those neglecting these controls face unrestricted lateral movement and prolonged exposure to threats.

Here are the three core pillars of the Network Security security domain.

**Secure network boundaries:** Enforce strict controls at network edges and between segments through multi-layered defense-in-depth incorporating firewalls, DDoS protection, web application firewalls, and private connectivity, following the principle of least privilege to deny unauthorized traffic by default.

Related controls:

- NS-2: Secure cloud native services with network controls
- NS-3: Deploy firewall at the edge of enterprise network
- NS-5: Deploy DDoS protection
- NS-6: Deploy web application firewall
- NS-9: Connect on-premises or cloud network privately

**Apply network isolation:** Divide networks into isolated segments aligned with enterprise segmentation strategy and risk levels to limit threat spread, reduce attack surface, and prevent unauthorized lateral movement.

Related controls:

- NS-1: Establish network segmentation boundaries

**Monitor and respond:** Maintain continuous visibility into network activity through comprehensive monitoring, intrusion detection, and protocol security to identify suspicious behavior, policy violations, and active threats rapidly.

Related controls:

- NS-4: Deploy intrusion detection/intrusion prevention systems (IDS/IPS)
- NS-8: Detect and disable insecure services and protocols
- NS-10: Ensure Domain Name System (DNS)
[… page excerpt shortened …]



**Supplemental fetched source:** About Point-to-Site VPN — https://learn.microsoft.com/en-us/azure/vpn-gateway/point-to-site-about

**Fetched page evidence:**

# About Point-to-Site VPN

A Point-to-Site (P2S) VPN gateway connection lets you create a secure connection to your virtual network from an individual client computer. A P2S connection is established by starting it from the client computer. This solution is useful for telecommuters who want to connect to Azure virtual networks from a remote location, such as from home or a conference. P2S VPN is also a useful solution to use instead of site-to-site (S2S) VPN when you have only a few clients that need to connect to a virtual network. Point-to-site configurations require a **route-based** VPN type.

## What protocol does P2S use?

Point-to-site VPN can use one of the following protocols:

- **OpenVPN® Protocol**, an SSL/TLS based VPN protocol. A TLS VPN solution can penetrate firewalls, since most firewalls open TCP port 443 outbound, which TLS uses. Use OpenVPN to connect from Android, iOS (versions 11.0 and above), Windows, Linux, and Mac devices (macOS versions 13.0 and above). Supported versions are TLS 1.2 and TLS 1.3 based on TLS handshake.
- **Secure Socket Tunneling Protocol (SSTP)**, a proprietary TLS-based VPN protocol. A TLS VPN solution can penetrate firewalls, since most firewalls open TCP port 443 outbound, which TLS uses. SSTP is only supported on Windows devices.
- **IKEv2 VPN**, a standards-based IPsec VPN solution. Use IKEv2 VPN to connect from Mac devices (macOS versions 13.0 and above).

P2S VPN gateways support IPv6 with IKEv2 and OpenVPN. P2S VPN gateways don't support IPv6 with SSTP.

## How are P2S VPN clients authenticated?

Before Azure accepts a P2S VPN connection, the user has to be authenticated first. There are three authentication types that you can select when you configure your P2S gateway. The options are:

- Certificate
- Microsoft Entra ID
- RADIUS and Active Directory Domain Server

You can select multiple authentication types for your P2S gateway configuration. If you select multiple authentication types, the VPN client you use must be supported by at least one authentication type and corresponding tunnel type. For example, if you select "IKEv2 and OpenVPN" for tunnel types, and "Microsoft Entra ID and Radius" or "Microsoft Entra ID and Azure Certificate" for authentication type, Microsoft Entra ID will only use the OpenVPN tunnel type since it's not supported by IKEv2.

The following table shows authentication mechanisms that are compatible with selected tunnel types. Each mechanism requires corr

### 2.12 Implement and configure Microsoft Entra Private Access

**Skill group:** Implement security for Azure network services

**Microsoft Docs Search query:** Microsoft Learn Implement and configure Microsoft Entra Private Access Implement security for Azure network services

**Verified source:** Implement Network Security Controls in Azure - Training — https://learn.microsoft.com/en-us/training/paths/implement-network-security-controls-azure/

**Search evidence:**

![](https://learn.microsoft.com/en-us/training/achievements/generic-trophy.svg)

# Implement network security controls in Azure

- Learning Path
- 4 Modules

## At a glance

- Level 

[Intermediate](https://learn.microsoft.com/en-us/training/browse/?levels=intermediate&amp;resource_type=learning%20path)
- Skill 

&nbsp;
- Product 

[Azure](https://learn.microsoft.com/en-us/training/browse/?products=azure&amp;resource_type=learning%20path)[Azure Virtual Network](https://learn.microsoft.com/en-us/training/browse/?products=azure-virtual-network&amp;resource_type=learning%20path)[Azure Firewall](https://learn.microsoft.com/en-us/training/browse/?products=azure-firewall&amp;resource_type=learning%20path)[Azure VPN Gateway](https://learn.microsoft.com/en-us/training/browse/?products=azure-vpn-gateway&amp;resource_type=learning%20path)[Azure Private Link](https://learn.microsoft.com/en-us/training/browse/?products=azure-private-link&amp;resource_type=learning%20path)[Microsoft Entra ID](https://learn.microsoft.com/en-us/training/browse/?products=entra-id&amp;resource_type=l
[… page excerpt shortened …]

**Fetched page evidence:**

![](/en-us/training/achievements/generic-trophy.svg)

# Implement network security controls in Azure

- Learning Path
- 4 Modules

## At a glance

- Level 

[Intermediate](/en-us/training/browse/?levels=intermediate&amp;resource_type=learning%20path)
- Skill 

&nbsp;
- Product 

[Azure](/en-us/training/browse/?products=azure&amp;resource_type=learning%20path)[Azure Virtual Network](/en-us/training/browse/?products=azure-virtual-network&amp;resource_type=learning%20path)[Azure Firewall](/en-us/training/browse/?products=azure-firewall&amp;resource_type=learning%20path)[Azure VPN Gateway](/en-us/training/browse/?products=azure-vpn-gateway&amp;resource_type=learning%20path)[Azure Private Link](/en-us/training/browse/?products=azure-private-link&amp;resource_type=learning%20path)[Microsoft Entra ID](/en-us/training/browse/?products=entra-id&amp;resource_type=learning%20path)
- Role 

[Security Engineer](/en-us/training/browse/?roles=security-engineer&amp;resource_type=learning%20path)
- Subject 

[Security](/en-us/training/browse/?subjects=security&amp;resource_type=learning%20path)[Cloud security](/en-us/training/browse/?subjects=cloud-security&amp;resource_type=learning%20path)[Networking](/en-us/training/browse/?subjects=networking&amp;resource_type=learning%20path)

Implement defense-in-depth network security controls in Azure. Segment workloads and enforce least-privilege access using NSGs, ASGs, and Azure Virtual Network Manager. Inspect and control traffic centrally with Azure Firewall. Harden remote and hybrid connectivity and replace broad VPN access with Zero Trust application-level access using Microsoft Entra Private Access. Eliminate public exposure of PaaS and AI services using private endpoints and Azure Private Link.

## Prerequisites

- Familiarity with Azure virtual networks, subnets, and basic networking concepts
- Experience deploying and configuring Azure resources in the Azure portal (AZ-104 level)
- Basic understanding of network security concepts such as firewalls, encryption, and access control
- Familiarity with Microsoft Entra ID and Azure role-based access control (RBAC) at a conceptual level

## Get started with Azure

Choose the Azure account that's right for you. Pay as you go or try Azure free for up to 30 days. [Sign up.](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msf
[… page excerpt shortened …]



**Additional MCP search:** Microsoft Entra Private Access overview private applications conditional access

**Additional fetched source:** Apply Conditional Access policies to Private Access apps — https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-target-resource-private-access-apps

**Search evidence:**

# Apply Conditional Access policies to Private Access apps
## Overview
Applying Conditional Access policies to your Microsoft Entra Private Access apps is a powerful way to enforce security policies for your internal, private resources. You can apply Conditional Access policies to your Quick Access and Private Access apps from Global Secure Access.
This article describes how to apply Conditional Access policies to your Quick Access and Private Access apps.
## Prerequisites
1. Administrators who interact with **Global Secure Access**features must have one or more of the following role assignments depending on the tasks they're performing.
1.1. The [Global Secure Access Administrator role](https://learn.microsoft.com/en-us/azure/active-directory/roles/permissions-reference) role to manage the Global Secure Access features.
1.2. The [Conditional Access Administrator](https://learn.microsoft.com/en-us/azure/active-directory/roles/permissions-reference#conditional-access-administrator) to create and interact with Conditional Access policies.
2. You need to have configured Quick Access or Private Access.
3. The product requires licensing. For details, see the licensing section of [What is Global Secure Access](https://learn.microsoft.com/entra/global-secure-access/overview-what-is-global-secure-access). If needed, you can [purchase licenses or get trial licenses](https://aka.ms/azureadlicense).
### Known limitations
For detailed information about known issues and limitations, see [Known limitations for Global Secure Access](https://learn.microsoft.com/entra/global-secure-access/r

**Fetched page evidence:**

# Apply Conditional Access policies to Private Access apps

## Overview

Applying Conditional Access policies to your Microsoft Entra Private Access apps is a powerful way to enforce security policies for your internal, private resources. You can apply Conditional Access policies to your Quick Access and Private Access apps from Global Secure Access.

This article describes how to apply Conditional Access policies to your Quick Access and Private Access apps.

## Prerequisites

- Administrators who interact with **Global Secure Access**features must have one or more of the following role assignments depending on the tasks they're performing.
    - The [Global Secure Access Administrator role](/en-us/azure/active-directory/roles/permissions-reference) role to manage the Global Secure Access features.
    - The [Conditional Access Administrator](/en-us/azure/active-directory/roles/permissions-reference#conditional-access-administrator) to create and interact with Conditional Access policies.
- You need to have configured Quick Access or Private Access.
- The product requires licensing. For details, see the licensing section of [What is Global Secure Access](overview-what-is-global-secure-access). If needed, you can [purchase licenses or get trial licenses](https://aka.ms/azureadlicense).

### Known limitations

For detailed information about known issues and limitations, see [Known limitations for Global Secure Access](reference-current-known-limitations).

## Conditional Access and Global Secure Access

You can create a Conditional Access policy for your Quick Access or Private Access apps from Global Secure Access. Starting the process from Global Secure Access automatically adds the selected app as the **Target resource** for the policy. All you need to do is configure the policy settings.

1. Sign in to the [Microsoft Entra admin center](https://entra.microsoft.com) as at least a [Conditional Access Administrator](/en-us/azure/active-directory/roles/permissions-reference#conditional-access-administrator).
2. Browse to **Global Secure Access** &gt; **Applications** &gt; **Enterprise applications.**
3. Select an application from the list.

    ![Screenshot that shows the Enterprise applications details.](media/how-to-target-resource-private-access-apps/enterprise-apps.png)
4. Select **Conditional Access** from the side menu. Any existing Conditional Access policies appear in a list.
5. Select **New policy**. The selected app a

### 2.13 Configure Azure private endpoints to secure access to Azure platform as a service (PaaS) resources

**Skill group:** Implement security for Azure network services

**Microsoft Docs Search query:** Microsoft Learn Configure Azure private endpoints to secure access to Azure platform as a service (PaaS) resources Implement security for Azure network services

**Verified source:** Network Security — https://learn.microsoft.com/en-us/security/benchmark/azure/mcsb-v2-network-security

**Search evidence:**

# Network Security
## NS-2: Secure cloud native services with network controls
1. **Create and associate resources:** Establish a [network security perimeter](https://learn.microsoft.com/en-us/azure/private-link/network-security-perimeter-concepts) and add [supported PaaS resources](https://learn.microsoft.com/en-us/azure/private-link/network-security-perimeter-concepts#onboarded-private-link-resources) (Azure Storage, SQL Database, Key Vault, Event Hubs, Cosmos DB) through resource associations, enabling intra-perimeter communication where associated resources can freely communicate.
2. **Configure access modes and rules:** Start with Transition mode to understand access patterns before transitioning to Enforced mode for maximum protection. Define explicit inbound and outbound access rules using IP addresses, subscriptions, or FQDNs to control traffic outside the perimeter while maintaining default-deny posture.
3. **Enable monitoring and Private Link integration:** Configure [diagnostic logs](https://learn.microsoft.com/en-us/azure/private-link/network-security-perimeter-diagnostic
[… page excerpt shortened …]

**Fetched page evidence:**

# Network Security

Note

This article contains recommended guidance and is not intended to serve as a certification standard, compliance attestation, or statement of required controls. The content was last reviewed on December 1, 2025, and might not reflect the latest developments in network security and segmentation practices.

Network security protects cloud workloads from threats like unauthorized access, data breaches, and service disruption by controlling traffic at multiple boundaries. Unlike traditional perimeter-focused defenses, modern cloud environments demand defense-in-depth strategies with segmentation, private connectivity, and edge protection to address dynamic attack surfaces including exposed services, lateral movement pathways, and command-and-control channels. Organizations implementing comprehensive network controls maintain secure-by-default environments, while those neglecting these controls face unrestricted lateral movement and prolonged exposure to threats.

Here are the three core pillars of the Network Security security domain.

**Secure network boundaries:** Enforce strict controls at network edges and between segments through multi-layered defense-in-depth incorporating firewalls, DDoS protection, web application firewalls, and private connectivity, following the principle of least privilege to deny unauthorized traffic by default.

Related controls:

- NS-2: Secure cloud native services with network controls
- NS-3: Deploy firewall at the edge of enterprise network
- NS-5: Deploy DDoS protection
- NS-6: Deploy web application firewall
- NS-9: Connect on-premises or cloud network privately

**Apply network isolation:** Divide networks into isolated segments aligned with enterprise segmentation strategy and risk levels to limit threat spread, reduce attack surface, and prevent unauthorized lateral movement.

Related controls:

- NS-1: Establish network segmentation boundaries

**Monitor and respond:** Maintain continuous visibility into network activity through comprehensive monitoring, intrusion detection, and protocol security to identify suspicious behavior, policy violations, and active threats rapidly.

Related controls:

- NS-4: Deploy intrusion detection/intrusion prevention systems (IDS/IPS)
- NS-8: Detect and disable insecure services and protocols
- NS-10: Ensure Domain Name System (DNS)
[… page excerpt shortened …]



**Additional MCP search:** Azure private endpoint private DNS public network access

**Additional fetched source:** Private endpoints and DNS for virtual networks in Azure Container Apps environments — https://learn.microsoft.com/en-us/azure/container-apps/private-endpoints-with-dns

**Search evidence:**

# Private endpoints and DNS for virtual networks in Azure Container Apps environments
## Considerations
1. To use a private endpoint, you must disable [public network access](https://learn.microsoft.com/azure/container-apps/networking#public-network-access). By default, public network access is enabled, which means private endpoints are disabled.
2. To use a private endpoint with a custom domain and an *apex domain* as the *hostname record type*, you must configure a private DNS zone with the same name as your public DNS. In the record set, configure your private endpoint's private IP address instead of the Container Apps environment's IP address. When you configure your custom domain with CNAME, the setup is unchanged. For more information, see [Set up a custom domain with an existing certificate](https://learn.microsoft.com/azure/container-apps/custom-domains-certificates).
3. Your private endpoint's virtual network can be separate from the virtual network that you integrated with your container app.
4. You can add a private endpoint to both new and existing workload profile environments.
To connect to your container apps through a private endpoint, you must configure a private DNS zone.
| Service | Subresource | Private DNS zone name| 
|  --- | --- | ---  |
| Azure Container Apps (`Microsoft.App/ManagedEnvironments`) | `managedEnvironment` | `privatelink.{regionName}.azurecontainerapps.io` |

You can also [use private endpoints with a private connection to Azure Front Door](https://learn.microsoft.com/azure/container-apps/how-to-integrate-with-azure-front-door) in place 

**Fetched page evidence:**

# Private endpoints and DNS for virtual networks in Azure Container Apps environments

Azure private endpoints enable clients located in your private network to securely connect to your Azure Container Apps environment through Azure Private Link. A Private Link connection eliminates exposure to the public internet. Private endpoints use a private IP address in your Azure virtual network address space and are typically configured with a private DNS zone.

Private endpoints are supported for both Consumption and Dedicated plans in workload profile environments.

## Billing

Private endpoints incur additional charges. When you enable a private endpoint in Container Apps, you're billed for both:

- The [Private Link resource](https://azure.microsoft.com/pricing/details/private-link/).
- The dedicated private endpoint infrastructure for Container Apps. It appears as a separate **Dedicated Plan Management** charge and applies to both Consumption and Dedicated plans.

## How-to articles

- To learn more about how to configure private endpoints in Container Apps, see [Use a private endpoint with an Azure Container Apps environment](how-to-use-private-endpoint).
- Private Link connectivity with Azure Front Door is supported for Container Apps. For more information, see [Create a private link with Azure Front Door](how-to-integrate-with-azure-front-door).

## Considerations

- To use a private endpoint, you must disable [public network access](networking#public-network-access). By default, public network access is enabled, which means private endpoints are disabled.
- To use a private endpoint with a custom domain and an *apex domain* as the *hostname record type*, you must configure a private DNS zone with the same name as your public DNS. In the record set, configure your private endpoint's private IP address instead of the Container Apps environment's IP address. When you configure your custom domain with CNAME, the setup is unchanged. For more information, see [Set up a custom domain with an existing certificate](custom-domains-certificates).
- Your private endpoint's virtual network can be separate from the virtual network that you integrated with your container app.
- You can add a private endpoint to both new and existing workload profile environments.

To connect to your container apps through a private endpoint, you must configure a private DNS zone.

| Service | Subresource | Private DNS zone name |
| --- | --- | --- |
| Azure 

### 2.14 Configure Azure Private Link services to secure access to network resources

**Skill group:** Implement security for Azure network services

**Microsoft Docs Search query:** Microsoft Learn Configure Azure Private Link services to secure access to network resources Implement security for Azure network services

**Verified source:** Network Security — https://learn.microsoft.com/en-us/security/benchmark/azure/mcsb-v2-network-security

**Search evidence:**

# Network Security
## NS-2: Secure cloud native services with network controls
1. **Create and associate resources:** Establish a [network security perimeter](https://learn.microsoft.com/en-us/azure/private-link/network-security-perimeter-concepts) and add [supported PaaS resources](https://learn.microsoft.com/en-us/azure/private-link/network-security-perimeter-concepts#onboarded-private-link-resources) (Azure Storage, SQL Database, Key Vault, Event Hubs, Cosmos DB) through resource associations, enabling intra-perimeter communication where associated resources can freely communicate.
2. **Configure access modes and rules:** Start with Transition mode to understand access patterns before transitioning to Enforced mode for maximum protection. Define explicit inbound and outbound access rules using IP addresses, subscriptions, or FQDNs to control traffic outside the perimeter while maintaining default-deny posture.
3. **Enable monitoring and Private Link integration:** Configure [diagnostic logs](https://learn.microsoft.com/en-us/azure/private-link/network-security-perimeter-diagnostic
[… page excerpt shortened …]

**Fetched page evidence:**

# Network Security

Note

This article contains recommended guidance and is not intended to serve as a certification standard, compliance attestation, or statement of required controls. The content was last reviewed on December 1, 2025, and might not reflect the latest developments in network security and segmentation practices.

Network security protects cloud workloads from threats like unauthorized access, data breaches, and service disruption by controlling traffic at multiple boundaries. Unlike traditional perimeter-focused defenses, modern cloud environments demand defense-in-depth strategies with segmentation, private connectivity, and edge protection to address dynamic attack surfaces including exposed services, lateral movement pathways, and command-and-control channels. Organizations implementing comprehensive network controls maintain secure-by-default environments, while those neglecting these controls face unrestricted lateral movement and prolonged exposure to threats.

Here are the three core pillars of the Network Security security domain.

**Secure network boundaries:** Enforce strict controls at network edges and between segments through multi-layered defense-in-depth incorporating firewalls, DDoS protection, web application firewalls, and private connectivity, following the principle of least privilege to deny unauthorized traffic by default.

Related controls:

- NS-2: Secure cloud native services with network controls
- NS-3: Deploy firewall at the edge of enterprise network
- NS-5: Deploy DDoS protection
- NS-6: Deploy web application firewall
- NS-9: Connect on-premises or cloud network privately

**Apply network isolation:** Divide networks into isolated segments aligned with enterprise segmentation strategy and risk levels to limit threat spread, reduce attack surface, and prevent unauthorized lateral movement.

Related controls:

- NS-1: Establish network segmentation boundaries

**Monitor and respond:** Maintain continuous visibility into network activity through comprehensive monitoring, intrusion detection, and protocol security to identify suspicious behavior, policy violations, and active threats rapidly.

Related controls:

- NS-4: Deploy intrusion detection/intrusion prevention systems (IDS/IPS)
- NS-8: Detect and disable insecure services and protocols
- NS-10: Ensure Domain Name System (DNS)
[… page excerpt shortened …]



**Additional MCP search:** Azure Private Link service provider load balancer private endpoint

**Additional fetched source:** Azure Private Link frequently asked questions (FAQ) — https://learn.microsoft.com/en-us/azure/private-link/private-link-faq

**Search evidence:**

# Azure Private Link frequently asked questions (FAQ)
## Private Link
### What is Azure Private Endpoint and Azure Private Link Service?
1. **[Azure Private Endpoint](https://learn.microsoft.com/azure/private-link/private-endpoint-overview)**: Azure Private Endpoint is a network interface that connects you privately and securely to a service powered by Azure Private Link. You can use Private Endpoints to connect to an Azure PaaS service that supports Private Link or to your own Private Link Service.
2. **[Azure Private Link Service](https://learn.microsoft.com/azure/private-link/private-link-service-overview)**: Azure Private Link service is a service created by a service provider. Currently, a Private Link service can be attached to the frontend IP configuration of a Standard Load Balancer.
### How is traffic being sent when using Private Link?
Traffic is sent privately using Microsoft backbone. It doesn’t traverse the internet. Azure Private Link doesn't store customer data.
### What is the difference between Service Endpoints and Private Endpoints?
1. Private Endpoints grant network access to specific resources behind a given service providing granular segmentation. Traffic can reach the service resource from on premises without using public endpoints.
2. A Service Endpoint remains a publicly routable IP address. A Private Endpoint is a private IP in the address space of the virtual network where the private endpoint is configured.
### What is the relationship between Private Link Service and Private Endpoint?
Multiple private link resource types support access via Priva

**Fetched page evidence:**

# Azure Private Link frequently asked questions (FAQ)

## Private Link

### What is Azure Private Endpoint and Azure Private Link Service?

- **[Azure Private Endpoint](private-endpoint-overview)**: Azure Private Endpoint is a network interface that connects you privately and securely to a service powered by Azure Private Link. You can use Private Endpoints to connect to an Azure PaaS service that supports Private Link or to your own Private Link Service.
- **[Azure Private Link Service](private-link-service-overview)**: Azure Private Link service is a service created by a service provider. Currently, a Private Link service can be attached to the frontend IP configuration of a Standard Load Balancer.

### How is traffic being sent when using Private Link?

Traffic is sent privately using Microsoft backbone. It doesn’t traverse the internet. Azure Private Link doesn't store customer data.

### What is the difference between Service Endpoints and Private Endpoints?

- Private Endpoints grant network access to specific resources behind a given service providing granular segmentation. Traffic can reach the service resource from on premises without using public endpoints.
- A Service Endpoint remains a publicly routable IP address. A Private Endpoint is a private IP in the address space of the virtual network where the private endpoint is configured.

### What is the relationship between Private Link Service and Private Endpoint?

Multiple private link resource types support access via Private Endpoints. Resources include Azure PaaS services and your own Private Link Service. It's a one-to-many relationship.

A Private Link service receives connections from multiple Private Endpoints. A private endpoint connects to one Private Link Service.

### Do I need to disable network policies for Private Link?

Yes. Private Link Service need to disable network policies to function properly.

### Can I use for User-Defined Routes only, Network Security Groups only, or for both for Private EndPoint?

Yes. To utilize policies like User-Defined Routes and Network Security Groups, you need to enable Network policies for a subnet in a virtual network for the Private Endpoint. This setting affects all the private endpoints within the subnet.

## Service endpoint

### What is the right sequence of operations to set up service endpoints to an Azure service?

There are two steps to secure an Azure service resource through service endpoints:

1

### 2.15 Implement and configure Azure Firewall

**Skill group:** Implement security for Azure network services

**Microsoft Docs Search query:** Microsoft Learn Implement and configure Azure Firewall Implement security for Azure network services

**Verified source:** Design and Implement Network Security - Training — https://learn.microsoft.com/en-us/training/modules/design-implement-network-security-monitoring/

**Search evidence:**

![](https://learn.microsoft.com/en-us/training/achievements/6-design-and-implement-network-security-and-monitoring.svg)

# Design and implement network security

- Module
- 11 Units

 Intermediate 

 Administrator 

 Network Engineer 

 Azure DDoS Protection 

 Azure Firewall 

 Azure Firewall Manager 

 Azure Monitor 

 Azure Network Watcher 

 Azure Traffic Manager 

 Azure Virtual Network 

 Azure Web Application Firewall 

You learn to design and implement network security solutions such as Azure DDoS, Network Security Groups, Azure Firewall, and Web Application Firewall.

## Learning objectives

At the end of this module, you're able to:

- Get network security recommendations with Microsoft Defender for Cloud
- Deploy Azure DDoS Protection by using the Azure portal
- Design and implement network security groups (NSGs)
- Design and implement Azure Firewall
- Design and implement a web application firewall (WAF) on Azure Front Door

## Prerequisites

- You should have experience with networking concepts, such as IP addressing, Domain Nam
[… page excerpt shortened …]

**Fetched page evidence:**

![](/en-us/training/achievements/6-design-and-implement-network-security-and-monitoring.svg)

# Design and implement network security

- Module
- 11 Units

 Intermediate 

 Administrator 

 Network Engineer 

 Azure DDoS Protection 

 Azure Firewall 

 Azure Firewall Manager 

 Azure Monitor 

 Azure Network Watcher 

 Azure Traffic Manager 

 Azure Virtual Network 

 Azure Web Application Firewall 

You learn to design and implement network security solutions such as Azure DDoS, Network Security Groups, Azure Firewall, and Web Application Firewall.

## Learning objectives

At the end of this module, you're able to:

- Get network security recommendations with Microsoft Defender for Cloud
- Deploy Azure DDoS Protection by using the Azure portal
- Design and implement network security groups (NSGs)
- Design and implement Azure Firewall
- Design and implement a web application firewall (WAF) on Azure Front Door

## Prerequisites

- You should have experience with networking concepts, such as IP addressing, Domain Name System (DNS), and routing
- You should have experience with network connectivity methods, such as VPN or WAN
- You should have experience with the Azure portal and Azure PowerShell

- [Introduction](1-introduction)
- [Get network security recommendations with Microsoft Defender for Cloud](2-secure-your-virtual-networks-azure-portal)
- [Deploy Azure DDoS Protection by using the Azure portal](3-deploy-azure-ddos-protection-by-using-azure-portal)
- [Exercise: Configure DDoS Protection on a virtual network using the Azure portal](4-exercise-configure-ddos-protection-virtual-network-using-azure-portal)
- [Deploy Network Security Groups by using the Azure portal](5-deploy-network-security-groups-by-using-the-azure-portal)
- [Design and implement Azure Firewall](6-azure-firewall)
- [Exercise: Deploy and configure Azure Firewall using the Azure portal](7-exercise-deploy-configure-azure-firewall-using-azure-portal)
- [Secure your networks with Azure Firewall Manager](8-secure-networks-with-azure-firewall-manager)
- [Exercise: Secure your Virtual Hub using Azure Firewall Manager](9-exercise-secure-your-virtual-hub-using-azure-firewall-manager)
- [Implement a Web Application Firewall](10-implement-web-application-firewall-on-azure-front-door)
- [Summary and resources](11-summary-resources)

Take the
[… page excerpt shortened …]



**Additional MCP search:** Azure Firewall policy routing traffic inspection

**Additional fetched source:** Azure Firewall and traffic inspection (modernize) — https://learn.microsoft.com/en-us/azure/networking/design-guide/azure-firewall

**Search evidence:**

# Azure Firewall and traffic inspection (modernize)
## Firewall Manager and policy inheritance
Azure Firewall Manager provides centralized security policy and route management across multiple Azure Firewall instances. Key capabilities include:
1. **Policy hierarchy**: Create a base (parent) policy with organization-wide rules and allow child teams to create child policies that inherit from the parent. Parent rules always take precedence regardless of child priority values.
2. **Cross-region management**: A firewall policy is a global resource that you can associate with firewalls in any region or subscription.
3. **Multi-firewall governance**: Apply a consistent security posture across hub firewalls in different regions or across secured Virtual WAN hubs.
NAT rules are firewall-specific and aren't inherited from parent policies. Threat intelligence mode is inherited but can only be overridden with a stricter mode in child policies. A policy with zero or one firewall association is included at no extra cost. Additional associations incur billing.
## Forced tunneling
In some regulatory environments, all internet-bound traffic must first route through an on-premises inspection point before reaching the internet. Azure Firewall supports forced tunneling to accommodate this requirement.
When you enable forced tunneling:
1. The `AzureFirewallManagementSubnet` carries the firewall management traffic directly to the internet. This subnet must have a route to 0.0.0.0/0 with next hop Internet. You can't force management traffic through on-premises inspection.
2. The `AzureFirewallSub

**Fetched page evidence:**

# Azure Firewall and traffic inspection

Azure Firewall is a managed, cloud-native network security service that provides centralized traffic inspection and filtering for your Azure virtual networks. Unlike network security groups that operate at Layer 4, Azure Firewall inspects traffic at Layers 3 through 7. This capability enables fully qualified domain name (FQDN) filtering, threat intelligence, intrusion detection and prevention (IDPS), and TLS inspection. You deploy Azure Firewall in a dedicated subnet within your hub virtual network and route traffic from spoke workloads through the firewall for inspection before it reaches its destination.

This article explains how to select the right Azure Firewall SKU, position the firewall in a hub-spoke topology, configure rule types, and integrate with complementary services like NAT Gateway and Route Server. Azure Firewall is one of three core [Azure network security](../security/network-security) services, alongside Azure DDoS Protection and Azure Web Application Firewall.

## What this article covers

This article covers centralized network traffic inspection by using Azure Firewall. You learn about:

- SKU tier selection based on security requirements and workload sensitivity.
- Hub placement and user-defined route (UDR) patterns that force traffic through the firewall.
- Rule processing logic for DNAT, network, and application rules.
- Forced tunneling for environments that require on-premises inspection.
- TLS inspection and IDPS capabilities in the Premium tier.
- Integration with NAT Gateway for SNAT port scaling and Route Server for BGP-based routing.

## Who needs this article

Deploy Azure Firewall when your workloads require one or more of the following capabilities:

- **Centralized egress control**: You need to restrict which external FQDNs and URLs your workloads can reach, beyond what NSG IP-based rules provide.
- **East-west inspection**: Traffic between spoke virtual networks must pass through a stateful inspection point before the firewall allows it.
- **Compliance-mandated logging**: Regulatory frameworks require full Layer 7 visibility into allowed and denied connections with FQDN-level granularity.
- **Threat protection**: You need signature-based intrusion detection and prevention to identify malicious traffic patterns including command-and-control callbacks, exploit attempts, and lateral movement.
- **TLS inspection**: You must decrypt and inspect encrypted traf

### 2.16 Evaluate effective security rules by using Azure Network Watcher diagnostics

**Skill group:** Implement security for Azure network services

**Microsoft Docs Search query:** Microsoft Learn Evaluate effective security rules by using Azure Network Watcher diagnostics Implement security for Azure network services

**Verified source:** Diagnose network security rules — https://learn.microsoft.com/en-us/azure/network-watcher/diagnose-network-security-rules

**Search evidence:**

# Diagnose network security rules
## Check security rules applied to a virtual machine traffic
### **Azure CLI**
Use [az network watcher run-configuration-diagnostic](https://learn.microsoft.com/en-us/cli/azure/network/watcher#az-network-watcher-run-configuration-diagnostic) to start the NSG diagnostics session.
```azurecli
# Start the NSG diagnostics session.
az network watcher run-configuration-diagnostic --resource 'myVM' --resource-group 'myResourceGroup' --resource-type 'virtualMachines' --direction 'Inbound' --protocol 'TCP' --source '10.0.1.0/26' --destination '10.0.0.4' --port '*'
```
Output similar to the following example output is returned:
The result shows that there are three security rules assessed for the inbound connection from the Bastion subnet:
1. **GlobalRules**: this security admin rule is applied at the virtual network level using Azure Virtual Network Manage. The rule allows inbound TCP traffic from the Bastion subnet to the virtual machine.
2. **mySubnet-nsg**: this network security group is applied at the subnet level (subnet of the virtual machine). The rule
[… page excerpt shortened …]

**Fetched page evidence:**

# Diagnose network security rules

In this article, you learn how to use Azure Network Watcher [NSG diagnostics](nsg-diagnostics-overview) to check and troubleshoot security rules applied to your Azure traffic through [network security groups](../virtual-network/network-security-groups-overview?toc=/azure/network-watcher/toc.json) and [Azure Virtual Network Manager](../virtual-network-manager/overview?toc=/azure/network-watcher/toc.json). NSG diagnostics checks if the traffic is allowed or denied by applied security rules.

The example in this article shows you how a misconfigured network security group can prevent you from using Azure Bastion to connect to a virtual machine.

## Prerequisites

# [Portal](#tab/portal)
- An Azure account with an active subscription. [Create an account for free](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn).
- Sign in to the [Azure portal](https://portal.azure.com/?WT.mc_id=A261C142F) with your Azure account.

# [PowerShell](#tab/powershell)
- An Azure account with an active subscription. [Create an account for free](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn).
- Azure Cloud Shell or Azure PowerShell.

    The steps in this article run the Azure PowerShell cmdlets interactively in [Azure Cloud Shell](/en-us/azure/cloud-shell/overview). To run the commands in the Cloud Shell, select **Open Cloud Shell** at the upper-right corner of a code block. Select **Copy** to copy the code and then paste it into Cloud Shell to run it. You can also run the Cloud Shell from within the Azure portal.

    You can also install Azure PowerShell locally to run the cmdlets. This article requires the Az PowerShell module. For more information, see [How to install Azure PowerShell](/en-us/powershell/azure/install-azure-powershell). To find the installed version, run `Get-InstalledModule -Name Az`. If you run PowerShell locally, sign in to Azure using the [Connect-AzAccount](/en-us/powershell/module/az.accounts/connect-azaccount) cmdlet.

# [Azure CLI](#tab/cli)
- An Azure account with an active subscription. [Create an account for free](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn).
- Azure Cloud Shell or Azure CLI.

    The steps in this article run the Azure CLI commands interactively in [Azure Cloud Shell](/en-u
[… page excerpt shortened …]
