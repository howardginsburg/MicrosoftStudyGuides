# Domain 3 research — INCOMPLETE

Only the objectives below have been researched; all other blueprint objectives remain outstanding.

## 3.1.7 Configure GPU partitioning

Hyper-V can provide GPU acceleration either by dedicating a physical device to a VM or by partitioning a GPU among VMs.

- Discrete Device Assignment (DDA) dedicates a physical GPU to at most one VM.
- Beginning with Windows Server 2025, GPU partitioning gives multiple VMs dedicated fractions of a physical GPU.
- GPU partitioning uses SR-IOV to provide a hardware-backed security boundary; verify hardware, driver, and host requirements before deployment.

Sources:
- https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/plan/plan-for-gpu-acceleration-in-windows-server


## 3.1.1 Enable Enhanced Session Mode

Enhanced Session Mode provides a richer VMConnect session through the Hyper-V host.

- It uses Remote Desktop Protocol over the host connection and can redirect resources such as the clipboard and drives.
- Guest support and configuration are required; a basic console connection is not the same as an enhanced session.

Sources:
- https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/features-terminology

## 3.1.3 Enable nested virtualization

Nested virtualization exposes virtualization capabilities to a VM so it can run a hypervisor and nested VMs.

- It is useful for labs, development, and training.
- Hyper-V's nested virtualization feature requires a supported configuration; the overview specifies Generation 2 VMs.

Sources:
- https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/features-terminology

## 3.1.4 Configure VM memory settings

Dynamic Memory adjusts a VM's assigned memory based on demand and configured bounds.

- The VM has startup, minimum, and maximum memory values.
- The guest operating system must support Dynamic Memory and the feature must be enabled.

Sources:
- https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/features-terminology

## 3.1.5 Configure integration services

Hyper-V integration services provide host-to-guest functions that improve management and operation.

- Heartbeat helps the host detect whether the guest is responsive.
- Time synchronization, guest shutdown, backup integration, and data exchange are separate services with distinct purposes.

Sources:
- https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/features-terminology

## 3.1.8 Manage VM checkpoints

A checkpoint captures a VM at a point in time for potential rollback.

- Production checkpoints use guest backup mechanisms such as VSS for application-consistent snapshots.
- Standard checkpoints capture VM state, including memory and devices, and are not application consistent.

Sources:
- https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/features-terminology

## 3.1.9 Implement high availability for Hyper-V VMs

A Hyper-V failover cluster provides local high availability for VMs across cluster nodes.

- When a node fails, the cluster can restart an affected VM on another node.
- Hyper-V Replica instead maintains an asynchronous copy for disaster recovery and does not replace local failover clustering.

Sources:
- https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/replication-overview

## 3.1.10 Manage Hyper-V virtual hard disks

Hyper-V virtual hard disks are files that provide storage to virtual machines.

- VHDX supports larger disks than the older VHD format and provides additional resilience features.
- A differencing disk records changes separately from its parent disk.

Sources:
- https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/features-terminology

## 3.1.13 Configure Hyper-V Virtual Switch

The Hyper-V Virtual Switch is a software-based Layer 2 Ethernet switch that connects VM adapters to networks.

- VM network adapters connect to ports on a virtual switch.
- Features include port ACLs, DHCP Guard, and traffic management capabilities.

Sources:
- https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/virtual-switch

## 3.1.14 Configure Hyper-V Replica

Hyper-V Replica asynchronously replicates a VM to another host for disaster recovery.

- Available replication intervals include 30 seconds, 5 minutes, and 15 minutes.
- Test failover validates a replica without disrupting the production VM; planned failover shuts down the primary and sends remaining changes.

Sources:
- https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/replication-overview

## 3.1.2 Manage VMs remotely by using PowerShell, PowerShell Direct, and SSH Direct for Linux guests

Remote PowerShell uses network remoting, while PowerShell Direct connects from the local Hyper-V host to a supported Windows guest without guest network connectivity.

- PowerShell Direct requires a running local VM, Hyper-V administrative access on the host, and valid guest credentials.
- Enter-PSSession -VMName provides an interactive PowerShell Direct session; Invoke-Command can run a script block.
- Linux SSH Direct uses a host-to-guest Hyper-V socket path and requires a compatible guest SSH service and integration support.

Sources:
- https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/powershell-direct
- https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/make-integration-service

## 3.1.6 Configure device assignment

Discrete Device Assignment (DDA) passes an entire supported PCIe device through from the Hyper-V host to a VM.

- Validate host and device compatibility and configure the VM before assignment.
- Dismount the device from the host and assign it to the guest using its PCI location path.
- The guest uses a supported device driver; removing the device from the VM allows it to be returned to the host.

Sources:
- https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/deploy/deploying-graphics-devices-using-dda

## 3.1.11 Configure Hyper-V network adapter

A Hyper-V virtual network adapter attaches a VM to a virtual switch and controls guest connectivity.

- Connect the virtual adapter to an appropriate external, internal, or private switch.
- Adapter settings include options such as MAC address and VLAN assignment, subject to the design.
- A disconnected adapter or wrong switch can isolate a guest even when its IP configuration looks correct.

Sources:
- https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/virtual-switch

## 3.1.12 Configure network interface card (NIC) teaming on the Hyper-V host and VM

Teaming combines network paths for availability and, depending on configuration and traffic, bandwidth distribution.

- Switch Embedded Teaming (SET) integrates supported physical adapters into the Hyper-V virtual switch.
- Guest NIC teaming uses multiple virtual adapters and requires the applicable Hyper-V adapter teaming setting and guest configuration.
- Validate supported host, adapter, switch, and team configurations for the Windows Server version.

Sources:
- https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/virtual-switch
- https://learn.microsoft.com/en-us/powershell/module/hyper-v/set-vmnetworkadapter

## 3.2.1 Manage storage for Windows Server VMs in Azure

Azure managed disks provide durable storage for VM operating-system and data disks; some VM sizes also provide local temporary storage.

- Choose disk type and size based on capacity, throughput, latency, availability, and cost.
- Attach and initialize data disks in the guest as needed; use supported snapshots and backup for recovery.
- Local temporary disk data is not persistent and some VM sizes have no local temporary disk.

Sources:
- https://learn.microsoft.com/en-us/azure/virtual-machines/managed-disks-overview
- https://learn.microsoft.com/en-us/azure/virtual-machines/azure-vms-no-temp-disk

## 3.2.2 Manage capacity, including resizing and VM scale sets

Azure VM resizing changes a VM's capacity, while Virtual Machine Scale Sets manage groups of VM instances.

- Available sizes depend on region, cluster capacity, quota, and VM configuration.
- A resize can require deallocation and may restart the VM; assess availability and potential temporary-disk effects.
- Scale sets support centralized management and scaling instances in response to configured demand or schedules.

Sources:
- https://learn.microsoft.com/en-us/azure/virtual-machines/sizes/resize-vm
- https://learn.microsoft.com/en-us/azure/virtual-machine-scale-sets/overview

## 3.2.3 Manage availability sets and zones

Availability sets distribute VMs across fault and update domains; availability zones provide physically separate locations in a region.

- An availability set helps reduce correlated infrastructure and planned-maintenance impact within its scope.
- Deploy application instances across zones to withstand the loss of an individual zone where supported.
- Use multiple workload instances and appropriate load distribution; a single instance does not provide application redundancy.

Sources:
- https://learn.microsoft.com/en-us/azure/virtual-machines/availability
- https://learn.microsoft.com/en-us/azure/virtual-machines/availability-set-overview

## 3.2.4 Manage just-in-time (JIT) VM access and Azure Bastion

JIT VM access limits management-port exposure for a requested time and source; Azure Bastion brokers RDP and SSH to VMs.

- JIT can temporarily allow authorized source addresses to selected management ports via supported network controls.
- Azure Bastion connects to a VM using its private IP; the target VM does not require its own public IP for Bastion.
- Both approaches still require appropriate identity and guest authentication.

Sources:
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/enable-just-in-time-access
- https://learn.microsoft.com/en-us/azure/bastion/bastion-overview

## 3.2.5 Manage Azure Virtual Machines network configuration

An Azure VM connects to a virtual network through network interfaces, IP configurations, and applicable network security controls.

- A NIC belongs to a virtual-network subnet and carries one or more IP configurations.
- Network security groups can filter inbound and outbound traffic by rules at supported scopes.
- Private connectivity, DNS, routing, guest firewall, and NSG rules can each affect reachability.

Sources:
- https://learn.microsoft.com/en-us/azure/virtual-machines/windows/connect-rdp
- https://learn.microsoft.com/en-us/azure/virtual-network/network-overview
