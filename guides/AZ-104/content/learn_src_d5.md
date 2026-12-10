# AZ-104 Domain 5 — Monitor and maintain Azure resources: Microsoft Learn source pack

Research was grounded in public Microsoft Learn search results and fetched first-party pages. The notes below are concise paraphrases for authoring; objective labels quote the official Skills Measured outline.

## 5.1 Monitor resources in Azure

### 5.1.1 — Interpret metrics in Azure Monitor
Metrics are numeric time-series values with dimensions and aggregation; use Metrics Explorer to chart resource performance and health.

Sources:
- https://learn.microsoft.com/en-us/azure/azure-monitor/metrics/data-platform-metrics

### 5.1.2 — Configure log settings in Azure Monitor
Diagnostic settings route supported resource logs and metrics to destinations such as Log Analytics, Storage, or Event Hubs; resource logs are not automatically collected everywhere.

Sources:
- https://learn.microsoft.com/en-us/azure/azure-monitor/platform/diagnostic-settings

### 5.1.3 — Query and analyze logs in Azure Monitor
Log Analytics stores tables queried with Kusto Query Language; filter early, project relevant columns, and aggregate with summarize.

Sources:
- https://learn.microsoft.com/en-us/azure/azure-monitor/logs/log-analytics-tutorial

### 5.1.4 — Set up alert rules, action groups, and alert processing rules in Azure Monitor
Alert rules evaluate metric, log, or activity conditions; action groups define notifications/actions and processing rules can suppress or modify alert handling.

Sources:
- https://learn.microsoft.com/en-us/azure/azure-monitor/alerts/alerts-overview
- https://learn.microsoft.com/en-us/azure/azure-monitor/alerts/action-groups
- https://learn.microsoft.com/en-us/azure/azure-monitor/alerts/alerts-processing-rules

### 5.1.5 — Configure and interpret monitoring of virtual machines, storage accounts, and networks by using Azure Monitor Insights
Insights provide curated views and workbooks for supported resource types; collection configuration and agents determine available telemetry.

Sources:
- https://learn.microsoft.com/en-us/azure/azure-monitor/insights/insights-overview
- https://learn.microsoft.com/en-us/azure/azure-monitor/vm/vminsights-overview

### 5.1.6 — Use Azure Network Watcher and Connection monitor
Network Watcher includes diagnostics for connectivity and routing; Connection Monitor tracks end-to-end connectivity over time and exposes latency and reachability.

Sources:
- https://learn.microsoft.com/en-us/azure/network-watcher/network-watcher-overview
- https://learn.microsoft.com/en-us/azure/network-watcher/connection-monitor-overview

## 5.2 Implement backup and recovery

### 5.2.1 — Create a Recovery Services vault
A Recovery Services vault stores backup and Site Recovery metadata for supported workloads; vault redundancy and region influence resilience and recovery planning.

Sources:
- https://learn.microsoft.com/en-us/azure/backup/backup-azure-recovery-services-vault-overview

### 5.2.2 — Create an Azure Backup vault
A Backup vault supports Azure Backup for eligible data sources; select the vault type that matches the workload and backup architecture.

Sources:
- https://learn.microsoft.com/en-us/azure/backup/backup-vault-overview

### 5.2.3 — Create and configure a backup policy
A backup policy defines schedule, retention, and supported backup settings; associate protected instances with the policy and review operational limits.

Sources:
- https://learn.microsoft.com/en-us/azure/backup/backup-azure-vms-introduction

### 5.2.4 — Perform backup and restore operations by using Azure Backup
Back up supported resources to a vault and restore to an appropriate target using a recovery point; verify permissions, networking, and restore options.

Sources:
- https://learn.microsoft.com/en-us/azure/backup/backup-azure-arm-restore-vms

### 5.2.5 — Configure Azure Site Recovery for Azure resources
Site Recovery replicates supported workloads to a recovery location and maintains recovery points and replication health.

Sources:
- https://learn.microsoft.com/en-us/azure/site-recovery/site-recovery-overview

### 5.2.6 — Perform a failover to a secondary region by using Site Recovery
Test failover validates recovery without disrupting primary workloads; planned and unplanned failovers support different outage conditions and require post-failover steps.

Sources:
- https://learn.microsoft.com/en-us/azure/site-recovery/azure-to-azure-tutorial-failover-failback

### 5.2.7 — Configure and interpret reports and alerts for backups
Use Backup monitoring and reports to review job status, protected items, and policy compliance; alerts surface failed or unhealthy operations.

Sources:
- https://learn.microsoft.com/en-us/azure/backup/backup-azure-monitoring-built-in-monitor
