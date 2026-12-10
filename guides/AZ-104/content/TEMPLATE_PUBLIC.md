# AZ-104 Skills Measured outline (as of April 17, 2026)

Domain names, weights, group titles, and objective titles follow the public Microsoft Skills Measured blueprint. Objective explanations elsewhere in this guide are original paraphrases.

## Domain 1 — Manage Azure identities and governance (20–25%)

### 1.1 Manage Microsoft Entra users and groups (`g-1-1` / `sg-1-1`)
- `1.1.1` — Create users and groups
- `1.1.2` — Manage user and group properties
- `1.1.3` — Manage licenses in Microsoft Entra ID
- `1.1.4` — Manage external users
- `1.1.5` — Configure self-service password reset (SSPR)

### 1.2 Manage access to Azure resources (`g-1-2` / `sg-1-2`)
- `1.2.1` — Manage built-in Azure roles
- `1.2.2` — Assign roles at different scopes
- `1.2.3` — Interpret access assignments

### 1.3 Manage Azure subscriptions and governance (`g-1-3` / `sg-1-3`)
- `1.3.1` — Implement and manage Azure Policy
- `1.3.2` — Configure resource locks
- `1.3.3` — Apply and manage tags on resources
- `1.3.4` — Manage resource groups
- `1.3.5` — Manage subscriptions
- `1.3.6` — Manage costs by using alerts, budgets, and Azure Advisor recommendations
- `1.3.7` — Configure management groups

## Domain 2 — Implement and manage storage (15–20%)

### 2.1 Configure access to storage (`g-2-1` / `sg-2-1`)
- `2.1.1` — Configure Azure Storage firewalls and virtual networks
- `2.1.2` — Create and use shared access signature (SAS) tokens
- `2.1.3` — Configure stored access policies
- `2.1.4` — Manage access keys
- `2.1.5` — Configure identity-based access for Azure Files

### 2.2 Configure and manage storage accounts (`g-2-2` / `sg-2-2`)
- `2.2.1` — Create and configure storage accounts
- `2.2.2` — Configure Azure Storage redundancy
- `2.2.3` — Configure object replication
- `2.2.4` — Configure storage account encryption
- `2.2.5` — Manage data by using Azure Storage Explorer and AzCopy

### 2.3 Configure Azure Files and Azure Blob Storage (`g-2-3` / `sg-2-3`)
- `2.3.1` — Create and configure a file share in Azure Files
- `2.3.2` — Create and configure a container in Azure Blob Storage
- `2.3.3` — Configure storage tiers
- `2.3.4` — Configure soft delete for blobs and containers
- `2.3.5` — Configure snapshots and soft delete for Azure Files
- `2.3.6` — Configure blob lifecycle management
- `2.3.7` — Configure blob versioning

## Domain 3 — Deploy and manage Azure compute resources (20–25%)

### 3.1 Automate deployment of resources by using Azure Resource Manager (ARM) templates or Bicep files (`g-3-1` / `sg-3-1`)
- `3.1.1` — Interpret an Azure Resource Manager template or a Bicep file
- `3.1.2` — Modify an existing Azure Resource Manager template
- `3.1.3` — Modify an existing Bicep file
- `3.1.4` — Deploy resources by using an Azure Resource Manager template or a Bicep file
- `3.1.5` — Export a deployment as an Azure Resource Manager template or convert an Azure Resource Manager template to a Bicep file

### 3.2 Create and configure virtual machines (`g-3-2` / `sg-3-2`)
- `3.2.1` — Create a virtual machine
- `3.2.2` — Configure encryption at host for Azure virtual machines
- `3.2.3` — Move a virtual machine to another resource group, subscription, or region
- `3.2.4` — Manage virtual machine sizes
- `3.2.5` — Manage virtual machine disks
- `3.2.6` — Deploy virtual machines to availability zones and availability sets
- `3.2.7` — Deploy and configure an Azure Virtual Machine Scale Sets

### 3.3 Provision and manage containers in the Azure portal (`g-3-3` / `sg-3-3`)
- `3.3.1` — Create and manage an Azure Container Registry
- `3.3.2` — Provision a container by using Azure Container Instances
- `3.3.3` — Provision a container by using Azure Container Apps
- `3.3.4` — Manage sizing and scaling for containers, including Azure Container Instances and Azure Container Apps

### 3.4 Create and configure Azure App Service (`g-3-4` / `sg-3-4`)
- `3.4.1` — Provision an App Service plan
- `3.4.2` — Configure scaling for an App Service plan
- `3.4.3` — Create an App Service
- `3.4.4` — Configure certificates and Transport Layer Security (TLS) for an App Service
- `3.4.5` — Map an existing custom DNS name to an App Service
- `3.4.6` — Configure backup for an App Service
- `3.4.7` — Configure networking settings for an App Service
- `3.4.8` — Configure deployment slots for an App Service

## Domain 4 — Implement and manage virtual networking (15–20%)

### 4.1 Configure and manage virtual networks in Azure (`g-4-1` / `sg-4-1`)
- `4.1.1` — Create and configure virtual networks and subnets
- `4.1.2` — Create and configure virtual network peering
- `4.1.3` — Configure public IP addresses
- `4.1.4` — Configure user-defined routes
- `4.1.5` — Troubleshoot network connectivity

### 4.2 Configure secure access to virtual networks (`g-4-2` / `sg-4-2`)
- `4.2.1` — Create and configure network security groups (NSGs) and application security groups
- `4.2.2` — Evaluate effective security rules in NSGs
- `4.2.3` — Implement Azure Bastion
- `4.2.4` — Configure service endpoints for Azure platform as a service (PaaS)
- `4.2.5` — Configure private endpoints for Azure PaaS

### 4.3 Configure name resolution and load balancing (`g-4-3` / `sg-4-3`)
- `4.3.1` — Configure Azure DNS
- `4.3.2` — Configure an internal or public load balancer
- `4.3.3` — Troubleshoot load balancing

## Domain 5 — Monitor and maintain Azure resources (10–15%)

### 5.1 Monitor resources in Azure (`g-5-1` / `sg-5-1`)
- `5.1.1` — Interpret metrics in Azure Monitor
- `5.1.2` — Configure log settings in Azure Monitor
- `5.1.3` — Query and analyze logs in Azure Monitor
- `5.1.4` — Set up alert rules, action groups, and alert processing rules in Azure Monitor
- `5.1.5` — Configure and interpret monitoring of virtual machines, storage accounts, and networks by using Azure Monitor Insights
- `5.1.6` — Use Azure Network Watcher and Connection monitor

### 5.2 Implement backup and recovery (`g-5-2` / `sg-5-2`)
- `5.2.1` — Create a Recovery Services vault
- `5.2.2` — Create an Azure Backup vault
- `5.2.3` — Create and configure a backup policy
- `5.2.4` — Perform backup and restore operations by using Azure Backup
- `5.2.5` — Configure Azure Site Recovery for Azure resources
- `5.2.6` — Perform a failover to a secondary region by using Site Recovery
- `5.2.7` — Configure and interpret reports and alerts for backups

