# AZ-120 Domain 1 research pack

## Migrate SAP workloads to Azure — 25–30%

**Blueprint:** https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-120 (Skills measured as of April 17, 2026).

Research below was grounded in public Microsoft Learn pages located with `microsoft_docs_search` and reviewed with `microsoft_docs_fetch`. The source URLs are the pages actually retrieved. Notes paraphrase product guidance; the objective titles are the official blueprint wording.

## 1.1 Identify requirements for target infrastructure

Plan a target that meets the SAP workload's technical, operational, and financial constraints before choosing a migration path.

- Assess the complete SAP system and its database, application, storage, and network dependencies.
- Validate SAP-supported combinations rather than assuming that every on-premises configuration is supported on Azure.
- Treat capacity, quota, licensing, support, and cost as design inputs; recheck them for the target subscription and region.

### 1.1.1 Estimate target sizing for SAP workloads (`o-1-1-1`)

Build the target estimate from measured workload demand and the SAP component profile; validate the resulting Azure VM, memory, storage, and network choices against supported configurations.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/planning-guide
- https://learn.microsoft.com/azure/sap/workloads/planning-supported-configurations

### 1.1.2 Identify supported scenarios for SAP deployments on Azure (`o-1-1-2`)

Check the support matrix for the SAP application, operating system, database, VM family, and deployment architecture before approving the target.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/planning-guide
- https://learn.microsoft.com/azure/sap/workloads/planning-supported-configurations

### 1.1.3 Identify compute, storage, and network requirements for SAP workloads (`o-1-1-3`)

Document each tier's compute, persistent storage, throughput, latency, and connectivity needs so the Azure design covers the whole SAP system.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/planning-guide
- https://learn.microsoft.com/azure/sap/workloads/planning-supported-configurations

### 1.1.4 Assess constraints imposed by subscription models and quota limits (`o-1-1-4`)

Confirm the subscription, region, VM-family quota, and required resource capacity can support the planned deployment and any recovery footprint.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/planning-guide
- https://learn.microsoft.com/azure/sap/workloads/planning-supported-configurations

### 1.1.5 Identify software licensing requirements for target workloads (`o-1-1-5`)

Determine which SAP and operating-system licensing terms apply to the selected migration and Azure deployment model; confirm them with the relevant licensing guidance.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/planning-guide
- https://learn.microsoft.com/azure/sap/workloads/planning-supported-configurations

### 1.1.6 Identify cost implications for target workloads (`o-1-1-6`)

Estimate ongoing compute, storage, network, backup, and support charges for the target design, including nonproduction and disaster-recovery resources.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/planning-guide
- https://learn.microsoft.com/azure/sap/workloads/planning-supported-configurations

### 1.1.7 Specify an Azure support plan for the target infrastructure (`o-1-1-7`)

Select support coverage that matches the target's operational criticality and escalation needs; distinguish Azure support from SAP product support.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/planning-guide
- https://learn.microsoft.com/azure/sap/workloads/planning-supported-configurations

### 1.1.8 Choose between lift and shift, lift-shift-migrate, and lift-shift-migrate to HANA (`o-1-1-8`)

Compare the source database and target architecture to select a migration path; a move to HANA is a distinct change from relocating an unchanged system.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/planning-guide
- https://learn.microsoft.com/azure/sap/workloads/planning-supported-configurations

### 1.1.9 Choose an appropriate SAP workload migration strategy and tools (`o-1-1-9`)

Choose assessment, transfer, and cutover tooling according to the source platform, target SAP configuration, and acceptable outage and validation process.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/planning-guide
- https://learn.microsoft.com/azure/sap/workloads/planning-supported-configurations

## 1.2 Design and implement an Azure environment to support SAP workloads

Use a governed Azure landing zone with deliberate identity boundaries, policy controls, and a management hierarchy for SAP resources.

- Use Azure role-based access control (RBAC) to grant least-privilege access at an appropriate scope.
- Apply Azure Policy for governance guardrails and compliance requirements across management groups, subscriptions, and resource groups.
- Separate authentication (proving identity) from authorization (permitted actions), and plan both for SAP workloads and SaaS integrations.

### 1.2.1 Design and implement authorization and access control for SAP workloads (`o-1-2-1`)

Map operators and automation identities to least-privilege Azure roles at the narrowest practical scope, and account for SAP-layer access separately.

**Sources:**
- https://learn.microsoft.com/azure/cloud-adoption-framework/ready/landing-zone/design-area/identity-access-landing-zones
- https://learn.microsoft.com/azure/cloud-adoption-framework/ready/landing-zone/design-area/governance
- https://learn.microsoft.com/azure/sap/workloads/planning-guide

### 1.2.2 Design and implement governance and compliance by using Azure Policy (`o-1-2-2`)

Use policy initiatives and assignments to audit or enforce required Azure configuration across the SAP landing-zone scope.

**Sources:**
- https://learn.microsoft.com/azure/cloud-adoption-framework/ready/landing-zone/design-area/identity-access-landing-zones
- https://learn.microsoft.com/azure/cloud-adoption-framework/ready/landing-zone/design-area/governance
- https://learn.microsoft.com/azure/sap/workloads/planning-guide

### 1.2.3 Design and implement authentication for SAP workloads (`o-1-2-3`)

Select and integrate identity mechanisms appropriate to the SAP workload and its Azure resources, then validate the identities used by people and services.

**Sources:**
- https://learn.microsoft.com/azure/cloud-adoption-framework/ready/landing-zone/design-area/identity-access-landing-zones
- https://learn.microsoft.com/azure/cloud-adoption-framework/ready/landing-zone/design-area/governance
- https://learn.microsoft.com/azure/sap/workloads/planning-guide

### 1.2.4 Design and implement authentication for SAP software as a service (SaaS) applications (`o-1-2-4`)

Plan the identity provider, sign-in flow, and federation requirements for SAP SaaS applications instead of treating VM authentication as equivalent.

**Sources:**
- https://learn.microsoft.com/azure/cloud-adoption-framework/ready/landing-zone/design-area/identity-access-landing-zones
- https://learn.microsoft.com/azure/cloud-adoption-framework/ready/landing-zone/design-area/governance
- https://learn.microsoft.com/azure/sap/workloads/planning-guide

### 1.2.5 Design and implement a management hierarchy, including management groups, subscriptions, and resource groups (`o-1-2-5`)

Place SAP subscriptions and resource groups beneath the enterprise management-group structure so policy, access, and billing inherit at intended scopes.

**Sources:**
- https://learn.microsoft.com/azure/cloud-adoption-framework/ready/landing-zone/design-area/identity-access-landing-zones
- https://learn.microsoft.com/azure/cloud-adoption-framework/ready/landing-zone/design-area/governance
- https://learn.microsoft.com/azure/sap/workloads/planning-guide

### 1.2.6 Design Azure landing zones for SAP (`o-1-2-6`)

Establish a workload landing zone with aligned identity, governance, network, security, and operations decisions before deploying SAP resources.

**Sources:**
- https://learn.microsoft.com/azure/cloud-adoption-framework/ready/landing-zone/design-area/identity-access-landing-zones
- https://learn.microsoft.com/azure/cloud-adoption-framework/ready/landing-zone/design-area/governance
- https://learn.microsoft.com/azure/sap/workloads/planning-guide

## 1.3 Design and implement integration with SAP RISE

Treat the RISE-operated SAP environment and customer-managed Azure services as connected but separately administered network and service boundaries.

- Select a private connectivity pattern based on address spaces, ownership, throughput, and connectivity to other networks.
- Confirm the RISE interface, routing, firewall, and name-resolution requirements with the RISE provider before implementing connectivity.
- For data and application integration, choose Azure services and runtimes that can reach the agreed RISE endpoints securely.

### 1.3.1 Design networking for SAP RISE (`o-1-3-1`)

Choose a network topology and private connectivity method that fits the RISE/ECS interface, customer Azure network, routing, and security requirements.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/rise-integration-services
- https://learn.microsoft.com/azure/sap/workloads/rise-integration-network

### 1.3.2 Implement networking for SAP RISE (`o-1-3-2`)

Configure the approved peering, VPN, or hybrid connectivity and validate routes, DNS, firewall rules, and the required communication ports end to end.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/rise-integration-services
- https://learn.microsoft.com/azure/sap/workloads/rise-integration-network

### 1.3.3 Design and implement Azure compute, network, and storage services with SAP RISE (`o-1-3-3`)

Place customer-managed services in Azure with the compute, network, and storage access they need to communicate with RISE without implying control over provider-managed systems.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/rise-integration-services
- https://learn.microsoft.com/azure/sap/workloads/rise-integration-network

### 1.3.4 Design and implement integration of data management services such as data archiving (`o-1-3-4`)

Choose a supported integration path and runtime for data movement or archiving, and verify that the SAP-side endpoint and Azure service can exchange the required data.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/rise-integration-services
- https://learn.microsoft.com/azure/sap/workloads/rise-integration-network

### 1.3.5 Design and implement integration of identity and security services with SAP RISE (`o-1-3-5`)

Coordinate identity, network boundaries, and security controls across the customer-managed Azure environment and the RISE-operated landscape.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/rise-integration-services
- https://learn.microsoft.com/azure/sap/workloads/rise-integration-network
