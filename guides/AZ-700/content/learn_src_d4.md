# AZ-700 Domain 4 research notes

Blueprint: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-700

Sources below were searched/fetched from public Microsoft Learn documentation. Notes are paraphrased; each objective is linked to its skill-group research.

## 4.1 — Design and implement Azure Private Link service and Azure private endpoints

Research summary: A private endpoint places a network interface with a private IP in a consumer VNet and maps it to a specific service resource. Private Link Service exposes a provider-owned service, commonly behind a Standard Load Balancer, to consumers privately. A private endpoint is a private path to one resource; approve the connection where required and separately control service authorization. DNS must resolve the service's normal name to the private endpoint address from each client network. On-premises clients reach private endpoints through VPN or ExpressRoute connectivity plus DNS forwarding; routing alone doesn't guarantee correct name resolution.

Sources:
- https://learn.microsoft.com/en-us/azure/private-link/private-link-overview
- https://learn.microsoft.com/en-us/azure/private-link/private-endpoint-overview
- https://learn.microsoft.com/en-us/azure/private-link/private-link-service-overview
- https://learn.microsoft.com/en-us/azure/private-link/private-endpoint-dns

### 4.1.1 — Plan private endpoints
Research note: Treat this as a plan private endpoints design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. A private endpoint is a private path to one resource; approve the connection where required and separately control service authorization.
Sources:
- https://learn.microsoft.com/en-us/azure/private-link/private-link-overview
- https://learn.microsoft.com/en-us/azure/private-link/private-endpoint-overview
- https://learn.microsoft.com/en-us/azure/private-link/private-link-service-overview
- https://learn.microsoft.com/en-us/azure/private-link/private-endpoint-dns

### 4.1.2 — Create private endpoints
Research note: Treat this as a create private endpoints design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. DNS must resolve the service's normal name to the private endpoint address from each client network.
Sources:
- https://learn.microsoft.com/en-us/azure/private-link/private-link-overview
- https://learn.microsoft.com/en-us/azure/private-link/private-endpoint-overview
- https://learn.microsoft.com/en-us/azure/private-link/private-link-service-overview
- https://learn.microsoft.com/en-us/azure/private-link/private-endpoint-dns

### 4.1.3 — Configure access to private endpoints
Research note: Treat this as a configure access to private endpoints design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. On-premises clients reach private endpoints through VPN or ExpressRoute connectivity plus DNS forwarding; routing alone doesn't guarantee correct name resolution.
Sources:
- https://learn.microsoft.com/en-us/azure/private-link/private-link-overview
- https://learn.microsoft.com/en-us/azure/private-link/private-endpoint-overview
- https://learn.microsoft.com/en-us/azure/private-link/private-link-service-overview
- https://learn.microsoft.com/en-us/azure/private-link/private-endpoint-dns

### 4.1.4 — Create a Private Link service
Research note: Treat this as a create a Private Link service design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. A private endpoint is a private path to one resource; approve the connection where required and separately control service authorization.
Sources:
- https://learn.microsoft.com/en-us/azure/private-link/private-link-overview
- https://learn.microsoft.com/en-us/azure/private-link/private-endpoint-overview
- https://learn.microsoft.com/en-us/azure/private-link/private-link-service-overview
- https://learn.microsoft.com/en-us/azure/private-link/private-endpoint-dns

### 4.1.5 — Integrate Private Link and Private Endpoint with DNS
Research note: Treat this as a integrate Private Link and Private Endpoint with DNS design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. DNS must resolve the service's normal name to the private endpoint address from each client network.
Sources:
- https://learn.microsoft.com/en-us/azure/private-link/private-link-overview
- https://learn.microsoft.com/en-us/azure/private-link/private-endpoint-overview
- https://learn.microsoft.com/en-us/azure/private-link/private-link-service-overview
- https://learn.microsoft.com/en-us/azure/private-link/private-endpoint-dns

### 4.1.6 — Integrate a Private Link service with on-premises clients
Research note: Treat this as a integrate a Private Link service with on-premises clients design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. On-premises clients reach private endpoints through VPN or ExpressRoute connectivity plus DNS forwarding; routing alone doesn't guarantee correct name resolution.
Sources:
- https://learn.microsoft.com/en-us/azure/private-link/private-link-overview
- https://learn.microsoft.com/en-us/azure/private-link/private-endpoint-overview
- https://learn.microsoft.com/en-us/azure/private-link/private-link-service-overview
- https://learn.microsoft.com/en-us/azure/private-link/private-endpoint-dns
## 4.2 — Design and implement service endpoints

Research summary: A service endpoint enables a subnet to reach a supported Azure service over the Azure backbone and lets the service apply a virtual-network rule. Unlike a private endpoint, the service keeps its public endpoint and DNS name. Enable the service endpoint on each relevant subnet, then configure the target service's network access rule. Service endpoint policies can restrict which service resources are reachable through the endpoint for supported services. Use Private Link when a private IP in the VNet and resource-specific private connectivity are required; service endpoints use service-side VNet identity.

Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-service-endpoints-overview
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-service-endpoint-policies-overview
- https://learn.microsoft.com/en-us/azure/private-link/private-link-overview

### 4.2.1 — Choose when to use a service endpoint
Research note: Treat this as a choose when to use a service endpoint design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Enable the service endpoint on each relevant subnet, then configure the target service's network access rule.
Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-service-endpoints-overview
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-service-endpoint-policies-overview
- https://learn.microsoft.com/en-us/azure/private-link/private-link-overview

### 4.2.2 — Create service endpoints
Research note: Treat this as a create service endpoints design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Service endpoint policies can restrict which service resources are reachable through the endpoint for supported services.
Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-service-endpoints-overview
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-service-endpoint-policies-overview
- https://learn.microsoft.com/en-us/azure/private-link/private-link-overview

### 4.2.3 — Configure service endpoint policies
Research note: Treat this as a configure service endpoint policies design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Use Private Link when a private IP in the VNet and resource-specific private connectivity are required; service endpoints use service-side VNet identity.
Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-service-endpoints-overview
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-service-endpoint-policies-overview
- https://learn.microsoft.com/en-us/azure/private-link/private-link-overview

### 4.2.4 — Configure access to service endpoints
Research note: Treat this as a configure access to service endpoints design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Enable the service endpoint on each relevant subnet, then configure the target service's network access rule.
Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-service-endpoints-overview
- https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-service-endpoint-policies-overview
- https://learn.microsoft.com/en-us/azure/private-link/private-link-overview
