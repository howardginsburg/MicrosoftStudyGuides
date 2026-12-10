# AZ-104 Domain 2 — Implement and manage storage: Microsoft Learn source pack

Research was grounded in public Microsoft Learn search results and fetched first-party pages. The notes below are concise paraphrases for authoring; objective labels quote the official Skills Measured outline.

## 2.1 Configure access to storage

### 2.1.1 — Configure Azure Storage firewalls and virtual networks
Storage network rules restrict access by selected virtual networks, IP ranges, or trusted services; network restrictions are distinct from data authorization.

Sources:
- https://learn.microsoft.com/en-us/azure/storage/common/storage-network-security
- https://learn.microsoft.com/en-us/azure/storage/common/storage-sas-overview

### 2.1.2 — Create and use shared access signature (SAS) tokens
A SAS grants delegated, time-limited permissions for selected storage resources; prefer user-delegation SAS where supported and protect the token as a secret.

Sources:
- https://learn.microsoft.com/en-us/azure/storage/common/storage-sas-overview

### 2.1.3 — Configure stored access policies
A stored access policy on a container can group service SAS constraints and provide a control point to change or revoke associated SAS access.

Sources:
- https://learn.microsoft.com/en-us/azure/storage/common/storage-sas-overview

### 2.1.4 — Manage access keys
Storage account keys provide broad shared-key authorization; rotate keys carefully and prefer Microsoft Entra authorization when supported.

Sources:
- https://learn.microsoft.com/en-us/azure/storage/common/storage-account-keys-manage

### 2.1.5 — Configure identity-based access for Azure Files
Azure Files supports identity-based authentication for SMB access; choose a supported identity source and grant share-level and directory/file permissions.

Sources:
- https://learn.microsoft.com/en-us/azure/storage/files/storage-files-identity-auth-active-directory-enable

## 2.2 Configure and manage storage accounts

### 2.2.1 — Create and configure storage accounts
Choose a supported account type, performance tier, redundancy, region, and security settings based on data and workload requirements.

Sources:
- https://learn.microsoft.com/en-us/azure/storage/common/storage-account-overview
- https://learn.microsoft.com/en-us/azure/storage/common/storage-redundancy

### 2.2.2 — Configure Azure Storage redundancy
LRS replicates within one datacenter, ZRS across availability zones, and GRS/GZRS replicate to a secondary region; RA options permit secondary reads.

Sources:
- https://learn.microsoft.com/en-us/azure/storage/common/storage-redundancy

### 2.2.3 — Configure object replication
Blob object replication asynchronously copies block blobs between source and destination accounts using replication policies and compatible settings.

Sources:
- https://learn.microsoft.com/en-us/azure/storage/blobs/object-replication-overview

### 2.2.4 — Configure storage account encryption
Azure Storage encrypts data at rest by default; configure customer-managed keys or infrastructure encryption when policy or key-control requirements call for them.

Sources:
- https://learn.microsoft.com/en-us/azure/storage/common/storage-service-encryption

### 2.2.5 — Manage data by using Azure Storage Explorer and AzCopy
Storage Explorer offers a graphical data-management client; AzCopy is a command-line utility for high-volume transfer and supports Entra ID or SAS authorization.

Sources:
- https://learn.microsoft.com/en-us/azure/storage/common/storage-use-azcopy-v10

## 2.3 Configure Azure Files and Azure Blob Storage

### 2.3.1 — Create and configure a file share in Azure Files
Create a share with a quota and appropriate protocol and redundancy; clients access it using SMB or NFS where supported.

Sources:
- https://learn.microsoft.com/en-us/azure/storage/files/storage-how-to-create-file-share
- https://learn.microsoft.com/en-us/azure/storage/blobs/storage-quickstart-blobs-portal

### 2.3.2 — Create and configure a container in Azure Blob Storage
Containers organize blobs within a storage account; configure access carefully and use private access unless public reads are required.

Sources:
- https://learn.microsoft.com/en-us/azure/storage/blobs/storage-quickstart-blobs-portal

### 2.3.3 — Configure storage tiers
Blob access tiers trade storage cost against access and retrieval cost: Hot for frequent use, Cool/Cold for less frequent use, and Archive for offline data.

Sources:
- https://learn.microsoft.com/en-us/azure/storage/blobs/access-tiers-overview

### 2.3.4 — Configure soft delete for blobs and containers
Soft delete retains deleted blobs or containers for a configured period so they can be recovered before retention expires.

Sources:
- https://learn.microsoft.com/en-us/azure/storage/blobs/soft-delete-blob-overview

### 2.3.5 — Configure snapshots and soft delete for Azure Files
File share snapshots provide point-in-time versions; soft delete retains deleted shares for recovery during the configured retention period.

Sources:
- https://learn.microsoft.com/en-us/azure/storage/files/storage-snapshots-files

### 2.3.6 — Configure blob lifecycle management
Lifecycle policies apply rule-based tiering or deletion to blobs, versions, and snapshots based on age, prefix, or blob state.

Sources:
- https://learn.microsoft.com/en-us/azure/storage/blobs/lifecycle-management-overview

### 2.3.7 — Configure blob versioning
Versioning preserves earlier blob states as versions; combine versioning with lifecycle rules and soft delete to manage retention and recovery.

Sources:
- https://learn.microsoft.com/en-us/azure/storage/blobs/versioning-overview
