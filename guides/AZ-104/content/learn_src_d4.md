# AZ-104 Domain 4 — Implement and manage virtual networking: Microsoft Learn source pack

Research was grounded in public Microsoft Learn search results and fetched first-party pages. The notes below are concise paraphrases for authoring; objective labels quote the official Skills Measured outline.

## 4.1 Configure and manage virtual networks in Azure

### 4.1.1 — Create and configure virtual networks and subnets
A VNet defines a private address space split into nonoverlapping subnets; plan ranges to avoid overlap with peered and on-premises networks.

Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-networks-overview
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-peering-overview

### 4.1.2 — Create and configure virtual network peering
Peering connects VNets over the Microsoft backbone; configure both sides and account for address overlap, gateway transit, and forwarded traffic settings.

Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-peering-overview

### 4.1.3 — Configure public IP addresses
A public IP resource provides an internet-routable endpoint when associated with a supported resource; choose SKU, allocation, and routing requirements.

Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/ip-services/public-ip-addresses

### 4.1.4 — Configure user-defined routes
Route tables override or supplement system routes for a subnet; select a next-hop type and avoid unintended routing loops or black holes.

Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-networks-udr-overview

### 4.1.5 — Troubleshoot network connectivity
Use Network Watcher tools such as IP flow verify, next hop, connection troubleshoot, and effective security rules to isolate path failures.

Sources:
- https://learn.microsoft.com/en-us/azure/network-watcher/network-watcher-connectivity-portal

## 4.2 Configure secure access to virtual networks

### 4.2.1 — Create and configure network security groups (NSGs) and application security groups
NSGs filter inbound and outbound traffic by priority-ordered rules; ASGs let rules refer to groups of NICs instead of repeating IP addresses.

Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview
- https://learn.microsoft.com/en-us/azure/virtual-network/application-security-groups

### 4.2.2 — Evaluate effective security rules in NSGs
Effective rules combine applicable subnet and NIC NSGs; lower numerical priority is evaluated first and the first matching rule determines the result.

Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/application-security-groups

### 4.2.3 — Implement Azure Bastion
Bastion provides browser-based RDP/SSH access to VMs over TLS without requiring public IP addresses on those VMs.

Sources:
- https://learn.microsoft.com/en-us/azure/bastion/bastion-overview

### 4.2.4 — Configure service endpoints for Azure platform as a service (PaaS)
A service endpoint extends a VNet identity to a supported service and lets the service firewall allow selected subnet traffic while its endpoint remains public.

Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-service-endpoints-overview

### 4.2.5 — Configure private endpoints for Azure PaaS
A private endpoint places a network interface with a private IP in a VNet for a specific service resource; DNS must resolve the service name to that endpoint.

Sources:
- https://learn.microsoft.com/en-us/azure/private-link/private-endpoint-overview

## 4.3 Configure name resolution and load balancing

### 4.3.1 — Configure Azure DNS
Azure DNS hosts public DNS zones and private DNS zones; link private zones to VNets for name resolution within connected networks.

Sources:
- https://learn.microsoft.com/en-us/azure/dns/dns-overview
- https://learn.microsoft.com/en-us/azure/load-balancer/load-balancer-overview

### 4.3.2 — Configure an internal or public load balancer
Azure Load Balancer distributes TCP/UDP flows at Layer 4; select a public or private frontend, backend pool, health probe, and rules.

Sources:
- https://learn.microsoft.com/en-us/azure/load-balancer/load-balancer-overview

### 4.3.3 — Troubleshoot load balancing
Check backend health, probe configuration, rules, NSG and route behavior, and frontend reachability; a probe marks an instance eligible for new flows.

Sources:
- https://learn.microsoft.com/en-us/azure/application-gateway/overview
