# AZ-120 Domain 3 research pack

## Design and implement high availability and disaster recovery (HADR) — 20–25%

**Blueprint:** https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-120 (Skills measured as of April 17, 2026).

Research below was grounded in public Microsoft Learn pages located with `microsoft_docs_search` and reviewed with `microsoft_docs_fetch`. The source URLs are the pages actually retrieved. Notes paraphrase product guidance; the objective titles are the official blueprint wording.

## 3.1 Design and implement a high availability solution for SAP on Azure virtual machines

High availability addresses localized component or infrastructure failure within a region; protect all critical SAP tiers and dependencies.

- Availability sets and availability zones distribute VM placement across distinct failure boundaries; choose based on SAP support and regional design.
- SAP application HA requires protection of critical components, not only the database tier.
- Linux clusters require a fencing mechanism; Microsoft Learn documents Azure fencing agent and SBD options for Pacemaker configurations.

### 3.1.1 Design for service-level agreement (SLA) considerations (`o-3-1-1`)

Translate the required availability target into a supported architecture and review how the combined services and dependencies affect the system-level SLA.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/sap-high-availability-architecture-scenarios
- https://learn.microsoft.com/azure/sap/workloads/planning-supported-configurations
- https://learn.microsoft.com/azure/sap/workloads/high-availability-guide-suse-pacemaker
- https://learn.microsoft.com/azure/sap/workloads/proximity-placement-scenarios

### 3.1.2 Design and deploy SAP workloads into availability sets and availability zones (`o-3-1-2`)

Choose a supported placement design that distributes the SAP VMs across the intended Azure failure domains.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/sap-high-availability-architecture-scenarios
- https://learn.microsoft.com/azure/sap/workloads/planning-supported-configurations
- https://learn.microsoft.com/azure/sap/workloads/high-availability-guide-suse-pacemaker
- https://learn.microsoft.com/azure/sap/workloads/proximity-placement-scenarios

### 3.1.3 Design and implement load balancing for high availability (`o-3-1-3`)

Use a supported load-balancing design to direct SAP service traffic to healthy instances and align its probes and rules with the SAP architecture.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/sap-high-availability-architecture-scenarios
- https://learn.microsoft.com/azure/sap/workloads/planning-supported-configurations
- https://learn.microsoft.com/azure/sap/workloads/high-availability-guide-suse-pacemaker
- https://learn.microsoft.com/azure/sap/workloads/proximity-placement-scenarios

### 3.1.4 Configure clustering for HANA and SAP Central Services (SCS) (`o-3-1-4`)

Configure cluster resources and failover for the SAP HANA database or central services using the OS- and SAP-supported pattern.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/sap-high-availability-architecture-scenarios
- https://learn.microsoft.com/azure/sap/workloads/planning-supported-configurations
- https://learn.microsoft.com/azure/sap/workloads/high-availability-guide-suse-pacemaker
- https://learn.microsoft.com/azure/sap/workloads/proximity-placement-scenarios

### 3.1.5 Configure clustering for SQL (`o-3-1-5`)

Use an appropriate supported SQL clustering design and ensure the Azure infrastructure and SQL failover configuration are aligned.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/sap-high-availability-architecture-scenarios
- https://learn.microsoft.com/azure/sap/workloads/planning-supported-configurations
- https://learn.microsoft.com/azure/sap/workloads/high-availability-guide-suse-pacemaker
- https://learn.microsoft.com/azure/sap/workloads/proximity-placement-scenarios

### 3.1.6 Configure Pacemaker and STONITH (`o-3-1-6`)

Configure Pacemaker cluster membership and fencing so an unhealthy node can be isolated rather than left active against shared resources.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/sap-high-availability-architecture-scenarios
- https://learn.microsoft.com/azure/sap/workloads/planning-supported-configurations
- https://learn.microsoft.com/azure/sap/workloads/high-availability-guide-suse-pacemaker
- https://learn.microsoft.com/azure/sap/workloads/proximity-placement-scenarios

### 3.1.7 Configure an Azure fence agent or STONITH Block Device (SBD) (`o-3-1-7`)

Select and configure a supported Azure fencing method, such as the Azure fencing agent or an SBD device, for the Linux cluster design.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/sap-high-availability-architecture-scenarios
- https://learn.microsoft.com/azure/sap/workloads/planning-supported-configurations
- https://learn.microsoft.com/azure/sap/workloads/high-availability-guide-suse-pacemaker
- https://learn.microsoft.com/azure/sap/workloads/proximity-placement-scenarios

### 3.1.8 Design and configure storage-level replication for SAP workloads (`o-3-1-8`)

Select storage replication where it meets the SAP workload's consistency and recovery objectives, and coordinate it with application/database replication.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/sap-high-availability-architecture-scenarios
- https://learn.microsoft.com/azure/sap/workloads/planning-supported-configurations
- https://learn.microsoft.com/azure/sap/workloads/high-availability-guide-suse-pacemaker
- https://learn.microsoft.com/azure/sap/workloads/proximity-placement-scenarios

### 3.1.9 Configure restart of SAP systems, instances, and HANA databases (`o-3-1-9`)

Define and validate the restart behavior and dependency order for SAP services and database components after a VM or service recovery.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/sap-high-availability-architecture-scenarios
- https://learn.microsoft.com/azure/sap/workloads/planning-supported-configurations
- https://learn.microsoft.com/azure/sap/workloads/high-availability-guide-suse-pacemaker
- https://learn.microsoft.com/azure/sap/workloads/proximity-placement-scenarios

## 3.2 Design and implement a disaster recovery solution for SAP on Azure virtual machines

Disaster recovery protects against broader regional disruption and must include application dependencies, recovery sequencing, and rehearsed procedures.

- Regional DR is distinct from same-region HA; HA alone does not protect a workload from a widespread regional event.
- A DR plan must include dependent non-SAP services such as identity and DNS and define the recovery order.
- Use Azure Site Recovery or data-protection mechanisms as appropriate to the SAP component, and regularly test the end-to-end plan.

### 3.2.1 Design and implement an Azure Site Recovery strategy for an SAP infrastructure (`o-3-2-1`)

Choose replication and recovery plans for eligible SAP infrastructure components, accounting for the complete dependency chain and tested failover sequence.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/disaster-recovery-overview-guide
- https://learn.microsoft.com/azure/sap/workloads/disaster-recovery-sap-guide
- https://learn.microsoft.com/azure/backup/sap-hana-database-restore

### 3.2.2 Design a disaster recovery solution with regional considerations (`o-3-2-2`)

Select the secondary region and recovery architecture with data residency, service availability, capacity, distance, and recovery objectives in view.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/disaster-recovery-overview-guide
- https://learn.microsoft.com/azure/sap/workloads/disaster-recovery-sap-guide
- https://learn.microsoft.com/azure/backup/sap-hana-database-restore

### 3.2.3 Specify network configurations for disaster recovery (`o-3-2-3`)

Plan the DR site's address spaces, DNS, routes, connectivity, and failover network changes before initiating recovery.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/disaster-recovery-overview-guide
- https://learn.microsoft.com/azure/sap/workloads/disaster-recovery-sap-guide
- https://learn.microsoft.com/azure/backup/sap-hana-database-restore

### 3.2.4 Design a backup strategy to meet SLA requirements (`o-3-2-4`)

Translate recovery point and recovery time needs into backup frequency, retention, storage, and restore procedures for each SAP component.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/disaster-recovery-overview-guide
- https://learn.microsoft.com/azure/sap/workloads/disaster-recovery-sap-guide
- https://learn.microsoft.com/azure/backup/sap-hana-database-restore

### 3.2.5 Implement policies for backups and snapshots (`o-3-2-5`)

Apply backup policy schedules and retention, while treating snapshots as a complementary protection mechanism rather than a replacement for tested recovery.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/disaster-recovery-overview-guide
- https://learn.microsoft.com/azure/sap/workloads/disaster-recovery-sap-guide
- https://learn.microsoft.com/azure/backup/sap-hana-database-restore

### 3.2.6 Configure and validate snapshots and backups for SAP workloads (`o-3-2-6`)

Configure workload-aware protection and verify that the resulting recovery points are usable for the intended SAP restore scenario.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/disaster-recovery-overview-guide
- https://learn.microsoft.com/azure/sap/workloads/disaster-recovery-sap-guide
- https://learn.microsoft.com/azure/backup/sap-hana-database-restore

### 3.2.7 Perform backup and restore (`o-3-2-7`)

Select a valid recovery point and restore target, then validate the recovered database or SAP data before reconnecting dependent services.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/disaster-recovery-overview-guide
- https://learn.microsoft.com/azure/sap/workloads/disaster-recovery-sap-guide
- https://learn.microsoft.com/azure/backup/sap-hana-database-restore

### 3.2.8 Test disaster recovery (`o-3-2-8`)

Run documented failover and failback exercises that validate technical recovery, dependency order, network changes, and operational responsibilities.

**Sources:**
- https://learn.microsoft.com/azure/sap/workloads/disaster-recovery-overview-guide
- https://learn.microsoft.com/azure/sap/workloads/disaster-recovery-sap-guide
- https://learn.microsoft.com/azure/backup/sap-hana-database-restore
