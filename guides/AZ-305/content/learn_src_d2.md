# AZ-305 Domain 2 research pack

## Design data storage solutions — 20–25%

**Blueprint:** https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-305 (Skills measured as of April 17, 2026).

This objective-mapped pack was prepared using Microsoft Learn MCP search for each product/architecture area and Microsoft Learn MCP fetch for high-value reference pages. Notes are concise paraphrases; citations are the public Learn URLs retrieved and used for the corresponding objective. The official blueprint was fetched directly from Microsoft Learn. No commercial courseware, exam dumps, or third-party study material was used.

## 2.1 Design data storage solutions for relational data

### 2.1.1 Recommend a solution for storing relational data (`obj-2-1-1`)

- **Research note:** A transactional application has relational schemas, joins, and a requirement to reduce database administration. Choose among Azure SQL Database, SQL Managed Instance, SQL Server on Azure VMs, or another supported engine by compatibility and control needs.
- **Objective facts:** Azure SQL Database is a managed database service; SQL on a VM gives operating-system and instance control. Managed instance targets broad SQL Server compatibility with managed operations; validate feature requirements.

**Sources:**
- [Azure SQL documentation](https://learn.microsoft.com/azure/azure-sql/)
- [Business continuity in Azure SQL Database](https://learn.microsoft.com/azure/azure-sql/database/business-continuity-high-availability-disaster-recover-hadr-overview)

### 2.1.2 Recommend a database service tier and compute tier (`obj-2-1-2`)

- **Research note:** A database needs a predictable service-level target, a storage envelope, and a compute model. Select the service tier and provisioned or serverless compute model from measured workload, availability, and feature requirements.
- **Objective facts:** Service tier affects capabilities, storage, and performance characteristics. A pricing tier is not a substitute for validating workload limits and regional availability.

**Sources:**
- [Azure SQL documentation](https://learn.microsoft.com/azure/azure-sql/)
- [Scale resources in Azure SQL Database](https://learn.microsoft.com/azure/azure-sql/database/scale-resources)

### 2.1.3 Recommend a solution for database scalability (`obj-2-1-3`)

- **Research note:** A relational workload has variable demand and a read-heavy reporting path. Use supported compute scaling, elastic pools for suitable multi-database patterns, and read scale or replicas when the workload supports them.
- **Objective facts:** Azure SQL scaling choices include changing compute and service objectives. Scale-up, scale-out, and read replicas solve different bottlenecks; application behavior matters.

**Sources:**
- [Scale resources in Azure SQL Database](https://learn.microsoft.com/azure/azure-sql/database/scale-resources)
- [Azure SQL documentation](https://learn.microsoft.com/azure/azure-sql/)

### 2.1.4 Recommend a solution for data protection (`obj-2-1-4`)

- **Research note:** A database must recover from accidental changes and also survive a regional outage. Combine point-in-time restore or long-term retention with zone redundancy and a regional failover design as required.
- **Objective facts:** Backups address recovery to earlier data; geo-replication or failover groups address regional continuity. Choose recovery methods against explicit RPO and RTO, and rehearse restore or failover.

**Sources:**
- [Business continuity in Azure SQL Database](https://learn.microsoft.com/azure/azure-sql/database/business-continuity-high-availability-disaster-recover-hadr-overview)
- [Azure Storage redundancy](https://learn.microsoft.com/azure/storage/common/storage-redundancy)

## 2.2 Design data storage solutions for semi-structured and unstructured data

### 2.2.1 Recommend a solution for storing semi-structured data (`obj-2-2-1`)

- **Research note:** A globally distributed service stores JSON documents and needs flexible schema and low-latency access. Evaluate Azure Cosmos DB for its supported API, partitioning, consistency, and global distribution requirements.
- **Objective facts:** Cosmos DB is a globally distributed, multi-model NoSQL database service. Partition-key selection affects distribution and scalability; it is an application design choice.

**Sources:**
- [Introduction to Azure Cosmos DB](https://learn.microsoft.com/azure/cosmos-db/overview)
- [Introduction to Azure Blob Storage](https://learn.microsoft.com/azure/storage/blobs/storage-blobs-introduction)

### 2.2.2 Recommend a solution for storing unstructured data (`obj-2-2-2`)

- **Research note:** A media archive stores large objects accessed over HTTP with lifecycle-based retention. Use Azure Blob Storage; choose block, append, or page blobs according to access and update patterns.
- **Objective facts:** Blob Storage is object storage suited to large amounts of unstructured data. Azure Files provides managed file shares and SMB/NFS semantics; it is not the same access model as blobs.

**Sources:**
- [Introduction to Azure Blob Storage](https://learn.microsoft.com/azure/storage/blobs/storage-blobs-introduction)
- [Introduction to Azure Files](https://learn.microsoft.com/azure/storage/files/storage-files-introduction)

### 2.2.3 Recommend a data storage solution to balance features, performance, and costs (`obj-2-2-3`)

- **Research note:** Frequently accessed objects must remain responsive while older content can tolerate lower access latency. Use Blob access tiers and lifecycle policies to align storage cost with access frequency and retention.
- **Objective facts:** Hot, cool, cold, and archive tiers have different access and transaction economics. Archive data must be rehydrated before normal online reads; optimize for access pattern, not capacity alone.

**Sources:**
- [Access tiers for blob data](https://learn.microsoft.com/azure/storage/blobs/access-tiers-overview)
- [Azure Storage redundancy](https://learn.microsoft.com/azure/storage/common/storage-redundancy)

### 2.2.4 Recommend a data solution for protection and durability (`obj-2-2-4`)

- **Research note:** Object data must tolerate local failures and a regional disaster while meeting a defined access requirement. Select LRS, ZRS, GRS, GZRS, or read-access variants from durability, failover, and secondary-read requirements.
- **Objective facts:** Redundancy options differ in replication scope and whether a secondary endpoint supports reads. Replication is not a backup against unwanted deletes or logical corruption; add versioning/backup where needed.

**Sources:**
- [Azure Storage redundancy](https://learn.microsoft.com/azure/storage/common/storage-redundancy)
- [Data protection overview for Azure Blob Storage](https://learn.microsoft.com/azure/storage/blobs/data-protection-overview)

## 2.3 Design data integration

### 2.3.1 Recommend a solution for data integration (`obj-2-3-1`)

- **Research note:** A recurring pipeline must copy and transform data from mixed cloud and on-premises sources. Use Azure Data Factory or Synapse pipelines with the appropriate integration runtime, connectors, and orchestration pattern.
- **Objective facts:** Pipelines orchestrate movement and transformation; a self-hosted integration runtime supports private or on-premises connectivity. A connector's supported activity and authentication options must be checked for each source and sink.

**Sources:**
- [Introduction to Azure Data Factory](https://learn.microsoft.com/azure/data-factory/introduction)
- [Azure Data Factory and Azure Synapse Analytics connector overview](https://learn.microsoft.com/azure/data-factory/connector-overview)

### 2.3.2 Recommend a solution for data analysis (`obj-2-3-2`)

- **Research note:** Business analysts need scalable analytical queries over integrated historical and operational data. Select an analytical platform such as Azure Synapse Analytics or a fit-for-purpose Azure data service based on query and workload shape.
- **Objective facts:** Synapse provides integrated analytics capabilities, including data integration and analytical processing. Separate data ingestion/orchestration from the analytical engine and serving requirements.

**Sources:**
- [What is Azure Synapse Analytics?](https://learn.microsoft.com/azure/synapse-analytics/overview-what-is)
- [Introduction to Azure Data Factory](https://learn.microsoft.com/azure/data-factory/introduction)
