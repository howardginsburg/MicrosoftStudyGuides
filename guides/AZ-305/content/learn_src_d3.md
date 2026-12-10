# AZ-305 Domain 3 research pack

## Design business continuity solutions — 15–20%

**Blueprint:** https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-305 (Skills measured as of April 17, 2026).

This objective-mapped pack was prepared using Microsoft Learn MCP search for each product/architecture area and Microsoft Learn MCP fetch for high-value reference pages. Notes are concise paraphrases; citations are the public Learn URLs retrieved and used for the corresponding objective. The official blueprint was fetched directly from Microsoft Learn. No commercial courseware, exam dumps, or third-party study material was used.

## 3.1 Design solutions for backup and disaster recovery

### 3.1.1 Recommend a recovery solution for Azure and hybrid workloads that meets recovery objectives (`obj-3-1-1`)

- **Research note:** A multi-tier service spans Azure and a datacenter with separate recovery-time and recovery-point requirements. Use Azure Site Recovery for supported machine replication and orchestrated failover; use Azure Backup for recoverable backup points.
- **Objective facts:** RTO is acceptable recovery time; RPO is acceptable data loss. Replication supports continuity but can replicate corruption; backups provide a separate recovery path.

**Sources:**
- [About Site Recovery](https://learn.microsoft.com/azure/site-recovery/site-recovery-overview)
- [What is the Azure Backup service?](https://learn.microsoft.com/azure/backup/backup-overview)

### 3.1.2 Recommend a backup and recovery solution for compute (`obj-3-1-2`)

- **Research note:** Virtual machines need independent recovery points and consistent retention managed centrally. Use Azure Backup for supported Azure VMs with a Recovery Services vault and a policy matched to recovery and retention requirements.
- **Objective facts:** VM backup creates recovery points managed through the vault and policy. A managed disk's platform redundancy alone is not a point-in-time backup.

**Sources:**
- [An overview of Azure VM backup](https://learn.microsoft.com/azure/backup/backup-azure-vms-introduction)
- [What is the Azure Backup service?](https://learn.microsoft.com/azure/backup/backup-overview)

### 3.1.3 Recommend a backup and recovery solution for databases (`obj-3-1-3`)

- **Research note:** A database needs workload-aware backups, point-in-time restore, and a long retention period. Use native managed-database backups or Azure Backup workload protection according to the database deployment model.
- **Objective facts:** SQL Server on Azure VMs can use Azure Backup for database-aware protection. VM-level backup alone may not satisfy database-level restore granularity or retention needs.

**Sources:**
- [Back up SQL Server databases to Azure](https://learn.microsoft.com/azure/backup/backup-azure-sql-database)
- [Business continuity in Azure SQL Database](https://learn.microsoft.com/azure/azure-sql/database/business-continuity-high-availability-disaster-recover-hadr-overview)

### 3.1.4 Recommend a backup and recovery solution for unstructured data (`obj-3-1-4`)

- **Research note:** File shares and blob data need protection from deletion, corruption, and retention-policy mistakes. Use the supported Azure Backup offering plus storage-native protection such as soft delete or versioning where appropriate.
- **Objective facts:** Azure Backup supports Azure Files and Blob workloads with service-specific options. Redundancy keeps copies across failure boundaries but does not restore a prior logical version by itself.

**Sources:**
- [What is the Azure Backup service?](https://learn.microsoft.com/azure/backup/backup-overview)
- [Data protection overview for Azure Blob Storage](https://learn.microsoft.com/azure/storage/blobs/data-protection-overview)

## 3.2 Design for high availability

### 3.2.1 Recommend a high availability solution for compute (`obj-3-2-1`)

- **Research note:** A stateless compute tier must remain available during host or datacenter failure within a region. Deploy redundant instances across availability zones or fault/update domains as supported, and distribute requests through an appropriate load balancer.
- **Objective facts:** Availability zones are separate datacenter groups within a region. A single VM or a scale set constrained to one failure domain does not provide zonal resilience.

**Sources:**
- [What are availability zones?](https://learn.microsoft.com/azure/reliability/availability-zones-overview)
- [Reliability quick links](https://learn.microsoft.com/azure/well-architected/reliability/)

### 3.2.2 Recommend a high availability solution for relational data (`obj-3-2-2`)

- **Research note:** A relational database must remain available through local failures and provide a regional recovery path. Use the database service's built-in HA and zone-redundancy option, adding failover groups or geo-replication for regional recovery.
- **Objective facts:** Zone redundancy protects against zonal failure; geo-replication protects across regions. HA and DR address different failure scopes and can have different RPO/RTO.

**Sources:**
- [Business continuity in Azure SQL Database](https://learn.microsoft.com/azure/azure-sql/database/business-continuity-high-availability-disaster-recover-hadr-overview)
- [What are availability zones?](https://learn.microsoft.com/azure/reliability/availability-zones-overview)

### 3.2.3 Recommend a high availability solution for semi-structured and unstructured data (`obj-3-2-3`)

- **Research note:** A data service must tolerate local storage failures and provide access after a region-level disruption. Select a service's zone or geo-redundant configuration and failover/read-access behavior to match the application.
- **Objective facts:** Azure Storage redundancy options vary by local, zone, and geo scope. For Cosmos DB, configure regional distribution and consistency deliberately; storage replication does not replace client retry design.

**Sources:**
- [Azure Storage redundancy](https://learn.microsoft.com/azure/storage/common/storage-redundancy)
- [Introduction to Azure Cosmos DB](https://learn.microsoft.com/azure/cosmos-db/overview)
