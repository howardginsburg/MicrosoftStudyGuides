# AZ-120 official Skills Measured outline

> Current English blueprint: Skills measured as of April 17, 2026. Titles and weights below follow the official study guide.
> Source: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-120

## Migrate SAP workloads to Azure (25–30%) <!-- domain1 / d1 -->

### Identify requirements for target infrastructure <!-- g-1-1 / sg-1-1 -->

- **1.1.1** Estimate target sizing for SAP workloads <!-- o-1-1-1 / obj-1-1-1 -->
- **1.1.2** Identify supported scenarios for SAP deployments on Azure <!-- o-1-1-2 / obj-1-1-2 -->
- **1.1.3** Identify compute, storage, and network requirements for SAP workloads <!-- o-1-1-3 / obj-1-1-3 -->
- **1.1.4** Assess constraints imposed by subscription models and quota limits <!-- o-1-1-4 / obj-1-1-4 -->
- **1.1.5** Identify software licensing requirements for target workloads <!-- o-1-1-5 / obj-1-1-5 -->
- **1.1.6** Identify cost implications for target workloads <!-- o-1-1-6 / obj-1-1-6 -->
- **1.1.7** Specify an Azure support plan for the target infrastructure <!-- o-1-1-7 / obj-1-1-7 -->
- **1.1.8** Choose between lift and shift, lift-shift-migrate, and lift-shift-migrate to HANA <!-- o-1-1-8 / obj-1-1-8 -->
- **1.1.9** Choose an appropriate SAP workload migration strategy and tools <!-- o-1-1-9 / obj-1-1-9 -->

### Design and implement an Azure environment to support SAP workloads <!-- g-1-2 / sg-1-2 -->

- **1.2.1** Design and implement authorization and access control for SAP workloads <!-- o-1-2-1 / obj-1-2-1 -->
- **1.2.2** Design and implement governance and compliance by using Azure Policy <!-- o-1-2-2 / obj-1-2-2 -->
- **1.2.3** Design and implement authentication for SAP workloads <!-- o-1-2-3 / obj-1-2-3 -->
- **1.2.4** Design and implement authentication for SAP software as a service (SaaS) applications <!-- o-1-2-4 / obj-1-2-4 -->
- **1.2.5** Design and implement a management hierarchy, including management groups, subscriptions, and resource groups <!-- o-1-2-5 / obj-1-2-5 -->
- **1.2.6** Design Azure landing zones for SAP <!-- o-1-2-6 / obj-1-2-6 -->

### Design and implement integration with SAP RISE <!-- g-1-3 / sg-1-3 -->

- **1.3.1** Design networking for SAP RISE <!-- o-1-3-1 / obj-1-3-1 -->
- **1.3.2** Implement networking for SAP RISE <!-- o-1-3-2 / obj-1-3-2 -->
- **1.3.3** Design and implement Azure compute, network, and storage services with SAP RISE <!-- o-1-3-3 / obj-1-3-3 -->
- **1.3.4** Design and implement integration of data management services such as data archiving <!-- o-1-3-4 / obj-1-3-4 -->
- **1.3.5** Design and implement integration of identity and security services with SAP RISE <!-- o-1-3-5 / obj-1-3-5 -->

## Design and implement an infrastructure to support SAP workloads on Azure (25–30%) <!-- domain2 / d2 -->

### Design and implement a compute solution for SAP workloads <!-- g-2-1 / sg-2-1 -->

- **2.1.1** Choose an SAP-certified Azure virtual machine for a given SAP workload <!-- o-2-1-1 / obj-2-1-1 -->
- **2.1.2** Configure the Azure VM extension for SAP solutions <!-- o-2-1-2 / obj-2-1-2 -->
- **2.1.3** Deploy an operating system by using an Azure Marketplace image <!-- o-2-1-3 / obj-2-1-3 -->
- **2.1.4** Create a custom image and deploy it to an Azure virtual machine <!-- o-2-1-4 / obj-2-1-4 -->
- **2.1.5** Automate a deployment of Azure virtual machines by using IaC, including Bicep and Azure Resource Manager (ARM) templates <!-- o-2-1-5 / obj-2-1-5 -->
- **2.1.6** Automate a deployment by using the SAP Deployment Automation Framework <!-- o-2-1-6 / obj-2-1-6 -->
- **2.1.7** Automate a deployment by using Azure Center for SAP solutions <!-- o-2-1-7 / obj-2-1-7 -->

### Design and implement networking for SAP on Azure virtual machines <!-- g-2-2 / sg-2-2 -->

- **2.2.1** Design and implement virtual networks and subnets <!-- o-2-2-1 / obj-2-2-1 -->
- **2.2.2** Implement Accelerated Networking for Azure virtual machines <!-- o-2-2-2 / obj-2-2-2 -->
- **2.2.3** Design and configure proximity placement groups <!-- o-2-2-3 / obj-2-2-3 -->
- **2.2.4** Design networking to meet SAP workload latency requirements <!-- o-2-2-4 / obj-2-2-4 -->
- **2.2.5** Design and implement network flow control <!-- o-2-2-5 / obj-2-2-5 -->
- **2.2.6** Design and implement network security <!-- o-2-2-6 / obj-2-2-6 -->
- **2.2.7** Design and implement service endpoints and private endpoints for Azure Storage <!-- o-2-2-7 / obj-2-2-7 -->
- **2.2.8** Design name resolution for integration with Azure DNS <!-- o-2-2-8 / obj-2-2-8 -->
- **2.2.9** Design and configure ExpressRoute for hybrid connectivity <!-- o-2-2-9 / obj-2-2-9 -->

### Design and implement a storage solution for SAP on Azure virtual machines <!-- g-2-3 / sg-2-3 -->

- **2.3.1** Choose a storage type <!-- o-2-3-1 / obj-2-3-1 -->
- **2.3.2** Specify when to use disk striping and simple volumes <!-- o-2-3-2 / obj-2-3-2 -->
- **2.3.3** Design for storage security considerations <!-- o-2-3-3 / obj-2-3-3 -->
- **2.3.4** Design and implement data protection <!-- o-2-3-4 / obj-2-3-4 -->
- **2.3.5** Design and implement caching for disks <!-- o-2-3-5 / obj-2-3-5 -->
- **2.3.6** Configure Write Accelerator <!-- o-2-3-6 / obj-2-3-6 -->
- **2.3.7** Configure encryption for storage, disks, and data <!-- o-2-3-7 / obj-2-3-7 -->
- **2.3.8** Design and implement volumes by using Azure NetApp Files <!-- o-2-3-8 / obj-2-3-8 -->
- **2.3.9** Design and implement volumes by using Azure Files <!-- o-2-3-9 / obj-2-3-9 -->

## Design and implement high availability and disaster recovery (HADR) (20–25%) <!-- domain3 / d3 -->

### Design and implement a high availability solution for SAP on Azure virtual machines <!-- g-3-1 / sg-3-1 -->

- **3.1.1** Design for service-level agreement (SLA) considerations <!-- o-3-1-1 / obj-3-1-1 -->
- **3.1.2** Design and deploy SAP workloads into availability sets and availability zones <!-- o-3-1-2 / obj-3-1-2 -->
- **3.1.3** Design and implement load balancing for high availability <!-- o-3-1-3 / obj-3-1-3 -->
- **3.1.4** Configure clustering for HANA and SAP Central Services (SCS) <!-- o-3-1-4 / obj-3-1-4 -->
- **3.1.5** Configure clustering for SQL <!-- o-3-1-5 / obj-3-1-5 -->
- **3.1.6** Configure Pacemaker and STONITH <!-- o-3-1-6 / obj-3-1-6 -->
- **3.1.7** Configure an Azure fence agent or STONITH Block Device (SBD) <!-- o-3-1-7 / obj-3-1-7 -->
- **3.1.8** Design and configure storage-level replication for SAP workloads <!-- o-3-1-8 / obj-3-1-8 -->
- **3.1.9** Configure restart of SAP systems, instances, and HANA databases <!-- o-3-1-9 / obj-3-1-9 -->

### Design and implement a disaster recovery solution for SAP on Azure virtual machines <!-- g-3-2 / sg-3-2 -->

- **3.2.1** Design and implement an Azure Site Recovery strategy for an SAP infrastructure <!-- o-3-2-1 / obj-3-2-1 -->
- **3.2.2** Design a disaster recovery solution with regional considerations <!-- o-3-2-2 / obj-3-2-2 -->
- **3.2.3** Specify network configurations for disaster recovery <!-- o-3-2-3 / obj-3-2-3 -->
- **3.2.4** Design a backup strategy to meet SLA requirements <!-- o-3-2-4 / obj-3-2-4 -->
- **3.2.5** Implement policies for backups and snapshots <!-- o-3-2-5 / obj-3-2-5 -->
- **3.2.6** Configure and validate snapshots and backups for SAP workloads <!-- o-3-2-6 / obj-3-2-6 -->
- **3.2.7** Perform backup and restore <!-- o-3-2-7 / obj-3-2-7 -->
- **3.2.8** Test disaster recovery <!-- o-3-2-8 / obj-3-2-8 -->

## Maintain SAP workloads on Azure (20–25%) <!-- domain4 / d4 -->

### Optimize performance and costs <!-- g-4-1 / sg-4-1 -->

- **4.1.1** Optimize performance and costs for an SAP workload by using Azure Advisor recommendations <!-- o-4-1-1 / obj-4-1-1 -->
- **4.1.2** Analyze and optimize network performance <!-- o-4-1-2 / obj-4-1-2 -->
- **4.1.3** Optimize costs by using Azure Savings Plans or Reserved Instances for SAP virtual machines <!-- o-4-1-3 / obj-4-1-3 -->
- **4.1.4** Optimize performance and costs by resizing Azure virtual machines <!-- o-4-1-4 / obj-4-1-4 -->
- **4.1.5** Optimize storage costs <!-- o-4-1-5 / obj-4-1-5 -->
- **4.1.6** Optimize data performance by using archiving <!-- o-4-1-6 / obj-4-1-6 -->
- **4.1.7** Optimize performance and costs of SAP application servers and databases <!-- o-4-1-7 / obj-4-1-7 -->

### Monitor and maintain SAP on Azure <!-- g-4-2 / sg-4-2 -->

- **4.2.1** Monitor Azure virtual machines by using Azure Monitor <!-- o-4-2-1 / obj-4-2-1 -->
- **4.2.2** Monitor high availability by using Azure Monitor <!-- o-4-2-2 / obj-4-2-2 -->
- **4.2.3** Monitor storage by using Azure Monitor <!-- o-4-2-3 / obj-4-2-3 -->
- **4.2.4** Monitor networking by using Azure Monitor and Azure Network Watcher <!-- o-4-2-4 / obj-4-2-4 -->
- **4.2.5** Configure Azure Monitor for SAP solutions <!-- o-4-2-5 / obj-4-2-5 -->
- **4.2.6** Manage backups by using Azure Backup <!-- o-4-2-6 / obj-4-2-6 -->
- **4.2.7** Start and stop SAP systems by using Azure Center for SAP solutions <!-- o-4-2-7 / obj-4-2-7 -->
- **4.2.8** Manage virtual instances by using Azure Center for SAP solutions <!-- o-4-2-8 / obj-4-2-8 -->
- **4.2.9** Implement the SAP Landscape Management (LaMa) connector for Azure <!-- o-4-2-9 / obj-4-2-9 -->
