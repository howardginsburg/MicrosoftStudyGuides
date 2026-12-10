# Domain 5 research — INCOMPLETE

Only the objectives below have been researched; all other blueprint objectives remain outstanding.

## 5.1.3 Configure and manage Azure File Sync

Azure File Sync can optionally tier infrequently used file content to an Azure file share while retaining the namespace on a Windows Server endpoint.

- A Storage Sync Service contains sync groups; a sync group includes a cloud endpoint for an Azure file share and server endpoints for paths on registered servers.
- Install the Azure File Sync agent and register the server before creating its server endpoint.
- Opening a tiered file recalls its content from the Azure file share.
- A volume free space policy targets free space at the volume level, while a date policy uses time since access.
- Proactive recall can populate selected server caches with new and changed files but can increase bandwidth and egress.

Sources:
- https://learn.microsoft.com/en-us/azure/storage/file-sync/file-sync-cloud-tiering-overview
- https://learn.microsoft.com/en-us/azure/storage/file-sync/file-sync-deployment-guide


## 5.1.1 Create and manage Azure file shares

Azure Files provides managed file shares that clients can access over supported file protocols.

- A classic Azure file share is created in a storage account; account type and share provisioning choices determine available capabilities.
- Choose SMB or NFS according to client and workload requirements, and plan capacity and network access before migration.
- Azure file share snapshots support recovery of prior share data, subject to the applicable share type and snapshot support.

Sources:
- https://learn.microsoft.com/en-us/azure/storage/files/create-classic-file-share

## 5.1.2 Manage permissions for Azure file shares

For identity-based SMB access, Azure Files uses share-level authorization together with directory- and file-level Windows ACLs.

- Assign an appropriate share-level Azure role to the identity, or use an applicable default share-level permission.
- Configure directory and file permissions using Windows ACLs after share access has been established.
- Storage account key access is privileged and should not be confused with ordinary identity-based share access.

Sources:
- https://learn.microsoft.com/en-us/azure/storage/files/storage-files-identity-configure-file-level-permissions

## 5.1.4 Monitor Azure File Sync

Azure File Sync health can be monitored in Azure and on each Windows Server endpoint.

- The Storage Sync Service shows sync group and endpoint health in the Azure portal.
- Azure Monitor metrics and alert rules can notify operators of conditions requiring attention.
- Windows Server event logs and performance counters provide endpoint-level details for sync and cloud tiering.

Sources:
- https://learn.microsoft.com/en-us/azure/storage/file-sync/file-sync-monitoring

## 5.1.5 Migrate Distributed File System (DFS) to Azure File Sync

Azure File Sync can synchronize server endpoints with an Azure file share; DFS Namespaces can provide a stable client-facing namespace during a file-server transition.

- Inventory namespace paths, target servers, replication topology, permissions, and application dependencies before changing targets.
- Plan the migration and cutover so that writes are controlled and data and permissions are verified before retiring old paths.
- DFS Namespaces and DFS Replication are distinct: a namespace referral path is not itself the replication mechanism.

Sources:
- https://learn.microsoft.com/en-us/azure/storage/file-sync/file-sync-deployment-guide
- https://learn.microsoft.com/en-us/azure/storage/files/files-manage-namespaces

- Create the cloud resources and sync group, sync the complete initial server, disable DFSR before adding remaining endpoints, verify sync, then retire DFSR. While DFSR and File Sync coexist, disable cloud tiering on volumes with DFSR-replicated folders and do not use DFSR read-only replicated folders as server endpoints.
- https://learn.microsoft.com/en-us/training/modules/implement-hybrid-file-server-infrastructure/10-migrate-from-distributed-file-system-azure-file-synchronization

## 5.1.6 Migrate from file shares to Azure Files

A file-share migration requires assessment, data transfer, validation, and an intentional cutover to the Azure file share.

- Assess workload compatibility, authentication, network access, capacity, and existing permissions before choosing the migration path.
- Robocopy is one documented migration tool for SMB shares; preserve the required metadata and permissions with options suitable for the source and destination.
- An initial transfer followed by a final incremental copy can reduce the change window before users switch to the new location.

Sources:
- https://learn.microsoft.com/en-us/azure/storage/files/storage-files-migration-overview
- https://learn.microsoft.com/en-us/azure/storage/files/storage-files-migration-robocopy

## 5.2.1 Configure access to Windows Server file shares

SMB shares expose folders over the network while share permissions and file-system ACLs jointly constrain access.

- Create a share for a local path and grant share permissions to appropriate security principals.
- The file-system ACL also applies to the actual files and directories; both layers must permit an operation.
- Access-based enumeration hides items a user cannot access, but does not replace authorization.

Sources:
- https://learn.microsoft.com/en-us/training/modules/manage-windows-server-file-servers/
- https://learn.microsoft.com/en-us/powershell/module/smbshare/new-smbshare

## 5.2.2 Configure File Server Resource Manager (FSRM)

FSRM manages file-server data with quotas, file screens, classification, and reports.

- Quota templates can limit or monitor usage of folders and volumes and can be automatically applied to new folders.
- File screens control permitted file types; reports support capacity and policy investigations.
- FSRM supports NTFS volumes, not ReFS volumes.

Sources:
- https://learn.microsoft.com/en-us/windows-server/storage/fsrm/fsrm-overview

## 5.2.3 Implement and configure DFS

DFS Namespaces presents shared folders under a logical path; DFS Replication is a separate file replication service.

- Namespace servers host roots, while folder targets point to actual shared folders.
- A domain-based namespace can have multiple namespace servers for availability.
- DFS Replication uses replication groups and connections to synchronize folders among members.

Sources:
- https://learn.microsoft.com/en-us/windows-server/storage/dfs-namespaces/dfs-overview
- https://learn.microsoft.com/en-us/windows-server/storage/dfs-replication/dfs-replication-overview

## 5.2.4 Configure Server Message Block (SMB) over QUIC

SMB over QUIC carries SMB inside a TLS 1.3-protected QUIC tunnel, enabling secure access over untrusted networks.

- By default it uses UDP 443 and requires an administrator to enable the server feature.
- The server needs an appropriate trusted server-authentication certificate whose DNS SAN matches the name clients use.
- Windows Server 2022 Datacenter: Azure Edition and Windows Server 2025 editions support the server role subject to documented prerequisites.

Sources:
- https://learn.microsoft.com/en-us/windows-server/storage/file-server/smb-over-quic

## 5.2.5 Configure SMB settings and management

SMB server and share settings govern capabilities such as encryption, signing, multichannel, and access enumeration.

- SMB encryption protects SMB data in transit; signing protects message integrity and helps prevent tampering.
- SMB Multichannel can use multiple connections and detect RDMA capabilities.
- Use supported PowerShell SMB cmdlets to inspect and manage server and share settings.

Sources:
- https://learn.microsoft.com/en-us/windows-server/storage/file-server/smb-feature-descriptions
- https://learn.microsoft.com/en-us/powershell/module/smbshare/set-smbserverconfiguration

## 5.3.1 Configure disks and volumes

A new disk is brought online and initialized before partitions or volumes are created and formatted.

- GPT is the default partition style in the Windows disk initialization workflow.
- Create a volume, select a file system, and assign a drive letter or mount path as appropriate.
- Initializing or formatting a disk containing needed data can put data at risk.

Sources:
- https://learn.microsoft.com/en-us/windows-server/storage/disk-management/initialize-new-disks

## 5.3.2 Configure and manage Storage Spaces

Storage Spaces pools physical disks and presents virtual disks with selected provisioning and resiliency.

- Simple spaces have no resiliency against disk failure; mirror and parity layouts provide different forms of redundancy.
- A pool supplies capacity to virtual disks, which can then host formatted volumes.
- Thin provisioning allocates capacity as needed but requires monitoring of actual pool free space.

Sources:
- https://learn.microsoft.com/en-us/training/modules/implement-storage-spaces-storage-spaces-direct/

## 5.3.3 Implement and manage Storage Spaces Direct

Storage Spaces Direct combines local drives across clustered servers into shared software-defined storage.

- Failover Clustering, Storage Spaces, CSV, and SMB networking work together to provide clustered storage.
- Hyperconverged deployments run Hyper-V workloads on the same cluster; converged deployments can expose storage using a Scale-Out File Server.
- Plan supported hardware, networking, resiliency, and capacity before deployment.

Sources:
- https://learn.microsoft.com/en-us/windows-server/storage/storage-spaces/storage-spaces-direct-overview

## 5.3.4 Configure and manage Storage Replica

Storage Replica replicates volumes at block level between servers or clusters for disaster recovery.

- Synchronous replication requires low-latency connectivity and acknowledges writes after replication, supporting zero data loss at the file-system level under its documented conditions.
- Asynchronous replication supports higher-latency links but can lose recent changes during failure.
- Server-to-server and cluster-to-cluster configurations require manual intervention for failover; a stretch cluster can automate workload failover.

Sources:
- https://learn.microsoft.com/en-us/windows-server/storage/storage-replica/storage-replica-overview

## 5.3.5 Configure Data Deduplication

Data Deduplication saves space by identifying repeated data chunks and storing shared chunks in a volume's chunk store.

- Files are written normally and subsequently optimized by an optimization job according to policy.
- Garbage collection reclaims chunks no longer referenced by files.
- Scrubbing checks data integrity; choose usage type and schedules appropriate to the workload.

Sources:
- https://learn.microsoft.com/en-us/windows-server/storage/data-deduplication/understand

## 5.3.6 Configure SMB direct (SMB over Remote Direct Memory Access [RDMA])

SMB Direct uses RDMA-capable adapters to provide high throughput and low latency with reduced CPU overhead.

- Both participating systems need supported RDMA-capable adapters and networking.
- SMB Multichannel detects RDMA capabilities and establishes appropriate connections.
- Disabling SMB Multichannel also disables SMB Direct.

Sources:
- https://learn.microsoft.com/en-us/windows-server/storage/file-server/smb-direct

## 5.3.7 Configure Storage QoS

Storage QoS policies help manage the I/O performance of virtual hard disks sharing a storage system.

- Policies specify minimum and maximum IOPS goals for eligible workloads.
- An aggregated policy shares its limits across associated virtual disks; a dedicated policy applies limits per virtual machine.
- Minimum performance depends on demand and available physical storage capacity.

Sources:
- https://learn.microsoft.com/en-us/windows-server/storage/storage-qos/storage-qos-overview

## 5.3.8 Select and configure file systems, including NTFS and ReFS

NTFS and ReFS offer different capabilities and compatibility characteristics for Windows Server workloads.

- NTFS supports features including file permissions and is required for FSRM-managed volumes.
- ReFS emphasizes resilience and integrity and is used in supported virtualized storage scenarios.
- Check workload, backup, operating-system, and feature compatibility before selecting a file system.

Sources:
- https://learn.microsoft.com/en-us/windows-server/storage/refs/refs-overview
- https://learn.microsoft.com/en-us/training/modules/manage-windows-server-file-servers/

## 5.3.9 Configure and manage iSCSI

iSCSI carries block-storage commands over TCP/IP between an initiator and a target.

- The target exposes storage; the initiator connects to the target and sees block devices.
- The Windows iSCSI Target Server role can expose virtual disks as network-accessible block storage.
- Plan access restrictions, authentication, and multipath networking according to availability requirements.

Sources:
- https://learn.microsoft.com/en-us/windows-server/storage/iscsi/iscsi-target-server

## 5.3.10 Manage BitLocker Drive Encryption

BitLocker encrypts volumes and uses key protectors to control access to encryption keys.

- A TPM, recovery password, or other supported protector can be used according to policy and volume type.
- Back up recovery material to an approved location and verify it before relying on encryption.
- Suspending protection is different from decrypting a volume.

Sources:
- https://learn.microsoft.com/en-us/windows/security/operating-system-security/data-protection/bitlocker/operations-guide
- https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/manage-bde-protectors

## 5.3.11 Manage and recover encrypted volumes

Recovering a protected volume requires matching recovery material and a process suited to the volume's condition.

- Use BitLocker status and protector information to identify the volume and its recovery requirements.
- For a damaged volume, repair-bde can salvage data with valid recovery credentials and, when needed, the matching key package.
- Repair-bde overwrites its output volume; secure a suitable destination and protect any existing destination data.

Sources:
- https://learn.microsoft.com/en-us/windows/security/operating-system-security/data-protection/bitlocker/operations-guide
- https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/repair-bde
