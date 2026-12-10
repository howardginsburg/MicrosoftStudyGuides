# Domain 7 research — INCOMPLETE

Only the objectives below have been researched; all other blueprint objectives remain outstanding.

## 7.1.6 Configure data collection rules for Azure Monitor

An Azure Monitor data collection rule (DCR) defines collection and routing instructions and can optionally specify transformations.

- A DCR is control-plane configuration, not the telemetry destination or a resource through which the telemetry itself flows.
- For Azure Monitor agent scenarios, associations connect monitored resources to DCRs; one rule can be associated with multiple resources.
- A DCR can select event and performance data and route it to configured destinations; transformations are optional.

Sources:
- https://learn.microsoft.com/en-us/azure/azure-monitor/data-collection/data-collection-rule-overview


## 7.1.1 Monitor by using Performance Monitor

Performance Monitor displays counters that describe resource and process behavior.

- Counters can help distinguish CPU, memory, disk, and network bottlenecks.
- Compare related counters over time rather than interpreting a single spike as a diagnosis.

Sources:
- https://learn.microsoft.com/en-us/troubleshoot/windows-server/performance/troubleshoot-performance-problems-in-windows

## 7.1.2 Create and configure data collector sets

Data collector sets record selected performance counters over time for later analysis.

- A collector set specifies counters, sampling interval, and output settings.
- Performance Monitor or the logman command can create and run a counter collection.

Sources:
- https://learn.microsoft.com/en-us/troubleshoot/windows-server/performance/troubleshoot-performance-problems-in-windows

## 7.1.3 Monitor servers and configure alerts by using Windows Admin Center

Windows Admin Center provides a server management view and integration paths for Azure monitoring and alerts.

- The Azure Monitor integration provides links to configure monitoring and alerts for an onboarded server.
- The older integration article describes the retired Log Analytics agent; current VM insights uses Azure Monitor agent and data collection rules.

Sources:
- https://learn.microsoft.com/en-us/windows-server/manage/windows-admin-center/azure/azure-monitor
- https://learn.microsoft.com/en-us/azure/azure-monitor/vm/vminsights-migrate-agent

## 7.1.4 Analyze by using the System Insights feature of Windows Server

System Insights uses local predictive analytics to forecast selected Windows Server resource usage.

- Built-in capabilities include CPU, networking, total storage, and per-volume consumption forecasting.
- Data is collected and analyzed locally; predictions are also published to the event log.

Sources:
- https://learn.microsoft.com/en-us/windows-server/manage/system-insights/overview

## 7.1.5 Manage event logs

Windows event logs record system, security, application, and role-specific events for investigation.

- Custom views can filter events by time, level, event ID, user, and computer across logs.
- Event subscriptions support centralized collection using collector-initiated or source-initiated modes.

Sources:
- https://learn.microsoft.com/en-us/training/modules/manage-monitor-event-logs/

## 7.1.7 Create alerts

Azure Monitor alert rules evaluate signals and conditions for selected resources and can trigger action groups.

- An alert rule defines the monitored resources, signal, and condition.
- An action group can send notifications or start automation when an alert fires.

Sources:
- https://learn.microsoft.com/en-us/azure/azure-monitor/alerts/alerts-overview

## 7.1.8 Monitor Azure Virtual Machines performance by using VM Insights

VM insights provides monitoring views for Azure and hybrid virtual machines.

- Azure Monitor agent uses a data collection rule to specify VM insights data collection.
- The dependency agent is optional for VM insights and is needed when collecting process and dependency data for the Map feature.

Sources:
- https://learn.microsoft.com/en-us/azure/virtual-machines/monitor-vm
- https://learn.microsoft.com/en-us/azure/azure-monitor/vm/vminsights-migrate-agent

## 7.2.1 Troubleshoot connectivity issues

Begin connectivity investigations by identifying the failing source, destination, protocol, and scope.

- Check the client's address, subnet mask, gateway, and DNS configuration before changing services.
- Test the destination by IP and then name to help distinguish network connectivity from name resolution.
- ICMP echo tests depend on ICMP being permitted; a blocked ping alone does not establish that the application port is unreachable.

Sources:
- https://learn.microsoft.com/en-us/windows-server/networking/dns/troubleshoot/troubleshoot-dns-client

## 7.2.2 Troubleshoot name resolution

Name-resolution troubleshooting checks client configuration, DNS reachability, query responses, and caching.

- Use ipconfig /all to check configured DNS servers and suffixes.
- Nslookup can query a DNS server without using the Windows DNS client cache.
- If a fully qualified name resolves but the short name does not, examine the DNS suffix configuration.

Sources:
- https://learn.microsoft.com/en-us/windows-server/networking/dns/troubleshoot/troubleshoot-dns-client

## 7.2.3 Troubleshoot Windows Update

Investigate the failing update, error code, installation stage, and update source before choosing a repair.

- Review the WindowsUpdateClient Operational log and related System and Application events.
- Check whether a restart is pending and whether the update applies to the installed Windows version and architecture.
- Windows Update failures can also be associated with missing prerequisites, superseded updates, or component-store issues.

Sources:
- https://learn.microsoft.com/en-us/troubleshoot/windows-server/installing-updates-features-roles/troubleshoot-windows-server-update-guidance

## 7.2.4 Troubleshoot Time service

Windows Time synchronization depends on a valid time source and working network and name resolution.

- A dead gateway, name-resolution failure, high latency, or inaccurate time source can disrupt synchronization.
- Investigate the server's selected source and configuration alongside relevant service events.
- Time source hierarchy and reliable source selection matter in domain environments.

Sources:
- https://learn.microsoft.com/en-us/troubleshoot/windows-server/active-directory/configure-authoritative-time-server

## 7.2.5 Troubleshoot performance issues

Performance troubleshooting correlates user symptoms and timing with measurements of relevant resources.

- Collect a baseline and compare it with measurements during the slow period.
- Performance Monitor counters and data collector sets can capture processor, memory, disk, and network behavior.
- Consider workload changes and related event logs when interpreting a resource bottleneck.

Sources:
- https://learn.microsoft.com/en-us/troubleshoot/windows-server/performance/troubleshoot-performance-problems-in-windows

## 7.2.6 Troubleshoot VM and Azure Arc extension issues

Extension failures require checking both the management agent and extension-specific deployment status and logs.

- For an Arc-enabled server, check the Connected Machine agent and dependent services with azcmagent show.
- Inspect the extension deployment status in the Azure portal and the extension manager and extension-specific logs on the machine.
- The Windows Arc extension manager log is under ProgramData\GuestConfig\ext_mgr_logs.
- An Azure Windows VM's Guest Agent must be ready for extension operations; its status and logs support diagnosis.

Sources:
- https://learn.microsoft.com/en-us/azure/azure-arc/servers/troubleshoot-vm-extensions
- https://learn.microsoft.com/en-us/troubleshoot/azure/virtual-machines/windows/windows-azure-guest-agent

## 7.2.7 Troubleshoot disk encryption issues

BitLocker troubleshooting distinguishes a locked volume, unavailable recovery material, and physical or metadata damage.

- Check protection and lock status and locate the matching recovery key through the organization's approved recovery process.
- A severely damaged volume may require repair-bde with valid recovery material and, for corrupt metadata, a matching key package.
- Repair-bde overwrites its output volume; protect existing data on the intended destination first.

Sources:
- https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/repair-bde

## 7.2.8 Troubleshoot storage issues

Storage investigations begin with disk and volume status, device connectivity, event evidence, and data protection.

- Disk Management can show an offline or missing disk, a foreign dynamic disk, and volume health.
- A missing disk may have a power, cable, controller, or disk problem; investigate the path before reactivation.
- A healthy volume with a file system but no drive letter may require an assigned drive letter.

Sources:
- https://learn.microsoft.com/en-us/troubleshoot/windows-server/backup-and-storage/troubleshoot-disk-management

## 7.3.1 Restore objects from AD Recycle Bin

Active Directory Recycle Bin enables recovery of eligible deleted directory objects and their preserved attributes.

- Enable the optional feature before the deletion; enabling it is irreversible.
- Deleted objects can be restored using Active Directory Administrative Center or Restore-ADObject while they remain recoverable.
- Restored objects retain linked and non-linked attributes, including group memberships, when supported by the feature.

Sources:
- https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/get-started/adac/active-directory-recycle-bin

## 7.3.2 Recover AD database by using Directory Services Restore Mode

Directory Services Restore Mode (DSRM) starts a domain controller for directory recovery without normal AD DS operation.

- A system-state restore requires a suitable trusted backup and the DSRM administrator password.
- A nonauthoritative restore allows replication partners to bring directory data up to date; authoritative recovery requires the documented additional procedure.
- Forest recovery requires a coordinated plan for each domain and careful selection of trusted backups.

Sources:
- https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/forest-recovery-guide/ad-forest-recovery-determine-how-to-recover

## 7.3.3 Recover SYSVOL

SYSVOL stores domain policy and logon-script content and is replicated between domain controllers.

- For DFSR-replicated SYSVOL, follow the documented authoritative or nonauthoritative recovery procedure for the situation.
- During forest recovery, an authoritative SYSVOL synchronization can use msDFSR-Options or a suitable system-state restore with wbadmin -authsysvol.
- Verify DFS Replication events and SYSVOL/NETLOGON availability after recovery.

Sources:
- https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/forest-recovery-guide/ad-forest-recovery-authoritative-recovery-sysvol

## 7.3.4 Troubleshoot AD replication

AD replication troubleshooting identifies the affected replication partners, naming context, error, and last successful replication.

- Repadmin /showrepl reports inbound replication status and errors for a DC.
- DNS resolution, connectivity, time, authentication, and replication topology can all affect replication.
- Inspect directory service event logs and correct the underlying cause before forcing synchronization.

Sources:
- https://learn.microsoft.com/en-us/troubleshoot/windows-server/active-directory/diagnose-replication-failures

## 7.3.5 Troubleshoot on-premises AD

A structured AD DS investigation narrows symptoms to domain controller discovery, DNS, authentication, replication, or directory service health.

- Check whether the issue affects all users and DCs or only one site, account, or service.
- Review directory service and system events and verify DNS configuration and DC reachability.
- Compare affected and healthy DCs and validate replication before concluding that data is absent.

Sources:
- https://learn.microsoft.com/en-us/troubleshoot/windows-server/active-directory/diagnose-replication-failures

## 7.3.6 Troubleshoot Kerberos and authentication issues

Kerberos diagnosis correlates the client, target service, domain controller, error code, and ticket information.

- Incorrect or duplicate service principal names can prevent a service ticket from being issued or used.
- Clock skew and DNS or DC connectivity can also cause authentication failures.
- Use klist and service/SPN inspection with relevant security and system events to narrow the failure.

Sources:
- https://learn.microsoft.com/en-us/troubleshoot/windows-server/windows-security/kerberos-authentication-troubleshooting-guidance

## 7.3.7 Troubleshoot secure channel and computer account trust issues

A domain member's secure channel depends on its computer account and shared machine credentials with the domain.

- Test-ComputerSecureChannel checks the local domain member's channel and can repair it with appropriate credentials.
- Verify DNS, DC reachability, and the computer account state before repair.
- The cmdlet is intended for domain member computers and may return misleading results on domain controllers; use DC-specific tools there.

Sources:
- https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/test-computersecurechannel
