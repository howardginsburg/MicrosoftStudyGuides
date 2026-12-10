# AZ-120 Domain 2 research pack

## Design and implement an infrastructure to support SAP workloads on Azure — 25–30%

**Blueprint:** https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-120 (Skills measured as of April 17, 2026).

Research below was grounded in public Microsoft Learn pages located with `microsoft_docs_search` and reviewed with `microsoft_docs_fetch`. The source URLs are the pages actually retrieved. Notes paraphrase product guidance; the objective titles are the official blueprint wording.

## 2.1 Design and implement a compute solution for SAP workloads

Choose SAP-supported compute and deployment mechanisms, then automate repeatable infrastructure without bypassing SAP-specific validation.

- Select VM sizes from SAP-supported configurations for the workload and operating system.
- The SAP VM extension collects Azure VM and SAP-related monitoring data; follow its version-specific prerequisites and configuration.
- The SAP Deployment Automation Framework uses Terraform for infrastructure deployment and Ansible for configuration, with a control plane managing SAP workload zones.

### 2.1.1 Choose an SAP-certified Azure virtual machine for a given SAP workload (`o-2-1-1`)

Match the workload's certified SAPS and memory needs to a supported Azure VM family and size rather than selecting by processor count alone.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/planning-supported-configurations
- https://learn.microsoft.com/azure/sap/workloads/vm-extension-for-sap-new
- https://learn.microsoft.com/azure/sap/automation/deployment-framework
- https://learn.microsoft.com/azure/virtual-machines/windows/quick-create-bicep
- https://learn.microsoft.com/azure/sap/center-sap-solutions/quickstart-register-system-cli

### 2.1.2 Configure the Azure VM extension for SAP solutions (`o-2-1-2`)

Install and configure the appropriate extension version after checking prerequisites, including the VM's access and SAP Host Agent requirements.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/planning-supported-configurations
- https://learn.microsoft.com/azure/sap/workloads/vm-extension-for-sap-new
- https://learn.microsoft.com/azure/sap/automation/deployment-framework
- https://learn.microsoft.com/azure/virtual-machines/windows/quick-create-bicep
- https://learn.microsoft.com/azure/sap/center-sap-solutions/quickstart-register-system-cli

### 2.1.3 Deploy an operating system by using an Azure Marketplace image (`o-2-1-3`)

Select a suitable Marketplace image and version for the SAP-supported operating system and deployment configuration.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/planning-supported-configurations
- https://learn.microsoft.com/azure/sap/workloads/vm-extension-for-sap-new
- https://learn.microsoft.com/azure/sap/automation/deployment-framework
- https://learn.microsoft.com/azure/virtual-machines/windows/quick-create-bicep
- https://learn.microsoft.com/azure/sap/center-sap-solutions/quickstart-register-system-cli

### 2.1.4 Create a custom image and deploy it to an Azure virtual machine (`o-2-1-4`)

Use a controlled image lifecycle to capture a prepared operating-system image and deploy consistent SAP VMs from it.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/planning-supported-configurations
- https://learn.microsoft.com/azure/sap/workloads/vm-extension-for-sap-new
- https://learn.microsoft.com/azure/sap/automation/deployment-framework
- https://learn.microsoft.com/azure/virtual-machines/windows/quick-create-bicep
- https://learn.microsoft.com/azure/sap/center-sap-solutions/quickstart-register-system-cli

### 2.1.5 Automate a deployment of Azure virtual machines by using IaC, including Bicep and Azure Resource Manager (ARM) templates (`o-2-1-5`)

Represent repeatable Azure resources declaratively and deploy the reviewed Bicep or ARM template with parameters for the target environment.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/planning-supported-configurations
- https://learn.microsoft.com/azure/sap/workloads/vm-extension-for-sap-new
- https://learn.microsoft.com/azure/sap/automation/deployment-framework
- https://learn.microsoft.com/azure/virtual-machines/windows/quick-create-bicep
- https://learn.microsoft.com/azure/sap/center-sap-solutions/quickstart-register-system-cli

### 2.1.6 Automate a deployment by using the SAP Deployment Automation Framework (`o-2-1-6`)

Use the framework's Terraform-driven infrastructure and Ansible configuration components, distinguishing its control plane from SAP workload zones.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/planning-supported-configurations
- https://learn.microsoft.com/azure/sap/workloads/vm-extension-for-sap-new
- https://learn.microsoft.com/azure/sap/automation/deployment-framework
- https://learn.microsoft.com/azure/virtual-machines/windows/quick-create-bicep
- https://learn.microsoft.com/azure/sap/center-sap-solutions/quickstart-register-system-cli

### 2.1.7 Automate a deployment by using Azure Center for SAP solutions (`o-2-1-7`)

Use Azure Center for SAP solutions to deploy or manage supported SAP systems and use its registration workflow for existing supported systems.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/planning-supported-configurations
- https://learn.microsoft.com/azure/sap/workloads/vm-extension-for-sap-new
- https://learn.microsoft.com/azure/sap/automation/deployment-framework
- https://learn.microsoft.com/azure/virtual-machines/windows/quick-create-bicep
- https://learn.microsoft.com/azure/sap/center-sap-solutions/quickstart-register-system-cli

## 2.2 Design and implement networking for SAP on Azure virtual machines

Design networking around SAP's tier-to-tier latency, hybrid connectivity, security boundaries, and Azure-specific traffic controls.

- Subnets and virtual networks provide address and segmentation boundaries; plan address ranges and routing before deployment.
- Proximity placement groups can help place interdependent VM tiers close together when network latency is important.
- Private Endpoints provide private connectivity to supported services; DNS and routing must resolve the private endpoint correctly.

### 2.2.1 Design and implement virtual networks and subnets (`o-2-2-1`)

Plan nonoverlapping address spaces, subnet boundaries, routes, and connectivity for SAP database, application, and shared services.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/planning-guide
- https://learn.microsoft.com/azure/sap/workloads/proximity-placement-scenarios
- https://learn.microsoft.com/azure/private-link/tutorial-private-endpoint-storage-portal
- https://learn.microsoft.com/azure/sap/workloads/rise-integration-network

### 2.2.2 Implement Accelerated Networking for Azure virtual machines (`o-2-2-2`)

Enable the supported VM networking capability where the selected VM and operating system support it, and verify that the design meets SAP network requirements.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/planning-guide
- https://learn.microsoft.com/azure/sap/workloads/proximity-placement-scenarios
- https://learn.microsoft.com/azure/private-link/tutorial-private-endpoint-storage-portal
- https://learn.microsoft.com/azure/sap/workloads/rise-integration-network

### 2.2.3 Design and configure proximity placement groups (`o-2-2-3`)

Use a proximity placement group when the SAP tiers need lower inter-VM latency, and account for placement and availability constraints.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/planning-guide
- https://learn.microsoft.com/azure/sap/workloads/proximity-placement-scenarios
- https://learn.microsoft.com/azure/private-link/tutorial-private-endpoint-storage-portal
- https://learn.microsoft.com/azure/sap/workloads/rise-integration-network

### 2.2.4 Design networking to meet SAP workload latency requirements (`o-2-2-4`)

Measure and design the path between application and database tiers because frequent tier-to-tier calls make latency a workload-performance factor.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/planning-guide
- https://learn.microsoft.com/azure/sap/workloads/proximity-placement-scenarios
- https://learn.microsoft.com/azure/private-link/tutorial-private-endpoint-storage-portal
- https://learn.microsoft.com/azure/sap/workloads/rise-integration-network

### 2.2.5 Design and implement network flow control (`o-2-2-5`)

Use routes, network security groups, and the selected network appliances to control the intended traffic paths between SAP tiers and connected networks.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/planning-guide
- https://learn.microsoft.com/azure/sap/workloads/proximity-placement-scenarios
- https://learn.microsoft.com/azure/private-link/tutorial-private-endpoint-storage-portal
- https://learn.microsoft.com/azure/sap/workloads/rise-integration-network

### 2.2.6 Design and implement network security (`o-2-2-6`)

Use layered network controls and private connectivity to limit SAP access to the required sources, destinations, and ports.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/planning-guide
- https://learn.microsoft.com/azure/sap/workloads/proximity-placement-scenarios
- https://learn.microsoft.com/azure/private-link/tutorial-private-endpoint-storage-portal
- https://learn.microsoft.com/azure/sap/workloads/rise-integration-network

### 2.2.7 Design and implement service endpoints and private endpoints for Azure Storage (`o-2-2-7`)

Choose the relevant storage network integration and configure its network and DNS behavior so workloads use the intended access path.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/planning-guide
- https://learn.microsoft.com/azure/sap/workloads/proximity-placement-scenarios
- https://learn.microsoft.com/azure/private-link/tutorial-private-endpoint-storage-portal
- https://learn.microsoft.com/azure/sap/workloads/rise-integration-network

### 2.2.8 Design name resolution for integration with Azure DNS (`o-2-2-8`)

Plan DNS zones, records, and forwarding so SAP hosts resolve Azure and hybrid service names consistently.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/planning-guide
- https://learn.microsoft.com/azure/sap/workloads/proximity-placement-scenarios
- https://learn.microsoft.com/azure/private-link/tutorial-private-endpoint-storage-portal
- https://learn.microsoft.com/azure/sap/workloads/rise-integration-network

### 2.2.9 Design and configure ExpressRoute for hybrid connectivity (`o-2-2-9`)

Use an appropriate private hybrid connectivity design and coordinate circuit, routing, and resiliency requirements with the network architecture.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/planning-guide
- https://learn.microsoft.com/azure/sap/workloads/proximity-placement-scenarios
- https://learn.microsoft.com/azure/private-link/tutorial-private-endpoint-storage-portal
- https://learn.microsoft.com/azure/sap/workloads/rise-integration-network

## 2.3 Design and implement a storage solution for SAP on Azure virtual machines

Choose storage per SAP data path by balancing supported performance, latency, capacity, resilience, and cost.

- Azure storage types have different throughput, latency, capacity, and pricing characteristics; validate the selected option against SAP requirements.
- For Azure NetApp Files SAP HANA data and log volumes, the Learn guidance requires NFS v4.1; shared volumes can use supported protocol choices described in that guidance.
- Disk caching and Write Accelerator are specific storage/VM capabilities and must be applied only to supported disk and workload combinations.

### 2.3.1 Choose a storage type (`o-2-3-1`)

Match block, file, or managed shared storage to the SAP component's protocol, performance, capacity, and support requirements.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/planning-guide-storage
- https://learn.microsoft.com/azure/sap/workloads/hana-vm-operations-netapp
- https://learn.microsoft.com/azure/backup/sap-hana-database-restore

### 2.3.2 Specify when to use disk striping and simple volumes (`o-2-3-2`)

Use striping or simple volumes only when the SAP workload's throughput, capacity, and resilience design calls for them and the underlying disks support the layout.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/planning-guide-storage
- https://learn.microsoft.com/azure/sap/workloads/hana-vm-operations-netapp
- https://learn.microsoft.com/azure/backup/sap-hana-database-restore

### 2.3.3 Design for storage security considerations (`o-2-3-3`)

Limit access to storage endpoints and data, and align network, identity, and encryption controls with the workload's data-protection requirements.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/planning-guide-storage
- https://learn.microsoft.com/azure/sap/workloads/hana-vm-operations-netapp
- https://learn.microsoft.com/azure/backup/sap-hana-database-restore

### 2.3.4 Design and implement data protection (`o-2-3-4`)

Choose appropriate backup, snapshot, replication, and recovery controls for each SAP data set and test restore procedures.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/planning-guide-storage
- https://learn.microsoft.com/azure/sap/workloads/hana-vm-operations-netapp
- https://learn.microsoft.com/azure/backup/sap-hana-database-restore

### 2.3.5 Design and implement caching for disks (`o-2-3-5`)

Select disk caching settings according to the SAP disk's read/write pattern and supported configuration; avoid assuming one cache policy fits all database volumes.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/planning-guide-storage
- https://learn.microsoft.com/azure/sap/workloads/hana-vm-operations-netapp
- https://learn.microsoft.com/azure/backup/sap-hana-database-restore

### 2.3.6 Configure Write Accelerator (`o-2-3-6`)

Enable Write Accelerator only for supported Azure VM and managed disk configurations where the SAP write-latency requirement justifies it.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/planning-guide-storage
- https://learn.microsoft.com/azure/sap/workloads/hana-vm-operations-netapp
- https://learn.microsoft.com/azure/backup/sap-hana-database-restore

### 2.3.7 Configure encryption for storage, disks, and data (`o-2-3-7`)

Apply the suitable at-rest and in-transit encryption controls to storage accounts, managed disks, and SAP data flows.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/planning-guide-storage
- https://learn.microsoft.com/azure/sap/workloads/hana-vm-operations-netapp
- https://learn.microsoft.com/azure/backup/sap-hana-database-restore

### 2.3.8 Design and implement volumes by using Azure NetApp Files (`o-2-3-8`)

Design ANF capacity, performance, network access, and NFS protocol per volume; HANA data and log volumes require NFS v4.1 in the cited guidance.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/planning-guide-storage
- https://learn.microsoft.com/azure/sap/workloads/hana-vm-operations-netapp
- https://learn.microsoft.com/azure/backup/sap-hana-database-restore

### 2.3.9 Design and implement volumes by using Azure Files (`o-2-3-9`)

Use Azure Files where the SAP component and access pattern support a managed file share, and design its protocol, network access, and protection.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/planning-guide-storage
- https://learn.microsoft.com/azure/sap/workloads/hana-vm-operations-netapp
- https://learn.microsoft.com/azure/backup/sap-hana-database-restore
