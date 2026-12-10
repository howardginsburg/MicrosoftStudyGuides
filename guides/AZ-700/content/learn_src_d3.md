# AZ-700 Domain 3 research notes

Blueprint: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-700

Sources below were searched/fetched from public Microsoft Learn documentation. Notes are paraphrased; each objective is linked to its skill-group research.

## 3.1 — Design and implement Azure Load Balancer and Azure Traffic Manager

Research summary: Azure Load Balancer distributes TCP/UDP flows at Layer 4 to healthy VM or scale-set backends. Traffic Manager is DNS-based global endpoint selection; Gateway Load Balancer chains network virtual appliances into a traffic path. Use an internal frontend for private application traffic and a public frontend for internet-facing flows; Standard is the current supported SKU. Health probes determine backend eligibility; rules define frontend/backend ports, protocol, distribution, and session behavior. Outbound rules explicitly define SNAT for backend instances; inbound NAT rules map a frontend port to a specific backend instance.

Sources:
- https://learn.microsoft.com/en-us/azure/load-balancer/load-balancer-overview
- https://learn.microsoft.com/en-us/azure/traffic-manager/traffic-manager-overview
- https://learn.microsoft.com/en-us/azure/load-balancer/gateway-overview

### 3.1.1 — Map requirements to features and capabilities of Azure Load Balancer
Research note: Treat this as a map requirements to features and capabilities of Azure Load Balancer design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Use an internal frontend for private application traffic and a public frontend for internet-facing flows; Standard is the current supported SKU.
Sources:
- https://learn.microsoft.com/en-us/azure/load-balancer/load-balancer-overview
- https://learn.microsoft.com/en-us/azure/traffic-manager/traffic-manager-overview
- https://learn.microsoft.com/en-us/azure/load-balancer/gateway-overview

### 3.1.2 — Identify appropriate use cases for Azure Load Balancer
Research note: Treat this as a identify appropriate use cases for Azure Load Balancer design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Health probes determine backend eligibility; rules define frontend/backend ports, protocol, distribution, and session behavior.
Sources:
- https://learn.microsoft.com/en-us/azure/load-balancer/load-balancer-overview
- https://learn.microsoft.com/en-us/azure/traffic-manager/traffic-manager-overview
- https://learn.microsoft.com/en-us/azure/load-balancer/gateway-overview

### 3.1.3 — Choose an Azure Load Balancer SKU and tier
Research note: Treat this as a choose an Azure Load Balancer SKU and tier design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Outbound rules explicitly define SNAT for backend instances; inbound NAT rules map a frontend port to a specific backend instance.
Sources:
- https://learn.microsoft.com/en-us/azure/load-balancer/load-balancer-overview
- https://learn.microsoft.com/en-us/azure/traffic-manager/traffic-manager-overview
- https://learn.microsoft.com/en-us/azure/load-balancer/gateway-overview

### 3.1.4 — Choose between public and internal load balancers
Research note: Treat this as a choose between public and internal load balancers design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Use an internal frontend for private application traffic and a public frontend for internet-facing flows; Standard is the current supported SKU.
Sources:
- https://learn.microsoft.com/en-us/azure/load-balancer/load-balancer-overview
- https://learn.microsoft.com/en-us/azure/traffic-manager/traffic-manager-overview
- https://learn.microsoft.com/en-us/azure/load-balancer/gateway-overview

### 3.1.5 — Choose between regional and cross-region load balancers
Research note: Treat this as a choose between regional and cross-region load balancers design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Health probes determine backend eligibility; rules define frontend/backend ports, protocol, distribution, and session behavior.
Sources:
- https://learn.microsoft.com/en-us/azure/load-balancer/load-balancer-overview
- https://learn.microsoft.com/en-us/azure/traffic-manager/traffic-manager-overview
- https://learn.microsoft.com/en-us/azure/load-balancer/gateway-overview

### 3.1.6 — Create and configure an Azure Load Balancer
Research note: Treat this as a create and configure an Azure Load Balancer design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Outbound rules explicitly define SNAT for backend instances; inbound NAT rules map a frontend port to a specific backend instance.
Sources:
- https://learn.microsoft.com/en-us/azure/load-balancer/load-balancer-overview
- https://learn.microsoft.com/en-us/azure/traffic-manager/traffic-manager-overview
- https://learn.microsoft.com/en-us/azure/load-balancer/gateway-overview

### 3.1.7 — Implement Azure Traffic Manager
Research note: Treat this as a implement Azure Traffic Manager design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Use an internal frontend for private application traffic and a public frontend for internet-facing flows; Standard is the current supported SKU.
Sources:
- https://learn.microsoft.com/en-us/azure/load-balancer/load-balancer-overview
- https://learn.microsoft.com/en-us/azure/traffic-manager/traffic-manager-overview
- https://learn.microsoft.com/en-us/azure/load-balancer/gateway-overview

### 3.1.8 — Implement Gateway Load Balancer
Research note: Treat this as a implement Gateway Load Balancer design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Health probes determine backend eligibility; rules define frontend/backend ports, protocol, distribution, and session behavior.
Sources:
- https://learn.microsoft.com/en-us/azure/load-balancer/load-balancer-overview
- https://learn.microsoft.com/en-us/azure/traffic-manager/traffic-manager-overview
- https://learn.microsoft.com/en-us/azure/load-balancer/gateway-overview

### 3.1.9 — Implement a load balancing rule
Research note: Treat this as a implement a load balancing rule design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Outbound rules explicitly define SNAT for backend instances; inbound NAT rules map a frontend port to a specific backend instance.
Sources:
- https://learn.microsoft.com/en-us/azure/load-balancer/load-balancer-overview
- https://learn.microsoft.com/en-us/azure/traffic-manager/traffic-manager-overview
- https://learn.microsoft.com/en-us/azure/load-balancer/gateway-overview

### 3.1.10 — Create and configure inbound NAT rules
Research note: Treat this as a create and configure inbound NAT rules design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Use an internal frontend for private application traffic and a public frontend for internet-facing flows; Standard is the current supported SKU.
Sources:
- https://learn.microsoft.com/en-us/azure/load-balancer/load-balancer-overview
- https://learn.microsoft.com/en-us/azure/traffic-manager/traffic-manager-overview
- https://learn.microsoft.com/en-us/azure/load-balancer/gateway-overview

### 3.1.11 — Create and configure explicit outbound rules, including source network address translation (SNAT)
Research note: Treat this as a create and configure explicit outbound rules, including source network address translation (SNAT) design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Health probes determine backend eligibility; rules define frontend/backend ports, protocol, distribution, and session behavior.
Sources:
- https://learn.microsoft.com/en-us/azure/load-balancer/load-balancer-overview
- https://learn.microsoft.com/en-us/azure/traffic-manager/traffic-manager-overview
- https://learn.microsoft.com/en-us/azure/load-balancer/gateway-overview
## 3.2 — Design and implement Azure Application Gateway

Research summary: Application Gateway is a regional Layer 7 web traffic proxy. It selects a backend using HTTP host and URL information and supports TLS termination, end-to-end TLS, health probes, autoscaling, and WAF integration. Deploy the gateway into a dedicated subnet; plan address capacity and required network rules. A listener accepts a frontend protocol, port, and host; a request-routing rule binds it to a backend pool and HTTP settings. Probe health, backend protocol/port, trusted certificates, and host-name behavior must align for backend TLS.

Sources:
- https://learn.microsoft.com/en-us/azure/application-gateway/overview
- https://learn.microsoft.com/en-us/azure/application-gateway/configuration-request-routing-rules
- https://learn.microsoft.com/en-us/azure/application-gateway/ssl-overview

### 3.2.1 — Map requirements to features and capabilities of Azure Application Gateway
Research note: Treat this as a map requirements to features and capabilities of Azure Application Gateway design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Deploy the gateway into a dedicated subnet; plan address capacity and required network rules.
Sources:
- https://learn.microsoft.com/en-us/azure/application-gateway/overview
- https://learn.microsoft.com/en-us/azure/application-gateway/configuration-request-routing-rules
- https://learn.microsoft.com/en-us/azure/application-gateway/ssl-overview

### 3.2.2 — Identify appropriate use cases for Azure Application Gateway
Research note: Treat this as a identify appropriate use cases for Azure Application Gateway design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. A listener accepts a frontend protocol, port, and host; a request-routing rule binds it to a backend pool and HTTP settings.
Sources:
- https://learn.microsoft.com/en-us/azure/application-gateway/overview
- https://learn.microsoft.com/en-us/azure/application-gateway/configuration-request-routing-rules
- https://learn.microsoft.com/en-us/azure/application-gateway/ssl-overview

### 3.2.3 — Choose between manual and autoscale
Research note: Treat this as a choose between manual and autoscale design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Probe health, backend protocol/port, trusted certificates, and host-name behavior must align for backend TLS.
Sources:
- https://learn.microsoft.com/en-us/azure/application-gateway/overview
- https://learn.microsoft.com/en-us/azure/application-gateway/configuration-request-routing-rules
- https://learn.microsoft.com/en-us/azure/application-gateway/ssl-overview

### 3.2.4 — Create a backend pool
Research note: Treat this as a create a backend pool design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Deploy the gateway into a dedicated subnet; plan address capacity and required network rules.
Sources:
- https://learn.microsoft.com/en-us/azure/application-gateway/overview
- https://learn.microsoft.com/en-us/azure/application-gateway/configuration-request-routing-rules
- https://learn.microsoft.com/en-us/azure/application-gateway/ssl-overview

### 3.2.5 — Configure health probes
Research note: Treat this as a configure health probes design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. A listener accepts a frontend protocol, port, and host; a request-routing rule binds it to a backend pool and HTTP settings.
Sources:
- https://learn.microsoft.com/en-us/azure/application-gateway/overview
- https://learn.microsoft.com/en-us/azure/application-gateway/configuration-request-routing-rules
- https://learn.microsoft.com/en-us/azure/application-gateway/ssl-overview

### 3.2.6 — Configure listeners
Research note: Treat this as a configure listeners design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Probe health, backend protocol/port, trusted certificates, and host-name behavior must align for backend TLS.
Sources:
- https://learn.microsoft.com/en-us/azure/application-gateway/overview
- https://learn.microsoft.com/en-us/azure/application-gateway/configuration-request-routing-rules
- https://learn.microsoft.com/en-us/azure/application-gateway/ssl-overview

### 3.2.7 — Configure routing rules
Research note: Treat this as a configure routing rules design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Deploy the gateway into a dedicated subnet; plan address capacity and required network rules.
Sources:
- https://learn.microsoft.com/en-us/azure/application-gateway/overview
- https://learn.microsoft.com/en-us/azure/application-gateway/configuration-request-routing-rules
- https://learn.microsoft.com/en-us/azure/application-gateway/ssl-overview

### 3.2.8 — Configure HTTP settings
Research note: Treat this as a configure HTTP settings design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. A listener accepts a frontend protocol, port, and host; a request-routing rule binds it to a backend pool and HTTP settings.
Sources:
- https://learn.microsoft.com/en-us/azure/application-gateway/overview
- https://learn.microsoft.com/en-us/azure/application-gateway/configuration-request-routing-rules
- https://learn.microsoft.com/en-us/azure/application-gateway/ssl-overview

### 3.2.9 — Configure Transport Layer Security (TLS)
Research note: Treat this as a configure Transport Layer Security (TLS) design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Probe health, backend protocol/port, trusted certificates, and host-name behavior must align for backend TLS.
Sources:
- https://learn.microsoft.com/en-us/azure/application-gateway/overview
- https://learn.microsoft.com/en-us/azure/application-gateway/configuration-request-routing-rules
- https://learn.microsoft.com/en-us/azure/application-gateway/ssl-overview

### 3.2.10 — Configure rewrite rule sets
Research note: Treat this as a configure rewrite rule sets design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Deploy the gateway into a dedicated subnet; plan address capacity and required network rules.
Sources:
- https://learn.microsoft.com/en-us/azure/application-gateway/overview
- https://learn.microsoft.com/en-us/azure/application-gateway/configuration-request-routing-rules
- https://learn.microsoft.com/en-us/azure/application-gateway/ssl-overview
## 3.3 — Design and implement Azure Front Door

Research summary: Front Door is a global edge service for web traffic. It routes requests to origins based on endpoint, route, rules, and health; edge termination and caching can improve user experience while origin connectivity is secured separately. Select Standard or Premium by required capabilities; Premium includes advanced security and Private Link origin connectivity. Configure a route to associate domains and patterns with an origin group; health probes inform origin selection and failover. TLS can terminate at the edge and continue to the origin using HTTPS; caching applies to eligible content and route settings.

Sources:
- https://learn.microsoft.com/en-us/azure/frontdoor/front-door-overview
- https://learn.microsoft.com/en-us/azure/frontdoor/standard-premium/how-to-configure-https-custom-domain
- https://learn.microsoft.com/en-us/azure/frontdoor/private-link

### 3.3.1 — Map requirements to features and capabilities of Azure Front Door
Research note: Treat this as a map requirements to features and capabilities of Azure Front Door design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Select Standard or Premium by required capabilities; Premium includes advanced security and Private Link origin connectivity.
Sources:
- https://learn.microsoft.com/en-us/azure/frontdoor/front-door-overview
- https://learn.microsoft.com/en-us/azure/frontdoor/standard-premium/how-to-configure-https-custom-domain
- https://learn.microsoft.com/en-us/azure/frontdoor/private-link

### 3.3.2 — Identify appropriate use cases for Azure Front Door
Research note: Treat this as a identify appropriate use cases for Azure Front Door design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Configure a route to associate domains and patterns with an origin group; health probes inform origin selection and failover.
Sources:
- https://learn.microsoft.com/en-us/azure/frontdoor/front-door-overview
- https://learn.microsoft.com/en-us/azure/frontdoor/standard-premium/how-to-configure-https-custom-domain
- https://learn.microsoft.com/en-us/azure/frontdoor/private-link

### 3.3.3 — Choose an appropriate tier
Research note: Treat this as a choose an appropriate tier design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. TLS can terminate at the edge and continue to the origin using HTTPS; caching applies to eligible content and route settings.
Sources:
- https://learn.microsoft.com/en-us/azure/frontdoor/front-door-overview
- https://learn.microsoft.com/en-us/azure/frontdoor/standard-premium/how-to-configure-https-custom-domain
- https://learn.microsoft.com/en-us/azure/frontdoor/private-link

### 3.3.4 — Configure an Azure Front Door, including routing, origins, and endpoints
Research note: Treat this as a configure an Azure Front Door, including routing, origins, and endpoints design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Select Standard or Premium by required capabilities; Premium includes advanced security and Private Link origin connectivity.
Sources:
- https://learn.microsoft.com/en-us/azure/frontdoor/front-door-overview
- https://learn.microsoft.com/en-us/azure/frontdoor/standard-premium/how-to-configure-https-custom-domain
- https://learn.microsoft.com/en-us/azure/frontdoor/private-link

### 3.3.5 — Configure TLS termination and end-to-end TLS encryption
Research note: Treat this as a configure TLS termination and end-to-end TLS encryption design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Configure a route to associate domains and patterns with an origin group; health probes inform origin selection and failover.
Sources:
- https://learn.microsoft.com/en-us/azure/frontdoor/front-door-overview
- https://learn.microsoft.com/en-us/azure/frontdoor/standard-premium/how-to-configure-https-custom-domain
- https://learn.microsoft.com/en-us/azure/frontdoor/private-link

### 3.3.6 — Configure caching
Research note: Treat this as a configure caching design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. TLS can terminate at the edge and continue to the origin using HTTPS; caching applies to eligible content and route settings.
Sources:
- https://learn.microsoft.com/en-us/azure/frontdoor/front-door-overview
- https://learn.microsoft.com/en-us/azure/frontdoor/standard-premium/how-to-configure-https-custom-domain
- https://learn.microsoft.com/en-us/azure/frontdoor/private-link

### 3.3.7 — Configure traffic acceleration
Research note: Treat this as a configure traffic acceleration design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Select Standard or Premium by required capabilities; Premium includes advanced security and Private Link origin connectivity.
Sources:
- https://learn.microsoft.com/en-us/azure/frontdoor/front-door-overview
- https://learn.microsoft.com/en-us/azure/frontdoor/standard-premium/how-to-configure-https-custom-domain
- https://learn.microsoft.com/en-us/azure/frontdoor/private-link

### 3.3.8 — Implement rules, URL rewrite, and URL redirect
Research note: Treat this as a implement rules, URL rewrite, and URL redirect design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Configure a route to associate domains and patterns with an origin group; health probes inform origin selection and failover.
Sources:
- https://learn.microsoft.com/en-us/azure/frontdoor/front-door-overview
- https://learn.microsoft.com/en-us/azure/frontdoor/standard-premium/how-to-configure-https-custom-domain
- https://learn.microsoft.com/en-us/azure/frontdoor/private-link

### 3.3.9 — Secure an origin by using Azure Private Link in Azure Front Door
Research note: Treat this as a secure an origin by using Azure Private Link in Azure Front Door design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. TLS can terminate at the edge and continue to the origin using HTTPS; caching applies to eligible content and route settings.
Sources:
- https://learn.microsoft.com/en-us/azure/frontdoor/front-door-overview
- https://learn.microsoft.com/en-us/azure/frontdoor/standard-premium/how-to-configure-https-custom-domain
- https://learn.microsoft.com/en-us/azure/frontdoor/private-link
