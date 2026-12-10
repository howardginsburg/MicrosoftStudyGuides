# AZ-104 Domain 3 — Deploy and manage Azure compute resources: Microsoft Learn source pack

Research was grounded in public Microsoft Learn search results and fetched first-party pages. The notes below are concise paraphrases for authoring; objective labels quote the official Skills Measured outline.

## 3.1 Automate deployment of resources by using Azure Resource Manager (ARM) templates or Bicep files

### 3.1.1 — Interpret an Azure Resource Manager template or a Bicep file
ARM templates and Bicep describe desired resources declaratively; identify parameters, variables, resources, properties, dependencies, and outputs.

Sources:
- https://learn.microsoft.com/en-us/azure/azure-resource-manager/templates/overview
- https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/overview

### 3.1.2 — Modify an existing Azure Resource Manager template
Change template parameters, resource properties, conditions, or loops while preserving valid resource types and API versions.

Sources:
- https://learn.microsoft.com/en-us/azure/azure-resource-manager/templates/syntax

### 3.1.3 — Modify an existing Bicep file
Update typed declarations and references in Bicep; symbolic resource references allow Resource Manager to infer dependencies.

Sources:
- https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/file

### 3.1.4 — Deploy resources by using an Azure Resource Manager template or a Bicep file
Deploy at the required scope, supply parameters, validate or preview changes, and use repeatable deployments to converge resources to declared state.

Sources:
- https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/deploy-cli
- https://learn.microsoft.com/en-us/azure/azure-resource-manager/templates/deploy-powershell

### 3.1.5 — Export a deployment as an Azure Resource Manager template or convert an Azure Resource Manager template to a Bicep file
Export templates to inspect an existing deployment, or decompile ARM JSON to Bicep; exported files may need cleanup before reusable deployment.

Sources:
- https://learn.microsoft.com/en-us/azure/azure-resource-manager/templates/export-template-portal

## 3.2 Create and configure virtual machines

### 3.2.1 — Create a virtual machine
Provision a VM with a compatible image, size, disks, network interface, authentication, and access controls; secure management ports rather than exposing them broadly.

Sources:
- https://learn.microsoft.com/en-us/azure/virtual-machines/windows/quick-create-portal
- https://learn.microsoft.com/en-us/azure/virtual-machines/overview

### 3.2.2 — Configure encryption at host for Azure virtual machines
Encryption at host encrypts temporary disks and host-cached data in addition to managed-disk encryption; verify supported VM sizes and regional availability.

Sources:
- https://learn.microsoft.com/en-us/azure/virtual-machines/disks-enable-host-based-encryption-portal
- https://learn.microsoft.com/en-us/azure/virtual-machines/disk-encryption

### 3.2.3 — Move a virtual machine to another resource group, subscription, or region
Resource moves have validation and resource-type constraints; a region move generally uses a relocation workflow rather than changing the VM's location property.

Sources:
- https://learn.microsoft.com/en-us/azure/resource-mover/tutorial-move-region-virtual-machines
- https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/move-resource-group-and-subscription

### 3.2.4 — Manage virtual machine sizes
Choose a VM size by CPU, memory, storage, network performance, and workload needs; deallocate when changing to a size unavailable on the current cluster.

Sources:
- https://learn.microsoft.com/en-us/azure/virtual-machines/sizes/overview

### 3.2.5 — Manage virtual machine disks
Select managed-disk type and size based on performance and capacity; disks can be resized, attached, detached, and protected independently.

Sources:
- https://learn.microsoft.com/en-us/azure/virtual-machines/managed-disks-overview

### 3.2.6 — Deploy virtual machines to availability zones and availability sets
Availability zones separate VMs across datacenters in a region; availability sets distribute fault and update domains within a datacenter.

Sources:
- https://learn.microsoft.com/en-us/azure/virtual-machines/availability

### 3.2.7 — Deploy and configure an Azure Virtual Machine Scale Sets
Scale sets manage a group of similar VM instances and support autoscaling and load balancing; choose orchestration and fault-domain settings for the workload.

Sources:
- https://learn.microsoft.com/en-us/azure/virtual-machine-scale-sets/overview

## 3.3 Provision and manage containers in the Azure portal

### 3.3.1 — Create and manage an Azure Container Registry
Azure Container Registry stores and distributes private container images; configure registry SKU, authentication, and network access for the deployment pipeline.

Sources:
- https://learn.microsoft.com/en-us/azure/container-registry/container-registry-intro
- https://learn.microsoft.com/en-us/azure/container-instances/container-instances-overview

### 3.3.2 — Provision a container by using Azure Container Instances
Azure Container Instances runs containers without managing VMs or orchestration; configure image, resources, networking, restart behavior, and storage needs.

Sources:
- https://learn.microsoft.com/en-us/azure/container-instances/container-instances-overview

### 3.3.3 — Provision a container by using Azure Container Apps
Azure Container Apps provides a managed environment for containerized apps with revisions, ingress, and event-driven scaling capabilities.

Sources:
- https://learn.microsoft.com/en-us/azure/container-apps/overview

### 3.3.4 — Manage sizing and scaling for containers, including Azure Container Instances and Azure Container Apps
ACI resources are specified for a container group; Container Apps uses scale rules and replicas, with scaling behavior depending on app configuration.

Sources:
- https://learn.microsoft.com/en-us/azure/container-apps/scale-app

## 3.4 Create and configure Azure App Service

### 3.4.1 — Provision an App Service plan
An App Service plan defines the compute resources, region, operating system, pricing tier, and scale boundary for hosted apps.

Sources:
- https://learn.microsoft.com/en-us/azure/app-service/overview-hosting-plans

### 3.4.2 — Configure scaling for an App Service plan
Scale up changes plan capabilities and pricing tier; scale out adds instances, manually or through autoscale where supported.

Sources:
- https://learn.microsoft.com/en-us/azure/app-service/manage-scale-up

### 3.4.3 — Create an App Service
Create a web app in a plan, select runtime and deployment settings, then configure app settings, identity, and monitoring.

Sources:
- https://learn.microsoft.com/en-us/azure/app-service/overview

### 3.4.4 — Configure certificates and Transport Layer Security (TLS) for an App Service
Bind a certificate to a custom hostname and require HTTPS/TLS; certificate availability and binding options depend on plan and certificate type.

Sources:
- https://learn.microsoft.com/en-us/azure/app-service/configure-ssl-bindings

### 3.4.5 — Map an existing custom DNS name to an App Service
Create the required DNS records and validate domain ownership before binding the custom hostname to the web app.

Sources:
- https://learn.microsoft.com/en-us/azure/app-service/app-service-web-tutorial-custom-domain

### 3.4.6 — Configure backup for an App Service
Configure scheduled backups to a supported storage account, select databases and retention options, and validate backup and restore prerequisites.

Sources:
- https://learn.microsoft.com/en-us/azure/app-service/manage-backup

### 3.4.7 — Configure networking settings for an App Service
Use VNet integration for outbound app connectivity and private endpoints or access restrictions for inbound access controls; these solve different traffic directions.

Sources:
- https://learn.microsoft.com/en-us/azure/app-service/overview-vnet-integration

### 3.4.8 — Configure deployment slots for an App Service
Slots provide separate live app environments; deploy and test in a nonproduction slot, then swap to promote content and selected settings.

Sources:
- https://learn.microsoft.com/en-us/azure/app-service/deploy-staging-slots
