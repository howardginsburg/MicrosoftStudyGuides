# Domain 2 research

Research is grouped by objective.

## 2.2.3 Deploy Azure services with virtual machine (VM) extensions on
non–Azure machines

Azure Arc-enabled servers can use supported VM extensions to perform management and configuration tasks on connected machines outside Azure.

- The Azure Monitor agent extension supports log collection; Custom Script can download and run scripts.
- An extension has its own operating-system, network, region, and permission requirements in addition to the Arc prerequisites.
- Azure Connected Machine Resource Administrator includes extension deployment permissions and can also delete Arc-enabled server resources.

Sources:
- https://learn.microsoft.com/en-us/azure/azure-arc/servers/manage-vm-extensions


## 2.1.1 Deploy and manage Windows Admin Center on-premises and in the Azure portal

Windows Admin Center is a browser-based management platform available through an on-premises gateway or the Azure portal.

- The Administration Mode gateway uses PowerShell and WMI over WinRM to manage target machines.
- Windows Admin Center in Azure can manage supported Azure VMs and Arc-enabled servers without an inbound public IP or VPN to the managed machine.

Sources:
- https://learn.microsoft.com/en-us/windows-server/manage/windows-admin-center/understand/what-is
- https://learn.microsoft.com/en-us/windows-server/manage/windows-admin-center/azure/manage-arc-hybrid-machines

## 2.1.2 Configure remote management by using PowerShell, including double-hop and Just Enough Administration (JEA)

The PowerShell second-hop problem occurs when a remote session on one server must access another resource without delegated credentials.

- JEA constrains commands available in a session and can address second-hop scenarios.
- CredSSP caches credentials on the intermediate machine, increasing exposure if that machine is compromised.

Sources:
- https://learn.microsoft.com/en-us/powershell/scripting/security/remoting/ps-remoting-second-hop

Additional PowerShell example source: https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/invoke-command

## 2.1.3 Configure and manage remote Secure Shell (SSH)

OpenSSH supports encrypted remote sign-in to Windows servers using an SSH client.

- Windows Server 2025 includes OpenSSH by default, but the sshd service must be enabled for server access.
- The standard OpenSSH server firewall rule allows TCP port 22; check that the rule and service are enabled.

Sources:
- https://learn.microsoft.com/en-us/windows-server/administration/openssh/openssh_install_firstuse

## 2.1.4 Configure and manage remote desktop access

Remote Desktop provides an interactive remote session when the host, user permissions, and network path are configured.

- The target must have Remote Desktop enabled, the user must be allowed, and the firewall must permit the connection.
- Network Level Authentication authenticates a user before establishing the remote session.

Sources:
- https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/remotepc/remote-desktop-allow-access

## 2.2.1 Implement Azure Arc–enabled Windows Server instances

Azure Arc-enabled servers represents supported non-Azure servers as Azure resources for hybrid management.

- The Azure Connected Machine agent connects a supported physical or virtual machine hosted outside Azure.
- Each connected machine has an Azure resource ID and can use supported Azure management capabilities.

Sources:
- https://learn.microsoft.com/en-us/azure/azure-arc/servers/overview

## 2.2.2 Implement device configuration by using Azure Arc

Azure machine configuration audits or configures operating-system and application settings on supported Azure and Arc-enabled machines.

- Azure Policy can assign machine configurations across a scope; configurations are distinct from policy definitions.
- Audit reports state; Apply and Autocorrect applies a configuration and corrects drift.

Sources:
- https://learn.microsoft.com/en-us/azure/governance/machine-configuration/overview/01-overview-concepts

## 2.2.4 Manage updates by using Azure Update Manager

Azure Update Manager assesses and orchestrates operating-system updates across supported Azure and Arc-enabled machines.

- Maintenance configurations define scheduled update windows and target machines.
- The dashboard reports missing updates; pre- and post-events can invoke automation around a maintenance window.

Sources:
- https://learn.microsoft.com/en-us/azure/azure-arc/servers/cloud-native/patch-management

## 2.2.5 Create and run Azure Automation runbooks

Azure Automation runbooks define automation jobs; a Hybrid Runbook Worker can execute them on a machine with access to local resources.

- The supported extension-based Hybrid Runbook Worker does not depend on the legacy Log Analytics agent.
- A runbook job targets a worker group; an available worker in that group picks up the job.

Sources:
- https://learn.microsoft.com/en-us/azure/automation/automation-hybrid-runbook-worker

- Create and test runbooks before publishing them; production jobs run the published version. A PowerShell runbook can receive parameters and emit command output.
- https://learn.microsoft.com/en-us/azure/automation/learn/automation-tutorial-runbook-textual
