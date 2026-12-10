# AZ-120 Domain 4 research pack

## Maintain SAP workloads on Azure — 20–25%

**Blueprint:** https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-120 (Skills measured as of April 17, 2026).

Research below was grounded in public Microsoft Learn pages located with `microsoft_docs_search` and reviewed with `microsoft_docs_fetch`. The source URLs are the pages actually retrieved. Notes paraphrase product guidance; the objective titles are the official blueprint wording.

## 4.1 Optimize performance and costs

Use measurements and recommendations to tune the SAP workload, then align capacity and purchase commitments with observed usage.

- Azure Advisor provides recommendations, while the workload owner must validate that a recommendation fits SAP support and operational requirements.
- Reservation recommendations are calculated from historical hourly usage and simulated costs; regular shutdowns can affect recommendation availability.
- Archiving can reduce active data footprint, but it must preserve the application's retention and retrieval requirements.

### 4.1.1 Optimize performance and costs for an SAP workload by using Azure Advisor recommendations (`o-4-1-1`)

Review Advisor recommendations against SAP support and measured workload behavior before applying a change.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/planning-guide
- https://learn.microsoft.com/azure/cost-management-billing/reservations/reserved-instance-purchase-recommendations
- https://learn.microsoft.com/azure/sap/workloads/planning-guide-storage

### 4.1.2 Analyze and optimize network performance (`o-4-1-2`)

Measure latency and throughput on the actual SAP communication path, then address the constrained network segment rather than tuning unrelated resources.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/planning-guide
- https://learn.microsoft.com/azure/cost-management-billing/reservations/reserved-instance-purchase-recommendations
- https://learn.microsoft.com/azure/sap/workloads/planning-guide-storage

### 4.1.3 Optimize costs by using Azure Savings Plans or Reserved Instances for SAP virtual machines (`o-4-1-3`)

Compare commitment options with stable VM usage, term, scope, and flexibility requirements before purchasing.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/planning-guide
- https://learn.microsoft.com/azure/cost-management-billing/reservations/reserved-instance-purchase-recommendations
- https://learn.microsoft.com/azure/sap/workloads/planning-guide-storage

### 4.1.4 Optimize performance and costs by resizing Azure virtual machines (`o-4-1-4`)

Resize only after comparing observed CPU, memory, and SAP workload demand with a supported VM size and evaluating the cost and maintenance impact.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/planning-guide
- https://learn.microsoft.com/azure/cost-management-billing/reservations/reserved-instance-purchase-recommendations
- https://learn.microsoft.com/azure/sap/workloads/planning-guide-storage

### 4.1.5 Optimize storage costs (`o-4-1-5`)

Match storage tier and provisioned capacity/performance to measured workload needs while retaining SAP-supported performance and protection.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/planning-guide
- https://learn.microsoft.com/azure/cost-management-billing/reservations/reserved-instance-purchase-recommendations
- https://learn.microsoft.com/azure/sap/workloads/planning-guide-storage

### 4.1.6 Optimize data performance by using archiving (`o-4-1-6`)

Move eligible historical data to an archive strategy that reduces the active footprint while preserving SAP retrieval and retention requirements.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/planning-guide
- https://learn.microsoft.com/azure/cost-management-billing/reservations/reserved-instance-purchase-recommendations
- https://learn.microsoft.com/azure/sap/workloads/planning-guide-storage

### 4.1.7 Optimize performance and costs of SAP application servers and databases (`o-4-1-7`)

Use workload measurements across SAP application and database tiers to identify bottlenecks and tune the correct component.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/planning-guide
- https://learn.microsoft.com/azure/cost-management-billing/reservations/reserved-instance-purchase-recommendations
- https://learn.microsoft.com/azure/sap/workloads/planning-guide-storage

## 4.2 Monitor and maintain SAP on Azure

Combine Azure resource telemetry with SAP-specific monitoring and operational tools so teams can observe and maintain the whole landscape.

- Azure Monitor for SAP solutions collects data from Azure infrastructure and SAP components through configured providers and uses Log Analytics and workbooks.
- Azure Center for SAP solutions can register supported existing systems and provides visualization, management, and monitoring capabilities.
- The SAP LaMa connector for Azure supports selected VM and managed-disk lifecycle actions and is available for SAP LaMa Enterprise Edition.

### 4.2.1 Monitor Azure virtual machines by using Azure Monitor (`o-4-2-1`)

Use Azure Monitor metrics, logs, and alerts to observe VM health and performance relevant to the SAP workload.

**Sources:**
- https://learn.microsoft.com/azure/sap/monitor/about-azure-monitor-sap-solutions
- https://learn.microsoft.com/azure/sap/center-sap-solutions/quickstart-register-system-cli
- https://learn.microsoft.com/azure/sap/workloads/lama-installation
- https://learn.microsoft.com/azure/backup/sap-hana-database-restore

### 4.2.2 Monitor high availability by using Azure Monitor (`o-4-2-2`)

Collect cluster and availability telemetry so operators can detect health changes and investigate failover behavior.

**Sources:**
- https://learn.microsoft.com/azure/sap/monitor/about-azure-monitor-sap-solutions
- https://learn.microsoft.com/azure/sap/center-sap-solutions/quickstart-register-system-cli
- https://learn.microsoft.com/azure/sap/workloads/lama-installation
- https://learn.microsoft.com/azure/backup/sap-hana-database-restore

### 4.2.3 Monitor storage by using Azure Monitor (`o-4-2-3`)

Track storage performance and health signals and correlate them with SAP database or application symptoms.

**Sources:**
- https://learn.microsoft.com/azure/sap/monitor/about-azure-monitor-sap-solutions
- https://learn.microsoft.com/azure/sap/center-sap-solutions/quickstart-register-system-cli
- https://learn.microsoft.com/azure/sap/workloads/lama-installation
- https://learn.microsoft.com/azure/backup/sap-hana-database-restore

### 4.2.4 Monitor networking by using Azure Monitor and Azure Network Watcher (`o-4-2-4`)

Use monitoring and diagnostic tools to investigate connectivity, routing, and network performance between SAP tiers.

**Sources:**
- https://learn.microsoft.com/azure/sap/monitor/about-azure-monitor-sap-solutions
- https://learn.microsoft.com/azure/sap/center-sap-solutions/quickstart-register-system-cli
- https://learn.microsoft.com/azure/sap/workloads/lama-installation
- https://learn.microsoft.com/azure/backup/sap-hana-database-restore

### 4.2.5 Configure Azure Monitor for SAP solutions (`o-4-2-5`)

Deploy the SAP monitoring resource and configure the providers for the Azure VMs, SAP HANA, SAP NetWeaver, or HA components that need observation.

**Sources:**
- https://learn.microsoft.com/azure/sap/monitor/about-azure-monitor-sap-solutions
- https://learn.microsoft.com/azure/sap/center-sap-solutions/quickstart-register-system-cli
- https://learn.microsoft.com/azure/sap/workloads/lama-installation
- https://learn.microsoft.com/azure/backup/sap-hana-database-restore

### 4.2.6 Manage backups by using Azure Backup (`o-4-2-6`)

Use Azure Backup protection and recovery workflows for supported SAP HANA databases on Azure VMs, and validate restore operations.

**Sources:**
- https://learn.microsoft.com/azure/sap/monitor/about-azure-monitor-sap-solutions
- https://learn.microsoft.com/azure/sap/center-sap-solutions/quickstart-register-system-cli
- https://learn.microsoft.com/azure/sap/workloads/lama-installation
- https://learn.microsoft.com/azure/backup/sap-hana-database-restore

### 4.2.7 Start and stop SAP systems by using Azure Center for SAP solutions (`o-4-2-7`)

Use Azure Center's supported SAP system management operations and confirm system dependencies and operational authorization.

**Sources:**
- https://learn.microsoft.com/azure/sap/monitor/about-azure-monitor-sap-solutions
- https://learn.microsoft.com/azure/sap/center-sap-solutions/quickstart-register-system-cli
- https://learn.microsoft.com/azure/sap/workloads/lama-installation
- https://learn.microsoft.com/azure/backup/sap-hana-database-restore

### 4.2.8 Manage virtual instances by using Azure Center for SAP solutions (`o-4-2-8`)

Use Azure Center to view and manage supported registered SAP virtual instances and verify the system is in a supported configuration.

**Sources:**
- https://learn.microsoft.com/azure/sap/monitor/about-azure-monitor-sap-solutions
- https://learn.microsoft.com/azure/sap/center-sap-solutions/quickstart-register-system-cli
- https://learn.microsoft.com/azure/sap/workloads/lama-installation
- https://learn.microsoft.com/azure/backup/sap-hana-database-restore

### 4.2.9 Implement the SAP Landscape Management (LaMa) connector for Azure (`o-4-2-9`)

Configure the Azure connector for SAP LaMa Enterprise Edition and meet its VM, subnet, and managed-host prerequisites.

**Sources:**
- https://learn.microsoft.com/azure/sap/monitor/about-azure-monitor-sap-solutions
- https://learn.microsoft.com/azure/sap/center-sap-solutions/quickstart-register-system-cli
- https://learn.microsoft.com/azure/sap/workloads/lama-installation
- https://learn.microsoft.com/azure/backup/sap-hana-database-restore
