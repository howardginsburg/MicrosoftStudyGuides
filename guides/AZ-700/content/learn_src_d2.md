# AZ-700 Domain 2 research notes

Blueprint: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-700

Sources below were searched/fetched from public Microsoft Learn documentation. Notes are paraphrased; each objective is linked to its skill-group research.

## 2.1 — Design, implement, and manage a site-to-site VPN connection

Research summary: Azure VPN Gateway creates encrypted connectivity over the public internet. A site-to-site connection pairs an Azure VPN gateway with a customer edge device and a local network gateway that describes the remote network. Size the gateway against tunnel count, throughput, required features, and resilience; all tunnels share gateway capacity. Route-based VPNs support dynamic routing and broad interoperability; policy-based VPNs use explicitly configured traffic selectors and have narrower scenarios. For resiliency, design redundant on-premises devices/links and an appropriate active-active or zone-redundant Azure gateway; validate matching IPsec/IKE parameters.

Sources:
- https://learn.microsoft.com/en-us/azure/vpn-gateway/vpn-gateway-about-vpngateways
- https://learn.microsoft.com/en-us/azure/vpn-gateway/design
- https://learn.microsoft.com/en-us/azure/vpn-gateway/vpn-gateway-troubleshoot

### 2.1.1 — Design a site-to-site VPN connection, including for high availability
Research note: Treat this as a design a site-to-site VPN connection, including for high availability design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Size the gateway against tunnel count, throughput, required features, and resilience; all tunnels share gateway capacity.
Sources:
- https://learn.microsoft.com/en-us/azure/vpn-gateway/vpn-gateway-about-vpngateways
- https://learn.microsoft.com/en-us/azure/vpn-gateway/design
- https://learn.microsoft.com/en-us/azure/vpn-gateway/vpn-gateway-troubleshoot

### 2.1.2 — Select an appropriate virtual network gateway stock-keeping unit (SKU) for site-to-site VPN requirements
Research note: Treat this as a select an appropriate virtual network gateway stock-keeping unit (SKU) for site-to-site VPN requirements design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Route-based VPNs support dynamic routing and broad interoperability; policy-based VPNs use explicitly configured traffic selectors and have narrower scenarios.
Sources:
- https://learn.microsoft.com/en-us/azure/vpn-gateway/vpn-gateway-about-vpngateways
- https://learn.microsoft.com/en-us/azure/vpn-gateway/design
- https://learn.microsoft.com/en-us/azure/vpn-gateway/vpn-gateway-troubleshoot

### 2.1.3 — Implement a site-to-site VPN connection
Research note: Treat this as a implement a site-to-site VPN connection design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. For resiliency, design redundant on-premises devices/links and an appropriate active-active or zone-redundant Azure gateway; validate matching IPsec/IKE parameters.
Sources:
- https://learn.microsoft.com/en-us/azure/vpn-gateway/vpn-gateway-about-vpngateways
- https://learn.microsoft.com/en-us/azure/vpn-gateway/design
- https://learn.microsoft.com/en-us/azure/vpn-gateway/vpn-gateway-troubleshoot

### 2.1.4 — Identify when to use a policy-based VPN versus a route-based VPN connection
Research note: Treat this as a identify when to use a policy-based VPN versus a route-based VPN connection design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Size the gateway against tunnel count, throughput, required features, and resilience; all tunnels share gateway capacity.
Sources:
- https://learn.microsoft.com/en-us/azure/vpn-gateway/vpn-gateway-about-vpngateways
- https://learn.microsoft.com/en-us/azure/vpn-gateway/design
- https://learn.microsoft.com/en-us/azure/vpn-gateway/vpn-gateway-troubleshoot

### 2.1.5 — Create and configure a local network gateway
Research note: Treat this as a create and configure a local network gateway design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Route-based VPNs support dynamic routing and broad interoperability; policy-based VPNs use explicitly configured traffic selectors and have narrower scenarios.
Sources:
- https://learn.microsoft.com/en-us/azure/vpn-gateway/vpn-gateway-about-vpngateways
- https://learn.microsoft.com/en-us/azure/vpn-gateway/design
- https://learn.microsoft.com/en-us/azure/vpn-gateway/vpn-gateway-troubleshoot

### 2.1.6 — Create and configure an IPsec/Internet Key Exchange (IKE) policy
Research note: Treat this as a create and configure an IPsec/Internet Key Exchange (IKE) policy design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. For resiliency, design redundant on-premises devices/links and an appropriate active-active or zone-redundant Azure gateway; validate matching IPsec/IKE parameters.
Sources:
- https://learn.microsoft.com/en-us/azure/vpn-gateway/vpn-gateway-about-vpngateways
- https://learn.microsoft.com/en-us/azure/vpn-gateway/design
- https://learn.microsoft.com/en-us/azure/vpn-gateway/vpn-gateway-troubleshoot

### 2.1.7 — Create and configure a virtual network gateway
Research note: Treat this as a create and configure a virtual network gateway design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Size the gateway against tunnel count, throughput, required features, and resilience; all tunnels share gateway capacity.
Sources:
- https://learn.microsoft.com/en-us/azure/vpn-gateway/vpn-gateway-about-vpngateways
- https://learn.microsoft.com/en-us/azure/vpn-gateway/design
- https://learn.microsoft.com/en-us/azure/vpn-gateway/vpn-gateway-troubleshoot

### 2.1.8 — Diagnose and resolve virtual network gateway connectivity issues
Research note: Treat this as a diagnose and resolve virtual network gateway connectivity issues design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Route-based VPNs support dynamic routing and broad interoperability; policy-based VPNs use explicitly configured traffic selectors and have narrower scenarios.
Sources:
- https://learn.microsoft.com/en-us/azure/vpn-gateway/vpn-gateway-about-vpngateways
- https://learn.microsoft.com/en-us/azure/vpn-gateway/design
- https://learn.microsoft.com/en-us/azure/vpn-gateway/vpn-gateway-troubleshoot

### 2.1.9 — Implement Azure Extended Network
Research note: Treat this as a implement Azure Extended Network design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. For resiliency, design redundant on-premises devices/links and an appropriate active-active or zone-redundant Azure gateway; validate matching IPsec/IKE parameters.
Sources:
- https://learn.microsoft.com/en-us/azure/vpn-gateway/vpn-gateway-about-vpngateways
- https://learn.microsoft.com/en-us/azure/vpn-gateway/design
- https://learn.microsoft.com/en-us/azure/vpn-gateway/vpn-gateway-troubleshoot
## 2.2 — Design, implement, and manage a point-to-site VPN connection

Research summary: Point-to-site VPN gives individual client devices encrypted access to an Azure VNet. Choose gateway capacity, supported tunnel protocol, client platform, and identity method together, then distribute the matching client profile. Azure VPN Gateway supports OpenVPN, IKEv2, or SSTP depending on gateway/SKU and client configuration; verify current compatibility. Authentication choices include certificate, RADIUS, and Microsoft Entra ID for supported OpenVPN configurations. Client address pools must not overlap with connected network ranges; troubleshoot profile, routes, credentials, and client logs in sequence.

Sources:
- https://learn.microsoft.com/en-us/azure/vpn-gateway/point-to-site-about
- https://learn.microsoft.com/en-us/azure/vpn-gateway/point-to-site-how-to-radius-ps
- https://learn.microsoft.com/en-us/azure/vpn-gateway/point-to-site-entra-gateway

### 2.2.1 — Select an appropriate virtual network gateway SKU for point-to-site VPN requirements
Research note: Treat this as a select an appropriate virtual network gateway SKU for point-to-site VPN requirements design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Azure VPN Gateway supports OpenVPN, IKEv2, or SSTP depending on gateway/SKU and client configuration; verify current compatibility.
Sources:
- https://learn.microsoft.com/en-us/azure/vpn-gateway/point-to-site-about
- https://learn.microsoft.com/en-us/azure/vpn-gateway/point-to-site-how-to-radius-ps
- https://learn.microsoft.com/en-us/azure/vpn-gateway/point-to-site-entra-gateway

### 2.2.2 — Select and configure a tunnel type
Research note: Treat this as a select and configure a tunnel type design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Authentication choices include certificate, RADIUS, and Microsoft Entra ID for supported OpenVPN configurations.
Sources:
- https://learn.microsoft.com/en-us/azure/vpn-gateway/point-to-site-about
- https://learn.microsoft.com/en-us/azure/vpn-gateway/point-to-site-how-to-radius-ps
- https://learn.microsoft.com/en-us/azure/vpn-gateway/point-to-site-entra-gateway

### 2.2.3 — Select an appropriate authentication method
Research note: Treat this as a select an appropriate authentication method design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Client address pools must not overlap with connected network ranges; troubleshoot profile, routes, credentials, and client logs in sequence.
Sources:
- https://learn.microsoft.com/en-us/azure/vpn-gateway/point-to-site-about
- https://learn.microsoft.com/en-us/azure/vpn-gateway/point-to-site-how-to-radius-ps
- https://learn.microsoft.com/en-us/azure/vpn-gateway/point-to-site-entra-gateway

### 2.2.4 — Configure RADIUS authentication
Research note: Treat this as a configure RADIUS authentication design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Azure VPN Gateway supports OpenVPN, IKEv2, or SSTP depending on gateway/SKU and client configuration; verify current compatibility.
Sources:
- https://learn.microsoft.com/en-us/azure/vpn-gateway/point-to-site-about
- https://learn.microsoft.com/en-us/azure/vpn-gateway/point-to-site-how-to-radius-ps
- https://learn.microsoft.com/en-us/azure/vpn-gateway/point-to-site-entra-gateway

### 2.2.5 — Configure authentication by using Microsoft Entra ID
Research note: Treat this as a configure authentication by using Microsoft Entra ID design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Authentication choices include certificate, RADIUS, and Microsoft Entra ID for supported OpenVPN configurations.
Sources:
- https://learn.microsoft.com/en-us/azure/vpn-gateway/point-to-site-about
- https://learn.microsoft.com/en-us/azure/vpn-gateway/point-to-site-how-to-radius-ps
- https://learn.microsoft.com/en-us/azure/vpn-gateway/point-to-site-entra-gateway

### 2.2.6 — Implement a VPN client configuration file
Research note: Treat this as a implement a VPN client configuration file design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Client address pools must not overlap with connected network ranges; troubleshoot profile, routes, credentials, and client logs in sequence.
Sources:
- https://learn.microsoft.com/en-us/azure/vpn-gateway/point-to-site-about
- https://learn.microsoft.com/en-us/azure/vpn-gateway/point-to-site-how-to-radius-ps
- https://learn.microsoft.com/en-us/azure/vpn-gateway/point-to-site-entra-gateway

### 2.2.7 — Diagnose and resolve client-side and authentication issues
Research note: Treat this as a diagnose and resolve client-side and authentication issues design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Azure VPN Gateway supports OpenVPN, IKEv2, or SSTP depending on gateway/SKU and client configuration; verify current compatibility.
Sources:
- https://learn.microsoft.com/en-us/azure/vpn-gateway/point-to-site-about
- https://learn.microsoft.com/en-us/azure/vpn-gateway/point-to-site-how-to-radius-ps
- https://learn.microsoft.com/en-us/azure/vpn-gateway/point-to-site-entra-gateway

### 2.2.8 — Specify Azure requirements for Always On VPN
Research note: Treat this as a specify Azure requirements for Always On VPN design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Authentication choices include certificate, RADIUS, and Microsoft Entra ID for supported OpenVPN configurations.
Sources:
- https://learn.microsoft.com/en-us/azure/vpn-gateway/point-to-site-about
- https://learn.microsoft.com/en-us/azure/vpn-gateway/point-to-site-how-to-radius-ps
- https://learn.microsoft.com/en-us/azure/vpn-gateway/point-to-site-entra-gateway

### 2.2.9 — Specify Azure requirements for Azure Network Adapter
Research note: Treat this as a specify Azure requirements for Azure Network Adapter design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Client address pools must not overlap with connected network ranges; troubleshoot profile, routes, credentials, and client logs in sequence.
Sources:
- https://learn.microsoft.com/en-us/azure/vpn-gateway/point-to-site-about
- https://learn.microsoft.com/en-us/azure/vpn-gateway/point-to-site-how-to-radius-ps
- https://learn.microsoft.com/en-us/azure/vpn-gateway/point-to-site-entra-gateway
## 2.3 — Design and implement Azure ExpressRoute

Research summary: ExpressRoute connects a customer network to Microsoft through a connectivity provider or direct model, using private Layer 3 connectivity and BGP route exchange. Circuit peering types determine which Microsoft destinations are reachable. A circuit includes redundant connections at a peering location, but end-to-end resilience also depends on customer equipment, paths, and distinct locations. Private peering connects Azure VNets; Microsoft peering is for supported Microsoft public services. Global Reach links customer sites through ExpressRoute. FastPath can bypass the virtual network gateway for supported traffic; ExpressRoute itself doesn't encrypt traffic by default.

Sources:
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-introduction
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-circuit-peerings
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-faqs
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-global-reach

### 2.3.1 — Select an ExpressRoute connectivity model
Research note: Treat this as a select an ExpressRoute connectivity model design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. A circuit includes redundant connections at a peering location, but end-to-end resilience also depends on customer equipment, paths, and distinct locations.
Sources:
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-introduction
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-circuit-peerings
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-faqs
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-global-reach

### 2.3.2 — Select an appropriate ExpressRoute SKU and tier
Research note: Treat this as a select an appropriate ExpressRoute SKU and tier design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Private peering connects Azure VNets; Microsoft peering is for supported Microsoft public services. Global Reach links customer sites through ExpressRoute.
Sources:
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-introduction
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-circuit-peerings
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-faqs
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-global-reach

### 2.3.3 — Design and implement ExpressRoute to meet requirements, including cross-region connectivity, redundancy, and disaster recovery
Research note: Treat this as a design and implement ExpressRoute to meet requirements, including cross-region connectivity, redundancy, and disaster recovery design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. FastPath can bypass the virtual network gateway for supported traffic; ExpressRoute itself doesn't encrypt traffic by default.
Sources:
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-introduction
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-circuit-peerings
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-faqs
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-global-reach

### 2.3.4 — Design and implement ExpressRoute options, including Global Reach, FastPath, and ExpressRoute Direct
Research note: Treat this as a design and implement ExpressRoute options, including Global Reach, FastPath, and ExpressRoute Direct design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. A circuit includes redundant connections at a peering location, but end-to-end resilience also depends on customer equipment, paths, and distinct locations.
Sources:
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-introduction
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-circuit-peerings
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-faqs
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-global-reach

### 2.3.5 — Choose between Azure private peering only, Microsoft peering only, or both
Research note: Treat this as a choose between Azure private peering only, Microsoft peering only, or both design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Private peering connects Azure VNets; Microsoft peering is for supported Microsoft public services. Global Reach links customer sites through ExpressRoute.
Sources:
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-introduction
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-circuit-peerings
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-faqs
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-global-reach

### 2.3.6 — Configure Azure private peering
Research note: Treat this as a configure Azure private peering design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. FastPath can bypass the virtual network gateway for supported traffic; ExpressRoute itself doesn't encrypt traffic by default.
Sources:
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-introduction
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-circuit-peerings
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-faqs
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-global-reach

### 2.3.7 — Configure Microsoft peering
Research note: Treat this as a configure Microsoft peering design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. A circuit includes redundant connections at a peering location, but end-to-end resilience also depends on customer equipment, paths, and distinct locations.
Sources:
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-introduction
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-circuit-peerings
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-faqs
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-global-reach

### 2.3.8 — Create and configure an ExpressRoute gateway
Research note: Treat this as a create and configure an ExpressRoute gateway design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Private peering connects Azure VNets; Microsoft peering is for supported Microsoft public services. Global Reach links customer sites through ExpressRoute.
Sources:
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-introduction
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-circuit-peerings
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-faqs
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-global-reach

### 2.3.9 — Connect a virtual network to an ExpressRoute circuit
Research note: Treat this as a connect a virtual network to an ExpressRoute circuit design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. FastPath can bypass the virtual network gateway for supported traffic; ExpressRoute itself doesn't encrypt traffic by default.
Sources:
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-introduction
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-circuit-peerings
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-faqs
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-global-reach

### 2.3.10 — Recommend a route advertisement configuration
Research note: Treat this as a recommend a route advertisement configuration design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. A circuit includes redundant connections at a peering location, but end-to-end resilience also depends on customer equipment, paths, and distinct locations.
Sources:
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-introduction
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-circuit-peerings
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-faqs
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-global-reach

### 2.3.11 — Configure encryption over ExpressRoute
Research note: Treat this as a configure encryption over ExpressRoute design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Private peering connects Azure VNets; Microsoft peering is for supported Microsoft public services. Global Reach links customer sites through ExpressRoute.
Sources:
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-introduction
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-circuit-peerings
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-faqs
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-global-reach

### 2.3.12 — Implement Bidirectional Forwarding Detection
Research note: Treat this as a implement Bidirectional Forwarding Detection design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. FastPath can bypass the virtual network gateway for supported traffic; ExpressRoute itself doesn't encrypt traffic by default.
Sources:
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-introduction
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-circuit-peerings
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-faqs
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-global-reach

### 2.3.13 — Diagnose and resolve ExpressRoute connection issues
Research note: Treat this as a diagnose and resolve ExpressRoute connection issues design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. A circuit includes redundant connections at a peering location, but end-to-end resilience also depends on customer equipment, paths, and distinct locations.
Sources:
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-introduction
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-circuit-peerings
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-faqs
- https://learn.microsoft.com/en-us/azure/expressroute/expressroute-global-reach
## 2.4 — Design and implement an Azure Virtual WAN architecture

Research summary: Virtual WAN is a managed hub-and-spoke networking service for branch, user, ExpressRoute, and VNet connectivity. Standard Virtual WAN adds hub routing and transit capabilities; select it when the design needs those services. Basic Virtual WAN is limited to site-to-site VPN; Standard supports VPN, ExpressRoute, user VPN, VNet transit, and hub routing. Gateway scale units determine aggregate gateway capacity; plan by expected concurrent traffic rather than branch count alone. Virtual hub route tables control association and propagation; validate branch-to-branch and VNet transit intent.

Sources:
- https://learn.microsoft.com/en-us/azure/virtual-wan/virtual-wan-about
- https://learn.microsoft.com/en-us/azure/virtual-wan/virtual-wan-global-transit-network-architecture
- https://learn.microsoft.com/en-us/azure/virtual-wan/about-virtual-hub-routing

### 2.4.1 — Select a Virtual WAN SKU
Research note: Treat this as a select a Virtual WAN SKU design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Basic Virtual WAN is limited to site-to-site VPN; Standard supports VPN, ExpressRoute, user VPN, VNet transit, and hub routing.
Sources:
- https://learn.microsoft.com/en-us/azure/virtual-wan/virtual-wan-about
- https://learn.microsoft.com/en-us/azure/virtual-wan/virtual-wan-global-transit-network-architecture
- https://learn.microsoft.com/en-us/azure/virtual-wan/about-virtual-hub-routing

### 2.4.2 — Design a Virtual WAN architecture, including selecting types and services
Research note: Treat this as a design a Virtual WAN architecture, including selecting types and services design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Gateway scale units determine aggregate gateway capacity; plan by expected concurrent traffic rather than branch count alone.
Sources:
- https://learn.microsoft.com/en-us/azure/virtual-wan/virtual-wan-about
- https://learn.microsoft.com/en-us/azure/virtual-wan/virtual-wan-global-transit-network-architecture
- https://learn.microsoft.com/en-us/azure/virtual-wan/about-virtual-hub-routing

### 2.4.3 — Create a virtual hub in Virtual WAN
Research note: Treat this as a create a virtual hub in Virtual WAN design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Virtual hub route tables control association and propagation; validate branch-to-branch and VNet transit intent.
Sources:
- https://learn.microsoft.com/en-us/azure/virtual-wan/virtual-wan-about
- https://learn.microsoft.com/en-us/azure/virtual-wan/virtual-wan-global-transit-network-architecture
- https://learn.microsoft.com/en-us/azure/virtual-wan/about-virtual-hub-routing

### 2.4.4 — Choose an appropriate scale unit for each gateway type
Research note: Treat this as a choose an appropriate scale unit for each gateway type design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Basic Virtual WAN is limited to site-to-site VPN; Standard supports VPN, ExpressRoute, user VPN, VNet transit, and hub routing.
Sources:
- https://learn.microsoft.com/en-us/azure/virtual-wan/virtual-wan-about
- https://learn.microsoft.com/en-us/azure/virtual-wan/virtual-wan-global-transit-network-architecture
- https://learn.microsoft.com/en-us/azure/virtual-wan/about-virtual-hub-routing

### 2.4.5 — Deploy a gateway into a virtual hub
Research note: Treat this as a deploy a gateway into a virtual hub design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Gateway scale units determine aggregate gateway capacity; plan by expected concurrent traffic rather than branch count alone.
Sources:
- https://learn.microsoft.com/en-us/azure/virtual-wan/virtual-wan-about
- https://learn.microsoft.com/en-us/azure/virtual-wan/virtual-wan-global-transit-network-architecture
- https://learn.microsoft.com/en-us/azure/virtual-wan/about-virtual-hub-routing

### 2.4.6 — Configure virtual hub routing
Research note: Treat this as a configure virtual hub routing design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Virtual hub route tables control association and propagation; validate branch-to-branch and VNet transit intent.
Sources:
- https://learn.microsoft.com/en-us/azure/virtual-wan/virtual-wan-about
- https://learn.microsoft.com/en-us/azure/virtual-wan/virtual-wan-global-transit-network-architecture
- https://learn.microsoft.com/en-us/azure/virtual-wan/about-virtual-hub-routing

### 2.4.7 — Integrate a virtual hub with a third-party NVA for cloud connectivity
Research note: Treat this as a integrate a virtual hub with a third-party NVA for cloud connectivity design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Basic Virtual WAN is limited to site-to-site VPN; Standard supports VPN, ExpressRoute, user VPN, VNet transit, and hub routing.
Sources:
- https://learn.microsoft.com/en-us/azure/virtual-wan/virtual-wan-about
- https://learn.microsoft.com/en-us/azure/virtual-wan/virtual-wan-global-transit-network-architecture
- https://learn.microsoft.com/en-us/azure/virtual-wan/about-virtual-hub-routing
