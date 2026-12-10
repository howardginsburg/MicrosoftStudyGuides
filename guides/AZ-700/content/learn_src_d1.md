# AZ-700 Domain 1 research notes

Blueprint: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-700

Sources below were searched/fetched from public Microsoft Learn documentation. Notes are paraphrased; each objective is linked to its skill-group research.

## 1.1 — Design and implement IP addressing for Azure resources

Research summary: Plan address ranges without overlap, reserve room for growth, and size subnets for service-specific requirements. A VNet is a regional private address space; subnets organize workloads and provide the attachment point for subnet-scoped network services. Choose CIDRs that do not overlap with connected networks; leave space for future subnets and peering. Check each service's required subnet name, delegation, size, and exclusivity before deployment. A public IP prefix reserves a contiguous range; a custom IP prefix brings an organization's routable range into Azure after validation.

Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-networks-overview
- https://learn.microsoft.com/en-us/azure/virtual-network/ip-services/public-ip-address-prefix
- https://learn.microsoft.com/en-us/azure/virtual-network/ip-services/manage-custom-ip-address-prefix

### 1.1.1 — Plan and implement network segmentation and address spaces
Research note: Treat this as a plan and implement network segmentation and address spaces design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Choose CIDRs that do not overlap with connected networks; leave space for future subnets and peering.
Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-networks-overview
- https://learn.microsoft.com/en-us/azure/virtual-network/ip-services/public-ip-address-prefix
- https://learn.microsoft.com/en-us/azure/virtual-network/ip-services/manage-custom-ip-address-prefix

### 1.1.2 — Create a virtual network (VNet)
Research note: Treat this as a create a virtual network (VNet) design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Check each service's required subnet name, delegation, size, and exclusivity before deployment.
Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-networks-overview
- https://learn.microsoft.com/en-us/azure/virtual-network/ip-services/public-ip-address-prefix
- https://learn.microsoft.com/en-us/azure/virtual-network/ip-services/manage-custom-ip-address-prefix

### 1.1.3 — Plan and configure subnetting for services, including virtual network gateways, private endpoints, service endpoints, firewalls, application gateways, VNet-integrated platform services, and Azure Bastion
Research note: Treat this as a plan and configure subnetting for services, including virtual network gateways, private endpoints, service endpoints, firewalls, application gateways, VNet-integrated platform services, and Azure Bastion design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. A public IP prefix reserves a contiguous range; a custom IP prefix brings an organization's routable range into Azure after validation.
Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-networks-overview
- https://learn.microsoft.com/en-us/azure/virtual-network/ip-services/public-ip-address-prefix
- https://learn.microsoft.com/en-us/azure/virtual-network/ip-services/manage-custom-ip-address-prefix

### 1.1.4 — Plan and configure subnet delegation
Research note: Treat this as a plan and configure subnet delegation design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Choose CIDRs that do not overlap with connected networks; leave space for future subnets and peering.
Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-networks-overview
- https://learn.microsoft.com/en-us/azure/virtual-network/ip-services/public-ip-address-prefix
- https://learn.microsoft.com/en-us/azure/virtual-network/ip-services/manage-custom-ip-address-prefix

### 1.1.5 — Plan and configure shared or dedicated subnets
Research note: Treat this as a plan and configure shared or dedicated subnets design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Check each service's required subnet name, delegation, size, and exclusivity before deployment.
Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-networks-overview
- https://learn.microsoft.com/en-us/azure/virtual-network/ip-services/public-ip-address-prefix
- https://learn.microsoft.com/en-us/azure/virtual-network/ip-services/manage-custom-ip-address-prefix

### 1.1.6 — Create a Public IP Prefix
Research note: Treat this as a create a Public IP Prefix design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. A public IP prefix reserves a contiguous range; a custom IP prefix brings an organization's routable range into Azure after validation.
Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-networks-overview
- https://learn.microsoft.com/en-us/azure/virtual-network/ip-services/public-ip-address-prefix
- https://learn.microsoft.com/en-us/azure/virtual-network/ip-services/manage-custom-ip-address-prefix

### 1.1.7 — Choose when to use a public IP address prefix
Research note: Treat this as a choose when to use a public IP address prefix design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Choose CIDRs that do not overlap with connected networks; leave space for future subnets and peering.
Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-networks-overview
- https://learn.microsoft.com/en-us/azure/virtual-network/ip-services/public-ip-address-prefix
- https://learn.microsoft.com/en-us/azure/virtual-network/ip-services/manage-custom-ip-address-prefix

### 1.1.8 — Plan and implement a Custom IP address prefix (bring your own IP)
Research note: Treat this as a plan and implement a Custom IP address prefix (bring your own IP) design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Check each service's required subnet name, delegation, size, and exclusivity before deployment.
Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-networks-overview
- https://learn.microsoft.com/en-us/azure/virtual-network/ip-services/public-ip-address-prefix
- https://learn.microsoft.com/en-us/azure/virtual-network/ip-services/manage-custom-ip-address-prefix

### 1.1.9 — Create a public IP address
Research note: Treat this as a create a public IP address design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. A public IP prefix reserves a contiguous range; a custom IP prefix brings an organization's routable range into Azure after validation.
Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-networks-overview
- https://learn.microsoft.com/en-us/azure/virtual-network/ip-services/public-ip-address-prefix
- https://learn.microsoft.com/en-us/azure/virtual-network/ip-services/manage-custom-ip-address-prefix

### 1.1.10 — Associate public IP addresses to resources
Research note: Treat this as a associate public IP addresses to resources design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Choose CIDRs that do not overlap with connected networks; leave space for future subnets and peering.
Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-networks-overview
- https://learn.microsoft.com/en-us/azure/virtual-network/ip-services/public-ip-address-prefix
- https://learn.microsoft.com/en-us/azure/virtual-network/ip-services/manage-custom-ip-address-prefix
## 1.2 — Design and implement name resolution

Research summary: Choose the DNS authority and query path for each namespace. Azure-provided DNS resolves Azure names and linked private zones; custom DNS servers can be set on a VNet when workloads need domain services or centralized forwarding. Private DNS zone links make records resolvable from associated VNets; linking is distinct from record registration. Use conditional forwarding to bridge private Azure names and on-premises namespaces. Private Resolver inbound endpoints accept queries from connected networks; outbound endpoints apply forwarding rulesets.

Sources:
- https://learn.microsoft.com/en-us/azure/dns/dns-overview
- https://learn.microsoft.com/en-us/azure/dns/private-dns-overview
- https://learn.microsoft.com/en-us/azure/dns/dns-private-resolver-overview

### 1.2.1 — Design name resolution inside a VNet
Research note: Treat this as a design name resolution inside a VNet design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Private DNS zone links make records resolvable from associated VNets; linking is distinct from record registration.
Sources:
- https://learn.microsoft.com/en-us/azure/dns/dns-overview
- https://learn.microsoft.com/en-us/azure/dns/private-dns-overview
- https://learn.microsoft.com/en-us/azure/dns/dns-private-resolver-overview

### 1.2.2 — Configure DNS settings for a VNet
Research note: Treat this as a configure DNS settings for a VNet design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Use conditional forwarding to bridge private Azure names and on-premises namespaces.
Sources:
- https://learn.microsoft.com/en-us/azure/dns/dns-overview
- https://learn.microsoft.com/en-us/azure/dns/private-dns-overview
- https://learn.microsoft.com/en-us/azure/dns/dns-private-resolver-overview

### 1.2.3 — Design public DNS zones
Research note: Treat this as a design public DNS zones design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Private Resolver inbound endpoints accept queries from connected networks; outbound endpoints apply forwarding rulesets.
Sources:
- https://learn.microsoft.com/en-us/azure/dns/dns-overview
- https://learn.microsoft.com/en-us/azure/dns/private-dns-overview
- https://learn.microsoft.com/en-us/azure/dns/dns-private-resolver-overview

### 1.2.4 — Design private DNS zones
Research note: Treat this as a design private DNS zones design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Private DNS zone links make records resolvable from associated VNets; linking is distinct from record registration.
Sources:
- https://learn.microsoft.com/en-us/azure/dns/dns-overview
- https://learn.microsoft.com/en-us/azure/dns/private-dns-overview
- https://learn.microsoft.com/en-us/azure/dns/dns-private-resolver-overview

### 1.2.5 — Configure public and private DNS zones
Research note: Treat this as a configure public and private DNS zones design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Use conditional forwarding to bridge private Azure names and on-premises namespaces.
Sources:
- https://learn.microsoft.com/en-us/azure/dns/dns-overview
- https://learn.microsoft.com/en-us/azure/dns/private-dns-overview
- https://learn.microsoft.com/en-us/azure/dns/dns-private-resolver-overview

### 1.2.6 — Link a private DNS zone to a VNet
Research note: Treat this as a link a private DNS zone to a VNet design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Private Resolver inbound endpoints accept queries from connected networks; outbound endpoints apply forwarding rulesets.
Sources:
- https://learn.microsoft.com/en-us/azure/dns/dns-overview
- https://learn.microsoft.com/en-us/azure/dns/private-dns-overview
- https://learn.microsoft.com/en-us/azure/dns/dns-private-resolver-overview

### 1.2.7 — Design and implement Azure DNS Private Resolver
Research note: Treat this as a design and implement Azure DNS Private Resolver design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Private DNS zone links make records resolvable from associated VNets; linking is distinct from record registration.
Sources:
- https://learn.microsoft.com/en-us/azure/dns/dns-overview
- https://learn.microsoft.com/en-us/azure/dns/private-dns-overview
- https://learn.microsoft.com/en-us/azure/dns/dns-private-resolver-overview
## 1.3 — Design and implement VNet connectivity and routing

Research summary: Select direct VNet peering, hub-and-spoke service chaining, or centrally managed connectivity according to scale and inspection needs. Azure system routes provide baseline reachability; UDRs and BGP routes influence next-hop selection. Peering is non-transitive by default; gateway transit and an NVA/UDR can establish a deliberate transit path. Route selection uses longest-prefix matching; inspect effective routes and the next hop when a path is unexpected. NAT Gateway provides scalable outbound SNAT for an attached subnet and does not accept unsolicited inbound connections.

Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-peering-overview
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-networks-udr-overview
- https://learn.microsoft.com/en-us/azure/route-server/overview
- https://learn.microsoft.com/en-us/azure/nat-gateway/nat-overview

### 1.3.1 — Design service chaining, including gateway transit
Research note: Treat this as a design service chaining, including gateway transit design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Peering is non-transitive by default; gateway transit and an NVA/UDR can establish a deliberate transit path.
Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-peering-overview
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-networks-udr-overview
- https://learn.microsoft.com/en-us/azure/route-server/overview
- https://learn.microsoft.com/en-us/azure/nat-gateway/nat-overview

### 1.3.2 — Implement VNet peering
Research note: Treat this as a implement VNet peering design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Route selection uses longest-prefix matching; inspect effective routes and the next hop when a path is unexpected.
Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-peering-overview
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-networks-udr-overview
- https://learn.microsoft.com/en-us/azure/route-server/overview
- https://learn.microsoft.com/en-us/azure/nat-gateway/nat-overview

### 1.3.3 — Implement and manage virtual network connectivity by using Azure Virtual Network Manager
Research note: Treat this as a implement and manage virtual network connectivity by using Azure Virtual Network Manager design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. NAT Gateway provides scalable outbound SNAT for an attached subnet and does not accept unsolicited inbound connections.
Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-peering-overview
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-networks-udr-overview
- https://learn.microsoft.com/en-us/azure/route-server/overview
- https://learn.microsoft.com/en-us/azure/nat-gateway/nat-overview

### 1.3.4 — Design and implement user-defined routes (UDRs)
Research note: Treat this as a design and implement user-defined routes (UDRs) design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Peering is non-transitive by default; gateway transit and an NVA/UDR can establish a deliberate transit path.
Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-peering-overview
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-networks-udr-overview
- https://learn.microsoft.com/en-us/azure/route-server/overview
- https://learn.microsoft.com/en-us/azure/nat-gateway/nat-overview

### 1.3.5 — Associate a route table with a subnet
Research note: Treat this as a associate a route table with a subnet design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Route selection uses longest-prefix matching; inspect effective routes and the next hop when a path is unexpected.
Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-peering-overview
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-networks-udr-overview
- https://learn.microsoft.com/en-us/azure/route-server/overview
- https://learn.microsoft.com/en-us/azure/nat-gateway/nat-overview

### 1.3.6 — Configure forced tunneling
Research note: Treat this as a configure forced tunneling design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. NAT Gateway provides scalable outbound SNAT for an attached subnet and does not accept unsolicited inbound connections.
Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-peering-overview
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-networks-udr-overview
- https://learn.microsoft.com/en-us/azure/route-server/overview
- https://learn.microsoft.com/en-us/azure/nat-gateway/nat-overview

### 1.3.7 — Diagnose and resolve routing issues
Research note: Treat this as a diagnose and resolve routing issues design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Peering is non-transitive by default; gateway transit and an NVA/UDR can establish a deliberate transit path.
Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-peering-overview
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-networks-udr-overview
- https://learn.microsoft.com/en-us/azure/route-server/overview
- https://learn.microsoft.com/en-us/azure/nat-gateway/nat-overview

### 1.3.8 — Design and implement Azure Route Server
Research note: Treat this as a design and implement Azure Route Server design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Route selection uses longest-prefix matching; inspect effective routes and the next hop when a path is unexpected.
Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-peering-overview
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-networks-udr-overview
- https://learn.microsoft.com/en-us/azure/route-server/overview
- https://learn.microsoft.com/en-us/azure/nat-gateway/nat-overview

### 1.3.9 — Identify appropriate use cases for Azure NAT Gateway
Research note: Treat this as a identify appropriate use cases for Azure NAT Gateway design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. NAT Gateway provides scalable outbound SNAT for an attached subnet and does not accept unsolicited inbound connections.
Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-peering-overview
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-networks-udr-overview
- https://learn.microsoft.com/en-us/azure/route-server/overview
- https://learn.microsoft.com/en-us/azure/nat-gateway/nat-overview

### 1.3.10 — Implement Azure NAT Gateway
Research note: Treat this as a implement Azure NAT Gateway design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Peering is non-transitive by default; gateway transit and an NVA/UDR can establish a deliberate transit path.
Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-peering-overview
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-networks-udr-overview
- https://learn.microsoft.com/en-us/azure/route-server/overview
- https://learn.microsoft.com/en-us/azure/nat-gateway/nat-overview
## 1.4 — Monitor networks

Research summary: Build an operational loop from telemetry to diagnosis and remediation. Network Watcher provides topology, connection monitoring, packet-level diagnostics, and flow data for Azure IaaS; Azure Monitor aggregates metrics, logs, alerts, and network insights. Use Connection Monitor for ongoing end-to-end reachability and performance; Connection Troubleshoot tests a point-in-time path. IP flow verify identifies the NSG rule that permits or denies a specified flow; Next hop helps locate routing decisions. Treat Defender recommendations and attack paths as prioritized evidence to validate against architecture and risk.

Sources:
- https://learn.microsoft.com/en-us/azure/network-watcher/network-watcher-monitoring-overview
- https://learn.microsoft.com/en-us/azure/azure-monitor/insights/network-insights-overview
- https://learn.microsoft.com/en-us/azure/ddos-protection/ddos-protection-overview
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/concept-cloud-security-posture-management

### 1.4.1 — Configure monitoring, network diagnostics, and logs in Azure Network Watcher
Research note: Treat this as a configure monitoring, network diagnostics, and logs in Azure Network Watcher design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Use Connection Monitor for ongoing end-to-end reachability and performance; Connection Troubleshoot tests a point-in-time path.
Sources:
- https://learn.microsoft.com/en-us/azure/network-watcher/network-watcher-monitoring-overview
- https://learn.microsoft.com/en-us/azure/azure-monitor/insights/network-insights-overview
- https://learn.microsoft.com/en-us/azure/ddos-protection/ddos-protection-overview
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/concept-cloud-security-posture-management

### 1.4.2 — Monitor and troubleshoot network health by using Azure Network Watcher
Research note: Treat this as a monitor and troubleshoot network health by using Azure Network Watcher design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. IP flow verify identifies the NSG rule that permits or denies a specified flow; Next hop helps locate routing decisions.
Sources:
- https://learn.microsoft.com/en-us/azure/network-watcher/network-watcher-monitoring-overview
- https://learn.microsoft.com/en-us/azure/azure-monitor/insights/network-insights-overview
- https://learn.microsoft.com/en-us/azure/ddos-protection/ddos-protection-overview
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/concept-cloud-security-posture-management

### 1.4.3 — Monitor and troubleshoot networks by using Azure Monitor for Networks
Research note: Treat this as a monitor and troubleshoot networks by using Azure Monitor for Networks design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Treat Defender recommendations and attack paths as prioritized evidence to validate against architecture and risk.
Sources:
- https://learn.microsoft.com/en-us/azure/network-watcher/network-watcher-monitoring-overview
- https://learn.microsoft.com/en-us/azure/azure-monitor/insights/network-insights-overview
- https://learn.microsoft.com/en-us/azure/ddos-protection/ddos-protection-overview
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/concept-cloud-security-posture-management

### 1.4.4 — Activate and monitor distributed denial-of-service (DDoS) protection
Research note: Treat this as a activate and monitor distributed denial-of-service (DDoS) protection design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Use Connection Monitor for ongoing end-to-end reachability and performance; Connection Troubleshoot tests a point-in-time path.
Sources:
- https://learn.microsoft.com/en-us/azure/network-watcher/network-watcher-monitoring-overview
- https://learn.microsoft.com/en-us/azure/azure-monitor/insights/network-insights-overview
- https://learn.microsoft.com/en-us/azure/ddos-protection/ddos-protection-overview
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/concept-cloud-security-posture-management

### 1.4.5 — Evaluate network security recommendations identified by Microsoft Defender for Cloud Secure Score
Research note: Treat this as a evaluate network security recommendations identified by Microsoft Defender for Cloud Secure Score design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. IP flow verify identifies the NSG rule that permits or denies a specified flow; Next hop helps locate routing decisions.
Sources:
- https://learn.microsoft.com/en-us/azure/network-watcher/network-watcher-monitoring-overview
- https://learn.microsoft.com/en-us/azure/azure-monitor/insights/network-insights-overview
- https://learn.microsoft.com/en-us/azure/ddos-protection/ddos-protection-overview
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/concept-cloud-security-posture-management

### 1.4.6 — Evaluate network security recommendations identified by Microsoft Defender for Cloud attack path analysis
Research note: Treat this as a evaluate network security recommendations identified by Microsoft Defender for Cloud attack path analysis design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Treat Defender recommendations and attack paths as prioritized evidence to validate against architecture and risk.
Sources:
- https://learn.microsoft.com/en-us/azure/network-watcher/network-watcher-monitoring-overview
- https://learn.microsoft.com/en-us/azure/azure-monitor/insights/network-insights-overview
- https://learn.microsoft.com/en-us/azure/ddos-protection/ddos-protection-overview
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/concept-cloud-security-posture-management

### 1.4.7 — Identify network resources by using Cloud Security Explorer in Microsoft Defender for Cloud
Research note: Treat this as a identify network resources by using Cloud Security Explorer in Microsoft Defender for Cloud design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Use Connection Monitor for ongoing end-to-end reachability and performance; Connection Troubleshoot tests a point-in-time path.
Sources:
- https://learn.microsoft.com/en-us/azure/network-watcher/network-watcher-monitoring-overview
- https://learn.microsoft.com/en-us/azure/azure-monitor/insights/network-insights-overview
- https://learn.microsoft.com/en-us/azure/ddos-protection/ddos-protection-overview
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/concept-cloud-security-posture-management
