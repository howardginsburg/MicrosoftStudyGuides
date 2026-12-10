"""Assemble the authored AZ-700 guide fragments, Learn research notes, and quiz bank."""
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(ROOT, "content")
QUESTIONS = os.path.join(ROOT, "questions")
os.makedirs(CONTENT, exist_ok=True)
os.makedirs(QUESTIONS, exist_ok=True)

BLUEPRINT = "https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-700"

# Skill groups are in blueprint order. Objective titles are quoted from the July 27, 2026 outline.
DOMAINS = [
    {
        "title": "Design and implement core networking infrastructure", "weight": "25–30%",
        "groups": [
            ("Design and implement IP addressing for Azure resources", [
                "Plan and implement network segmentation and address spaces",
                "Create a virtual network (VNet)",
                "Plan and configure subnetting for services, including virtual network gateways, private endpoints, service endpoints, firewalls, application gateways, VNet-integrated platform services, and Azure Bastion",
                "Plan and configure subnet delegation",
                "Plan and configure shared or dedicated subnets",
                "Create a Public IP Prefix",
                "Choose when to use a public IP address prefix",
                "Plan and implement a Custom IP address prefix (bring your own IP)",
                "Create a public IP address",
                "Associate public IP addresses to resources",
            ], "Plan address ranges without overlap, reserve room for growth, and size subnets for service-specific requirements. A VNet is a regional private address space; subnets organize workloads and provide the attachment point for subnet-scoped network services.", [
                "Choose CIDRs that do not overlap with connected networks; leave space for future subnets and peering.",
                "Check each service's required subnet name, delegation, size, and exclusivity before deployment.",
                "A public IP prefix reserves a contiguous range; a custom IP prefix brings an organization's routable range into Azure after validation.",
            ], ["https://learn.microsoft.com/en-us/azure/virtual-network/virtual-networks-overview", "https://learn.microsoft.com/en-us/azure/virtual-network/ip-services/public-ip-address-prefix", "https://learn.microsoft.com/en-us/azure/virtual-network/ip-services/manage-custom-ip-address-prefix"]),
            ("Design and implement name resolution", [
                "Design name resolution inside a VNet",
                "Configure DNS settings for a VNet",
                "Design public DNS zones",
                "Design private DNS zones",
                "Configure public and private DNS zones",
                "Link a private DNS zone to a VNet",
                "Design and implement Azure DNS Private Resolver",
            ], "Choose the DNS authority and query path for each namespace. Azure-provided DNS resolves Azure names and linked private zones; custom DNS servers can be set on a VNet when workloads need domain services or centralized forwarding.", [
                "Private DNS zone links make records resolvable from associated VNets; linking is distinct from record registration.",
                "Use conditional forwarding to bridge private Azure names and on-premises namespaces.",
                "Private Resolver inbound endpoints accept queries from connected networks; outbound endpoints apply forwarding rulesets.",
            ], ["https://learn.microsoft.com/en-us/azure/dns/dns-overview", "https://learn.microsoft.com/en-us/azure/dns/private-dns-overview", "https://learn.microsoft.com/en-us/azure/dns/dns-private-resolver-overview"]),
            ("Design and implement VNet connectivity and routing", [
                "Design service chaining, including gateway transit",
                "Implement VNet peering",
                "Implement and manage virtual network connectivity by using Azure Virtual Network Manager",
                "Design and implement user-defined routes (UDRs)",
                "Associate a route table with a subnet",
                "Configure forced tunneling",
                "Diagnose and resolve routing issues",
                "Design and implement Azure Route Server",
                "Identify appropriate use cases for Azure NAT Gateway",
                "Implement Azure NAT Gateway",
            ], "Select direct VNet peering, hub-and-spoke service chaining, or centrally managed connectivity according to scale and inspection needs. Azure system routes provide baseline reachability; UDRs and BGP routes influence next-hop selection.", [
                "Peering is non-transitive by default; gateway transit and an NVA/UDR can establish a deliberate transit path.",
                "Route selection uses longest-prefix matching; inspect effective routes and the next hop when a path is unexpected.",
                "NAT Gateway provides scalable outbound SNAT for an attached subnet and does not accept unsolicited inbound connections.",
            ], ["https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-peering-overview", "https://learn.microsoft.com/en-us/azure/virtual-network/virtual-networks-udr-overview", "https://learn.microsoft.com/en-us/azure/route-server/overview", "https://learn.microsoft.com/en-us/azure/nat-gateway/nat-overview"]),
            ("Monitor networks", [
                "Configure monitoring, network diagnostics, and logs in Azure Network Watcher",
                "Monitor and troubleshoot network health by using Azure Network Watcher",
                "Monitor and troubleshoot networks by using Azure Monitor for Networks",
                "Activate and monitor distributed denial-of-service (DDoS) protection",
                "Evaluate network security recommendations identified by Microsoft Defender for Cloud Secure Score",
                "Evaluate network security recommendations identified by Microsoft Defender for Cloud attack path analysis",
                "Identify network resources by using Cloud Security Explorer in Microsoft Defender for Cloud",
            ], "Build an operational loop from telemetry to diagnosis and remediation. Network Watcher provides topology, connection monitoring, packet-level diagnostics, and flow data for Azure IaaS; Azure Monitor aggregates metrics, logs, alerts, and network insights.", [
                "Use Connection Monitor for ongoing end-to-end reachability and performance; Connection Troubleshoot tests a point-in-time path.",
                "IP flow verify identifies the NSG rule that permits or denies a specified flow; Next hop helps locate routing decisions.",
                "Treat Defender recommendations and attack paths as prioritized evidence to validate against architecture and risk.",
            ], ["https://learn.microsoft.com/en-us/azure/network-watcher/network-watcher-monitoring-overview", "https://learn.microsoft.com/en-us/azure/azure-monitor/insights/network-insights-overview", "https://learn.microsoft.com/en-us/azure/ddos-protection/ddos-protection-overview", "https://learn.microsoft.com/en-us/azure/defender-for-cloud/concept-cloud-security-posture-management"]),
        ],
        "diagram": "segmented-vnet",
    },
    {
        "title": "Design, implement, and manage connectivity services", "weight": "20–25%",
        "groups": [
            ("Design, implement, and manage a site-to-site VPN connection", [
                "Design a site-to-site VPN connection, including for high availability",
                "Select an appropriate virtual network gateway stock-keeping unit (SKU) for site-to-site VPN requirements",
                "Implement a site-to-site VPN connection",
                "Identify when to use a policy-based VPN versus a route-based VPN connection",
                "Create and configure a local network gateway",
                "Create and configure an IPsec/Internet Key Exchange (IKE) policy",
                "Create and configure a virtual network gateway",
                "Diagnose and resolve virtual network gateway connectivity issues",
                "Implement Azure Extended Network",
            ], "Azure VPN Gateway creates encrypted connectivity over the public internet. A site-to-site connection pairs an Azure VPN gateway with a customer edge device and a local network gateway that describes the remote network.", [
                "Size the gateway against tunnel count, throughput, required features, and resilience; all tunnels share gateway capacity.",
                "Route-based VPNs support dynamic routing and broad interoperability; policy-based VPNs use explicitly configured traffic selectors and have narrower scenarios.",
                "For resiliency, design redundant on-premises devices/links and an appropriate active-active or zone-redundant Azure gateway; validate matching IPsec/IKE parameters.",
            ], ["https://learn.microsoft.com/en-us/azure/vpn-gateway/vpn-gateway-about-vpngateways", "https://learn.microsoft.com/en-us/azure/vpn-gateway/design", "https://learn.microsoft.com/en-us/azure/vpn-gateway/vpn-gateway-troubleshoot"]),
            ("Design, implement, and manage a point-to-site VPN connection", [
                "Select an appropriate virtual network gateway SKU for point-to-site VPN requirements",
                "Select and configure a tunnel type",
                "Select an appropriate authentication method",
                "Configure RADIUS authentication",
                "Configure authentication by using Microsoft Entra ID",
                "Implement a VPN client configuration file",
                "Diagnose and resolve client-side and authentication issues",
                "Specify Azure requirements for Always On VPN",
                "Specify Azure requirements for Azure Network Adapter",
            ], "Point-to-site VPN gives individual client devices encrypted access to an Azure VNet. Choose gateway capacity, supported tunnel protocol, client platform, and identity method together, then distribute the matching client profile.", [
                "Azure VPN Gateway supports OpenVPN, IKEv2, or SSTP depending on gateway/SKU and client configuration; verify current compatibility.",
                "Authentication choices include certificate, RADIUS, and Microsoft Entra ID for supported OpenVPN configurations.",
                "Client address pools must not overlap with connected network ranges; troubleshoot profile, routes, credentials, and client logs in sequence.",
            ], ["https://learn.microsoft.com/en-us/azure/vpn-gateway/point-to-site-about", "https://learn.microsoft.com/en-us/azure/vpn-gateway/point-to-site-how-to-radius-ps", "https://learn.microsoft.com/en-us/azure/vpn-gateway/point-to-site-entra-gateway"]),
            ("Design and implement Azure ExpressRoute", [
                "Select an ExpressRoute connectivity model",
                "Select an appropriate ExpressRoute SKU and tier",
                "Design and implement ExpressRoute to meet requirements, including cross-region connectivity, redundancy, and disaster recovery",
                "Design and implement ExpressRoute options, including Global Reach, FastPath, and ExpressRoute Direct",
                "Choose between Azure private peering only, Microsoft peering only, or both",
                "Configure Azure private peering",
                "Configure Microsoft peering",
                "Create and configure an ExpressRoute gateway",
                "Connect a virtual network to an ExpressRoute circuit",
                "Recommend a route advertisement configuration",
                "Configure encryption over ExpressRoute",
                "Implement Bidirectional Forwarding Detection",
                "Diagnose and resolve ExpressRoute connection issues",
            ], "ExpressRoute connects a customer network to Microsoft through a connectivity provider or direct model, using private Layer 3 connectivity and BGP route exchange. Circuit peering types determine which Microsoft destinations are reachable.", [
                "A circuit includes redundant connections at a peering location, but end-to-end resilience also depends on customer equipment, paths, and distinct locations.",
                "Private peering connects Azure VNets; Microsoft peering is for supported Microsoft public services. Global Reach links customer sites through ExpressRoute.",
                "FastPath can bypass the virtual network gateway for supported traffic; ExpressRoute itself doesn't encrypt traffic by default.",
            ], ["https://learn.microsoft.com/en-us/azure/expressroute/expressroute-introduction", "https://learn.microsoft.com/en-us/azure/expressroute/expressroute-circuit-peerings", "https://learn.microsoft.com/en-us/azure/expressroute/expressroute-faqs", "https://learn.microsoft.com/en-us/azure/expressroute/expressroute-global-reach"]),
            ("Design and implement an Azure Virtual WAN architecture", [
                "Select a Virtual WAN SKU",
                "Design a Virtual WAN architecture, including selecting types and services",
                "Create a virtual hub in Virtual WAN",
                "Choose an appropriate scale unit for each gateway type",
                "Deploy a gateway into a virtual hub",
                "Configure virtual hub routing",
                "Integrate a virtual hub with a third-party NVA for cloud connectivity",
            ], "Virtual WAN is a managed hub-and-spoke networking service for branch, user, ExpressRoute, and VNet connectivity. Standard Virtual WAN adds hub routing and transit capabilities; select it when the design needs those services.", [
                "Basic Virtual WAN is limited to site-to-site VPN; Standard supports VPN, ExpressRoute, user VPN, VNet transit, and hub routing.",
                "Gateway scale units determine aggregate gateway capacity; plan by expected concurrent traffic rather than branch count alone.",
                "Virtual hub route tables control association and propagation; validate branch-to-branch and VNet transit intent.",
            ], ["https://learn.microsoft.com/en-us/azure/virtual-wan/virtual-wan-about", "https://learn.microsoft.com/en-us/azure/virtual-wan/virtual-wan-global-transit-network-architecture", "https://learn.microsoft.com/en-us/azure/virtual-wan/about-virtual-hub-routing"]),
        ],
        "diagram": "hybrid-connectivity",
    },
    {
        "title": "Design and implement application delivery services", "weight": "15–20%",
        "groups": [
            ("Design and implement Azure Load Balancer and Azure Traffic Manager", [
                "Map requirements to features and capabilities of Azure Load Balancer",
                "Identify appropriate use cases for Azure Load Balancer",
                "Choose an Azure Load Balancer SKU and tier",
                "Choose between public and internal load balancers",
                "Choose between regional and cross-region load balancers",
                "Create and configure an Azure Load Balancer",
                "Implement Azure Traffic Manager",
                "Implement Gateway Load Balancer",
                "Implement a load balancing rule",
                "Create and configure inbound NAT rules",
                "Create and configure explicit outbound rules, including source network address translation (SNAT)",
            ], "Azure Load Balancer distributes TCP/UDP flows at Layer 4 to healthy VM or scale-set backends. Traffic Manager is DNS-based global endpoint selection; Gateway Load Balancer chains network virtual appliances into a traffic path.", [
                "Use an internal frontend for private application traffic and a public frontend for internet-facing flows; Standard is the current supported SKU.",
                "Health probes determine backend eligibility; rules define frontend/backend ports, protocol, distribution, and session behavior.",
                "Outbound rules explicitly define SNAT for backend instances; inbound NAT rules map a frontend port to a specific backend instance.",
            ], ["https://learn.microsoft.com/en-us/azure/load-balancer/load-balancer-overview", "https://learn.microsoft.com/en-us/azure/traffic-manager/traffic-manager-overview", "https://learn.microsoft.com/en-us/azure/load-balancer/gateway-overview"]),
            ("Design and implement Azure Application Gateway", [
                "Map requirements to features and capabilities of Azure Application Gateway",
                "Identify appropriate use cases for Azure Application Gateway",
                "Choose between manual and autoscale",
                "Create a backend pool",
                "Configure health probes",
                "Configure listeners",
                "Configure routing rules",
                "Configure HTTP settings",
                "Configure Transport Layer Security (TLS)",
                "Configure rewrite rule sets",
            ], "Application Gateway is a regional Layer 7 web traffic proxy. It selects a backend using HTTP host and URL information and supports TLS termination, end-to-end TLS, health probes, autoscaling, and WAF integration.", [
                "Deploy the gateway into a dedicated subnet; plan address capacity and required network rules.",
                "A listener accepts a frontend protocol, port, and host; a request-routing rule binds it to a backend pool and HTTP settings.",
                "Probe health, backend protocol/port, trusted certificates, and host-name behavior must align for backend TLS.",
            ], ["https://learn.microsoft.com/en-us/azure/application-gateway/overview", "https://learn.microsoft.com/en-us/azure/application-gateway/configuration-request-routing-rules", "https://learn.microsoft.com/en-us/azure/application-gateway/ssl-overview"]),
            ("Design and implement Azure Front Door", [
                "Map requirements to features and capabilities of Azure Front Door",
                "Identify appropriate use cases for Azure Front Door",
                "Choose an appropriate tier",
                "Configure an Azure Front Door, including routing, origins, and endpoints",
                "Configure TLS termination and end-to-end TLS encryption",
                "Configure caching",
                "Configure traffic acceleration",
                "Implement rules, URL rewrite, and URL redirect",
                "Secure an origin by using Azure Private Link in Azure Front Door",
            ], "Front Door is a global edge service for web traffic. It routes requests to origins based on endpoint, route, rules, and health; edge termination and caching can improve user experience while origin connectivity is secured separately.", [
                "Select Standard or Premium by required capabilities; Premium includes advanced security and Private Link origin connectivity.",
                "Configure a route to associate domains and patterns with an origin group; health probes inform origin selection and failover.",
                "TLS can terminate at the edge and continue to the origin using HTTPS; caching applies to eligible content and route settings.",
            ], ["https://learn.microsoft.com/en-us/azure/frontdoor/front-door-overview", "https://learn.microsoft.com/en-us/azure/frontdoor/standard-premium/how-to-configure-https-custom-domain", "https://learn.microsoft.com/en-us/azure/frontdoor/private-link"]),
        ],
        "diagram": "application-delivery",
    },
    {
        "title": "Design and implement private access to Azure services", "weight": "10–15%",
        "groups": [
            ("Design and implement Azure Private Link service and Azure private endpoints", [
                "Plan private endpoints",
                "Create private endpoints",
                "Configure access to private endpoints",
                "Create a Private Link service",
                "Integrate Private Link and Private Endpoint with DNS",
                "Integrate a Private Link service with on-premises clients",
            ], "A private endpoint places a network interface with a private IP in a consumer VNet and maps it to a specific service resource. Private Link Service exposes a provider-owned service, commonly behind a Standard Load Balancer, to consumers privately.", [
                "A private endpoint is a private path to one resource; approve the connection where required and separately control service authorization.",
                "DNS must resolve the service's normal name to the private endpoint address from each client network.",
                "On-premises clients reach private endpoints through VPN or ExpressRoute connectivity plus DNS forwarding; routing alone doesn't guarantee correct name resolution.",
            ], ["https://learn.microsoft.com/en-us/azure/private-link/private-link-overview", "https://learn.microsoft.com/en-us/azure/private-link/private-endpoint-overview", "https://learn.microsoft.com/en-us/azure/private-link/private-link-service-overview", "https://learn.microsoft.com/en-us/azure/private-link/private-endpoint-dns"]),
            ("Design and implement service endpoints", [
                "Choose when to use a service endpoint",
                "Create service endpoints",
                "Configure service endpoint policies",
                "Configure access to service endpoints",
            ], "A service endpoint enables a subnet to reach a supported Azure service over the Azure backbone and lets the service apply a virtual-network rule. Unlike a private endpoint, the service keeps its public endpoint and DNS name.", [
                "Enable the service endpoint on each relevant subnet, then configure the target service's network access rule.",
                "Service endpoint policies can restrict which service resources are reachable through the endpoint for supported services.",
                "Use Private Link when a private IP in the VNet and resource-specific private connectivity are required; service endpoints use service-side VNet identity.",
            ], ["https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-service-endpoints-overview", "https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-service-endpoint-policies-overview", "https://learn.microsoft.com/en-us/azure/private-link/private-link-overview"]),
        ],
        "diagram": "private-service-access",
    },
    {
        "title": "Design and implement Azure network security services", "weight": "15–20%",
        "groups": [
            ("Implement and manage network security groups", [
                "Create a network security group (NSG)",
                "Associate a NSG to a subnet or network interface",
                "Create an application security group (ASG)",
                "Associate an ASG to a network interface",
                "Create and configure NSG inbound and outbound security rules",
                "Implement virtual network flow logs",
                "Interpret virtual network flow logs",
                "Verify IP flow",
                "Configure an NSG for remote server administration, including Azure Bastion",
                "Implement and manage virtual network security by using Azure Virtual Network Manager",
            ], "NSGs apply stateful allow/deny rules at subnet or NIC scope. Application Security Groups let rules name groups of workload interfaces rather than hard-coding every address; Network Watcher and flow logs help verify observed behavior.", [
                "Lower numeric priority values are evaluated first; the first matching NSG rule determines the result.",
                "When both subnet and NIC NSGs apply, traffic must be permitted through both applicable rule sets.",
                "Use virtual network flow logs (the current direction for flow logging) and IP flow verify to pair traffic evidence with the effective rule decision.",
            ], ["https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview", "https://learn.microsoft.com/en-us/azure/network-watcher/vnet-flow-logs-overview", "https://learn.microsoft.com/en-us/azure/network-watcher/ip-flow-verify-overview", "https://learn.microsoft.com/en-us/azure/virtual-network-manager/overview"]),
            ("Design and implement Azure Firewall and Azure Firewall Manager", [
                "Map requirements to features and capabilities of Azure Firewall",
                "Select an appropriate Azure Firewall SKU",
                "Design an Azure Firewall deployment",
                "Create and implement an Azure Firewall deployment",
                "Configure Azure Firewall rules",
                "Create and implement Azure Firewall Manager policies",
                "Create a secure hub by deploying Azure Firewall inside an Azure Virtual WAN hub",
            ], "Azure Firewall is a managed, stateful network firewall for centralized ingress, egress, and east-west inspection. Firewall Policy provides reusable rule collections; Firewall Manager coordinates policies and secure hubs across environments.", [
                "Standard adds threat intelligence and L3–L7 filtering; Premium adds advanced capabilities such as IDPS and TLS inspection, subject to scenario requirements.",
                "Use the dedicated AzureFirewallSubnet and plan routes so traffic actually traverses the firewall.",
                "Secure Virtual Hub deployment uses Virtual WAN routing integration; don't assume a classic hub VNet route table is the same configuration.",
            ], ["https://learn.microsoft.com/en-us/azure/firewall/overview", "https://learn.microsoft.com/en-us/azure/firewall/policy-overview", "https://learn.microsoft.com/en-us/azure/firewall-manager/overview", "https://learn.microsoft.com/en-us/azure/firewall-manager/secure-cloud-network"]),
            ("Design and implement a Web Application Firewall (WAF) deployment", [
                "Map requirements to features and capabilities of WAF",
                "Design a WAF deployment",
                "Configure detection or prevention mode",
                "Configure rule sets for WAF on Azure Front Door",
                "Configure rule sets for WAF on Application Gateway",
                "Implement a WAF policy",
                "Associate a WAF policy",
            ], "WAF inspects HTTP(S) requests for common web attacks, complementing rather than replacing network-layer controls. Azure WAF policies attach to supported application delivery services and define managed/custom rules and enforcement behavior.", [
                "Detection mode logs matches without blocking; prevention mode blocks requests that match configured blocking rules.",
                "Choose the WAF platform based on delivery topology: global edge filtering with Front Door or regional application gateway protection.",
                "Tune exclusions and custom rules carefully using logs; associate the policy with the intended frontend, listener, route, or endpoint scope.",
            ], ["https://learn.microsoft.com/en-us/azure/web-application-firewall/overview", "https://learn.microsoft.com/en-us/azure/web-application-firewall/afds/afds-overview", "https://learn.microsoft.com/en-us/azure/web-application-firewall/ag/ag-overview"]),
        ],
        "diagram": "security-evaluation",
    },
]

def code_for(domain_idx, group_idx, item_idx):
    return f"{domain_idx}.{group_idx}.{item_idx}"

def anchor_for(code):
    return "obj-" + code.replace(".", "-")

def obj_ref_list(urls):
    return "\n".join(f"- {url}" for url in urls)

def write_json(path, obj):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
        f.write("\n")

def esc(s):
    return html.escape(s, quote=True)

def objective_explanation(title, lead):
    clean = title[0].lower() + title[1:]
    return f"Treat this as a {clean} design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. {lead}"

def build_frontmatter():
    rows = []
    counts = []
    for i, d in enumerate(DOMAINS, 1):
        count = sum(len(g[1]) for g in d["groups"])
        counts.append(count)
        rows.append(f"<tr><td>{esc(d['title'])}</td><td>{d['weight']}</td><td>{count} measured objectives</td></tr>")
    return f"""<section class="domain frontmatter" id="front" data-domain="0">
<div class="cover">
  <div class="cover-badge">Exam AZ-700 &middot; Community Study Guide</div>
  <h1 id="d0">Designing and Implementing Microsoft Azure Networking Solutions</h1>
  <p class="cover-sub">A complete, exam-focused guide and original weighted practice bank</p>
  <p class="cover-meta">Aligned to the official Skills Measured outline as of <b>July 27, 2026</b> &middot; refreshed <b>December 10, 2026</b> &middot; grounded in public Microsoft Learn documentation.</p>
</div>
<section class="skillgroup" id="fm-disclaimer"><h2 id="g-0-0">Disclaimer &amp; attribution</h2><div class="disclaimer">
<h4>Please read</h4>
<p>This is an <b>independent, unofficial</b> study aid. It is <b>not affiliated with, authorized, sponsored, or endorsed by Microsoft Corporation</b>. It is not official exam material and contains no real exam questions.</p>
<p>All explanations, diagrams, scenarios, and questions are original and paraphrase factual information from public Microsoft Learn documentation. Objective titles quote the public Skills Measured outline for identification. No Microsoft images, slides, or training materials are reproduced.</p>
<p><b>Trademarks.</b> Microsoft, Azure, and AZ-700 are used nominatively to identify products and the exam; no ownership is claimed.</p>
<p><b>No warranty.</b> Azure services change over time. This material is provided "as is" for study; verify current capabilities, regional availability, and limits in Microsoft Learn.</p>
</div></section>
<section class="skillgroup" id="fm-how"><h2 id="g-0-1">How to use this guide</h2>
<div class="concept"><p>Use the exact measured objectives as a checklist. For each one, learn the decision boundary, review the operational facts, and follow the Learn citations for current implementation detail.</p></div>
<div class="facts"><h4>Study workflow</h4><ul><li>Study the five domains in blueprint order and use the domain weights to allocate review time.</li><li>Compare services by layer, scope, routing behavior, and whether access is public, private, or provider-mediated.</li><li>Answer the objective-level prompts before opening their explanations; then take the weighted simulator exam.</li><li>Revisit uncertain topics in the linked Learn sources, particularly current SKU matrices, feature support, and regional availability.</li></ul></div></section>
<section class="skillgroup" id="fm-exam"><h2 id="g-0-2">About the exam</h2>
<div class="facts"><h4>Exam facts</h4><ul><li><b>Official title:</b> Exam AZ-700: Designing and Implementing Microsoft Azure Networking Solutions.</li><li><b>Passing score:</b> 700 on a 1–1000 scale according to the official study guide.</li><li><b>Focus:</b> planning, implementing, managing, monitoring, and troubleshooting Azure networking across core infrastructure, hybrid connectivity, application delivery, private access, and security.</li><li><b>Readiness estimate:</b> unofficial; percent-correct scoring in the companion practice exam does not reproduce Microsoft's exam scoring model.</li></ul></div>
<div class="facts"><h4>Skills measured — current English blueprint</h4><table class="cmp"><thead><tr><th>Domain</th><th>Weight</th><th>Coverage</th></tr></thead><tbody>{''.join(rows)}</tbody></table>
<p class="note">This guide follows the official study guide's English Skills Measured date of July 27, 2026. Domain percentages are ranges, so they do not sum to a single 100% split.</p></div>
<div class="learn-more"><b>Learn more</b><ul><li><a href="{BLUEPRINT}">Official AZ-700 study guide and Skills Measured</a></li></ul></div></section></section>"""

def build_domain(domain_no, d):
    out = [f'<section class="domain" id="domain{domain_no}" data-domain="{domain_no}">',
           f'<h1 id="d{domain_no}">Domain {domain_no} — {esc(d["title"])} <span class="weight">{d["weight"]}</span></h1>',
           f'<p class="domain-intro">This domain covers {esc(d["title"].lower())}. Compare the scope, traffic direction, routing behavior, and operational requirements of each service before choosing an implementation.</p>']
    research = [f"# AZ-700 Domain {domain_no} research notes", "", f"Blueprint: {BLUEPRINT}", "", "Sources below were searched/fetched from public Microsoft Learn documentation. Notes are paraphrased; each objective is linked to its skill-group research.", ""]
    for group_no, (group, objectives, lead, facts, sources) in enumerate(d["groups"], 1):
        out.append(f'<section class="skillgroup" id="sg-{domain_no}-{group_no}"><h2 id="g-{domain_no}-{group_no}">{domain_no}.{group_no} {esc(group)}</h2>')
        research.append(f"## {domain_no}.{group_no} — {group}")
        research.append(f"\nResearch summary: {lead} " + " ".join(facts))
        research.append("\nSources:")
        research.extend(obj_ref_list(sources).splitlines())
        for item_no, title in enumerate(objectives, 1):
            code = code_for(domain_no, group_no, item_no)
            anchor = anchor_for(code)
            focus = objective_explanation(title, facts[(item_no - 1) % len(facts)])
            research.extend(["", f"### {code} — {title}", f"Research note: {focus}", "Sources:", obj_ref_list(sources)])
            out.append(f'<section class="objective" id="{anchor}" data-skill="{code}"><h3 id="o-{code.replace(".", "-")}">{code} {esc(title)}</h3>')
            out.append(f'<div class="concept"><p>{esc(lead)}</p><p>{esc(focus)}</p></div>')
            out.append('<div class="facts"><h4>Key facts</h4><ul>' + "".join(f"<li>{esc(x)}</li>" for x in facts) + "</ul></div>")
            if group_no == 1 and item_no == 1:
                out.append(f'<figure class="diagram" data-svg="{d["diagram"]}"><figcaption>{esc(group)} — original schematic</figcaption></figure>')
            out.append(f'<div class="tips"><h4>Exam tips &amp; gotchas</h4><ul><li>Start with the stated traffic path and scope, then choose the service that works at the required network or application layer.</li><li>Distinguish control-plane configuration from effective routing, DNS resolution, security policy, and data-plane reachability.</li><li>Confirm current SKU, protocol, region, and service-specific subnet constraints in Learn before finalizing a design.</li></ul></div>')
            out.append('<div class="practice"><h4>Practice</h4>')
            out.append(f'<details class="q"><summary><b>Q1.</b> In a review of “{esc(title)},” what should be verified before selecting the configuration?</summary><div class="answer"><b>Answer:</b> {esc(facts[(item_no - 1) % len(facts)])} <em>Why:</em> the correct design must satisfy the objective while respecting the service boundary and its dependencies.</div></details>')
            out.append(f'<details class="q"><summary><b>Q2.</b> True or false: {esc(facts[(item_no) % len(facts)])}</summary><div class="answer"><b>Answer:</b> True. <em>Why:</em> this is a key distinction for {code}; validate the exact SKU and current service behavior against the cited documentation.</div></details></div>')
            out.append('<div class="learn-more"><b>Learn more</b><ul>' + "".join(f'<li><a href="{url}">{esc(group)} — Microsoft Learn</a></li>' for url in sources[:3]) + "</ul></div></section>")
        out.append("</section>")
    out.append("</section>")
    with open(os.path.join(CONTENT, f"domain{domain_no}.html"), "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    with open(os.path.join(CONTENT, f"learn_src_d{domain_no}.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(research) + "\n")

def make_questions():
    # Original scenarios; counts follow the center of the five blueprint weight ranges.
    banks = [
        [
            ("1.1.1", "Two VNets must later connect to a datacenter over VPN. Which planning step best prevents a common connectivity failure?", ["Choose overlapping address ranges to simplify allocation", "Allocate non-overlapping CIDRs with room for growth", "Use the same subnet prefix in every VNet", "Assign public IPs to every VM"], "b", "Connected networks need non-overlapping address space; reserve capacity for future subnets and routes.", ["https://learn.microsoft.com/en-us/azure/virtual-network/virtual-networks-overview"]),
            ("1.1.3", "An application team plans to deploy Application Gateway alongside VMs. Which subnet plan is appropriate?", ["Place the gateway in a dedicated subnet sized for its deployment", "Share a subnet with unrelated VMs to conserve IPs", "Use the gateway subnet reserved for VPN Gateway", "Delegate the subnet to Microsoft.Network/dnsResolvers"], "a", "Application Gateway requires its own dedicated subnet; subnet choice and size are service-specific.", ["https://learn.microsoft.com/en-us/azure/application-gateway/overview"]),
            ("1.2.7", "On-premises DNS must resolve Azure private DNS zones without running DNS VMs in Azure. Which design fits?", ["Create a public DNS zone", "Use DNS Private Resolver inbound endpoint and conditional forwarding", "Configure an NSG service tag", "Create a NAT Gateway"], "b", "The inbound resolver endpoint accepts queries from connected networks; an on-premises conditional forwarder sends matching private namespaces to it.", ["https://learn.microsoft.com/en-us/azure/dns/dns-private-resolver-overview"]),
            ("1.3.2", "A team expects peered VNets to provide automatic transit from one spoke, through another spoke, to a hub firewall. What should the engineer explain?", ["Peering is transitive by default", "Peering isn't transitive; configure deliberate service chaining and routes", "Only DNS settings control transit", "A public IP prefix enables transit"], "b", "VNet peering isn't transitive by default; a hub/NVA and route design must explicitly provide transit.", ["https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-peering-overview"]),
            ("1.3.10", "A team has selected NAT Gateway for a private workload subnet. Which step applies it to that subnet for outbound SNAT?", ["Associate the NAT Gateway with the subnet and attach its public IP or prefix", "Add it as a DNS forwarding rule", "Associate it with the gateway subnet only", "Configure an NSG inbound rule to the NAT Gateway"], "a", "A NAT Gateway provides outbound connectivity at subnet scope when associated with the subnet and configured with public IP address resources.", ["https://learn.microsoft.com/en-us/azure/nat-gateway/nat-overview"]),
            ("1.4.2", "An operator needs to continuously measure reachability between an Azure VM and an on-premises endpoint. Which Network Watcher tool is best?", ["Connection Monitor", "IP flow verify", "Next hop", "Packet capture"], "a", "Connection Monitor observes end-to-end connectivity over time. IP flow verify and Next hop diagnose point-in-time security and routing decisions.", ["https://learn.microsoft.com/en-us/azure/network-watcher/connection-monitor-overview"]),
            ("1.4.6", "Defender for Cloud identifies a network path that could expose a critical resource. What is the best next step?", ["Treat every attack path as a confirmed breach", "Review the path and affected recommendations against the environment's risk and intended controls", "Disable all VNets", "Replace NSGs with public IP prefixes"], "b", "Attack-path analysis and Secure Score are prioritization evidence; validate the identified path and remediate the relevant exposure.", ["https://learn.microsoft.com/en-us/azure/defender-for-cloud/concept-attack-path"]),
            ("1.1.7", "A service needs a stable, contiguous set of outbound addresses for partner allowlisting. Which address resource is most suitable?", ["Public IP prefix", "Private DNS zone", "Application security group", "Route Server"], "a", "A public IP prefix reserves a contiguous range that can support predictable public IP allocation.", ["https://learn.microsoft.com/en-us/azure/virtual-network/ip-services/public-ip-address-prefix"]),
            ("1.1.10", "A VM-hosted service must accept inbound traffic through an Azure public endpoint. What is required in addition to creating a public IP address?", ["Associate the public IP with a supported resource configuration and permit the traffic through applicable security controls", "Create a private DNS zone only", "Enable a service endpoint on the gateway subnet", "Create an ExpressRoute Global Reach connection"], "a", "A public IP resource must be associated with a supported frontend or NIC configuration, and network security controls still govern allowed traffic.", ["https://learn.microsoft.com/en-us/azure/virtual-network/ip-services/virtual-network-public-ip-address"]),
            ("1.2.6", "VMs in two VNets should resolve names from the same private DNS zone. Which configuration is needed?", ["Link the private DNS zone to both VNets", "Create a separate public zone for each VM", "Add a NAT Gateway to both VNets", "Enable Microsoft peering"], "a", "A private DNS zone must be linked to the VNets whose clients need to resolve its records.", ["https://learn.microsoft.com/en-us/azure/dns/private-dns-virtual-network-links"]),
            ("1.3.9", "A private subnet needs scalable internet egress using a predictable public source IP, without unsolicited inbound connections. What should be selected?", ["Azure NAT Gateway", "Traffic Manager", "Private Link Service", "Route Server"], "a", "NAT Gateway provides subnet-level outbound SNAT and permits only return traffic for outbound-established flows.", ["https://learn.microsoft.com/en-us/azure/nat-gateway/nat-overview"]),
            ("1.4.1", "An operator needs to turn on connectivity diagnostics and collect network logs for Azure IaaS resources. Which service is the principal toolbox?", ["Azure Network Watcher", "Azure Traffic Manager", "Azure DNS", "Azure Private Link"], "a", "Network Watcher provides Azure IaaS monitoring, diagnostic tools, and traffic logging capabilities.", ["https://learn.microsoft.com/en-us/azure/network-watcher/network-watcher-monitoring-overview"]),
        ],
        [
            ("2.1.1", "A branch needs encrypted connectivity to one Azure VNet across the internet. Which service and connection type should be designed?", ["ExpressRoute private peering", "VPN Gateway site-to-site IPsec/IKE", "Traffic Manager priority routing", "Private Link Service"], "b", "A site-to-site VPN forms an encrypted IPsec/IKE tunnel between the on-premises VPN device and Azure VPN Gateway.", ["https://learn.microsoft.com/en-us/azure/vpn-gateway/vpn-gateway-about-vpngateways"]),
            ("2.1.4", "A VPN design needs dynamic route exchange and broad route-based VPN interoperability. Which connection style is the appropriate default?", ["Policy-based VPN", "Route-based VPN", "DNS forwarding", "Service endpoint"], "b", "Route-based VPN uses dynamic routing capability and supports the broader set of gateway scenarios; check peer compatibility and required selectors.", ["https://learn.microsoft.com/en-us/azure/vpn-gateway/vpn-gateway-about-vpngateways"]),
            ("2.2.5", "Remote employees need encrypted access to a VNet from individual laptops. Which VPN model applies?", ["Site-to-site", "Point-to-site", "ExpressRoute Direct", "VNet peering"], "b", "Point-to-site connects individual clients to a VNet using supported tunnel types and authentication.", ["https://learn.microsoft.com/en-us/azure/vpn-gateway/point-to-site-about"]),
            ("2.2.5", "A company selects OpenVPN-based point-to-site connectivity and wants Microsoft Entra authentication. What should be verified first?", ["That the chosen gateway and client configuration support the authentication combination", "That each user has a public IP prefix", "That the VNet uses Microsoft peering", "That the VPN gateway is deployed into AzureFirewallSubnet"], "a", "P2S protocol and authentication capabilities depend on the supported gateway configuration; validate the combination and distribute the matching profile.", ["https://learn.microsoft.com/en-us/azure/vpn-gateway/point-to-site-entra-gateway"]),
            ("2.3.1", "A workload requires private connectivity from a provider network into Azure and dynamic route exchange. Which service matches?", ["Azure ExpressRoute", "Azure Front Door", "Service endpoint", "NAT Gateway"], "a", "ExpressRoute extends customer connectivity to Microsoft cloud over a private provider or direct connection and uses BGP.", ["https://learn.microsoft.com/en-us/azure/expressroute/expressroute-introduction"]),
            ("2.3.3", "A company wants a regional ExpressRoute circuit to survive a peering-location outage. Which design improves resiliency most?", ["Use two circuits in separate peering locations and validate diverse customer paths", "Use one circuit and assume its redundant MSEEs protect every failure", "Add another private DNS zone", "Use a larger subnet"], "a", "Circuit-level redundancy does not eliminate all location or customer-edge failures; separate peering locations improve end-to-end resiliency.", ["https://learn.microsoft.com/en-us/azure/expressroute/expressroute-introduction"]),
            ("2.3.4", "Two datacenters connected through separate ExpressRoute circuits need to exchange traffic over Microsoft's network. Which feature applies?", ["FastPath", "Global Reach", "BFD", "P2S"], "b", "ExpressRoute Global Reach links customer sites through their circuits so cross-site traffic uses the Microsoft network.", ["https://learn.microsoft.com/en-us/azure/expressroute/expressroute-global-reach"]),
            ("2.4.1", "An organization needs managed hub routing, VNet transit, and ExpressRoute plus VPN integration across many branches. Which Virtual WAN type fits?", ["Basic", "Standard", "A private DNS resolver", "NAT Gateway"], "b", "Standard Virtual WAN supports hub routing, VNet transit, VPN, and ExpressRoute connectivity; Basic is limited to S2S VPN.", ["https://learn.microsoft.com/en-us/azure/virtual-wan/virtual-wan-about"]),
            ("2.4.4", "A Virtual WAN engineer must set the aggregate VPN gateway capacity for many branch tunnels. What should inform scale-unit selection?", ["Aggregate expected traffic throughput and resiliency needs", "Number of DNS records", "The count of NSG rules", "The number of public DNS zones"], "a", "Gateway scale units affect aggregate gateway capacity, so size from expected concurrent traffic and required headroom.", ["https://learn.microsoft.com/en-us/azure/virtual-wan/gateway-settings"]),
        ],
        [
            ("3.1.2", "A service needs regional TCP distribution to healthy VM instances without HTTP path inspection. Which service is the best fit?", ["Azure Load Balancer", "Application Gateway", "Traffic Manager", "Azure DNS Private Resolver"], "a", "Load Balancer distributes TCP/UDP flows at Layer 4; Application Gateway makes HTTP-aware Layer 7 routing decisions.", ["https://learn.microsoft.com/en-us/azure/load-balancer/load-balancer-overview"]),
            ("3.1.4", "A database tier must receive traffic only from application workloads within a VNet. What frontend type should be used?", ["Public Load Balancer", "Internal Load Balancer", "Traffic Manager profile", "Front Door endpoint"], "b", "An internal load balancer provides a private frontend for traffic within connected private networks.", ["https://learn.microsoft.com/en-us/azure/load-balancer/load-balancer-overview"]),
            ("3.1.7", "A user needs DNS-based selection among endpoints in multiple regions, with no HTTP proxy processing requirement. Which service applies?", ["Traffic Manager", "Application Gateway", "NAT Gateway", "Gateway Load Balancer"], "a", "Traffic Manager is DNS-based global traffic routing; it doesn't proxy the HTTP request like Front Door or Application Gateway.", ["https://learn.microsoft.com/en-us/azure/traffic-manager/traffic-manager-overview"]),
            ("3.1.8", "An NVA must be inserted transparently into the traffic path of a supported load-balancing architecture. Which service is designed for this chaining?", ["Gateway Load Balancer", "Traffic Manager", "Private DNS zone", "ExpressRoute Direct"], "a", "Gateway Load Balancer helps deploy, scale, and manage NVAs in a transparent service-chaining pattern.", ["https://learn.microsoft.com/en-us/azure/load-balancer/gateway-overview"]),
            ("3.2.3", "A web gateway should scale instance capacity automatically as demand changes. Which Application Gateway mode is appropriate?", ["Autoscaling", "Manual only", "DNS priority routing", "NAT64"], "a", "Application Gateway v2 supports autoscaling; select manual capacity only when the design intentionally manages fixed scale.", ["https://learn.microsoft.com/en-us/azure/application-gateway/overview"]),
            ("3.2.5", "A backend pool shows unhealthy status. Which configuration should be checked first?", ["Probe protocol, port, path, and the backend's response behavior", "The public DNS zone TTL only", "The VPN client root certificate", "The NAT Gateway public IP prefix"], "a", "Probe settings and backend health response determine whether Application Gateway considers a backend eligible.", ["https://learn.microsoft.com/en-us/azure/application-gateway/application-gateway-probe-overview"]),
            ("3.2.7", "Requests for /images and /api must reach different backend pools based on URL path. Which component routes them?", ["Application Gateway request-routing rules with path-based maps", "NSG priority", "NAT Gateway", "ExpressRoute private peering"], "a", "Application Gateway can use URL path-based routing to send HTTP(S) requests to distinct backend pools.", ["https://learn.microsoft.com/en-us/azure/application-gateway/url-route-overview"]),
            ("3.3.3", "A globally distributed web application needs edge routing, caching, and an origin accessible only through Private Link. Which service tier should be considered?", ["Front Door Premium", "Load Balancer Standard", "Traffic Manager", "Application Gateway Standard_v2"], "a", "Front Door Premium supports Private Link to supported origins and provides global web delivery capabilities; verify origin type support.", ["https://learn.microsoft.com/en-us/azure/frontdoor/private-link"]),
        ],
        [
            ("4.1.1", "A storage account must be reached through a private IP in a selected VNet, with access scoped to that specific account. Which option fits?", ["Private endpoint", "Service endpoint", "Public DNS zone", "NAT Gateway"], "a", "A private endpoint is a NIC with a private address that maps to a specific service resource.", ["https://learn.microsoft.com/en-us/azure/private-link/private-endpoint-overview"]),
            ("4.1.5", "After creating a private endpoint, clients still resolve the storage hostname to a public address. What must be configured?", ["Private DNS zone integration and links/forwarding for client VNets", "An NSG deny rule", "An outbound load-balancing rule", "ExpressRoute Microsoft peering"], "a", "Private endpoint access depends on name resolution directing the service hostname to its private IP from each client context.", ["https://learn.microsoft.com/en-us/azure/private-link/private-endpoint-dns"]),
            ("4.1.4", "A service provider exposes a customer-owned service privately to another tenant. Which resource exposes that service?", ["Private Link Service behind a Standard Load Balancer", "Private DNS Resolver", "Service endpoint policy", "Traffic Manager"], "a", "Private Link Service exposes a provider-side service, commonly using a Standard Load Balancer frontend, for consumer private endpoints.", ["https://learn.microsoft.com/en-us/azure/private-link/private-link-service-overview"]),
            ("4.2.1", "A subnet should access an Azure service using VNet identity, while the service continues to use its public endpoint. Which feature applies?", ["Service endpoint", "Private endpoint", "VPN Gateway", "Private Link Service"], "a", "Service endpoints extend subnet identity to a supported Azure service; unlike Private Link, they don't place a private IP endpoint in the VNet.", ["https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-service-endpoints-overview"]),
            ("4.2.3", "An administrator needs to limit service-endpoint access to selected resources rather than every resource of the service. What policy can help?", ["Service endpoint policy", "WAF policy", "Route Server policy", "VPN IPsec policy"], "a", "Service endpoint policies provide granular filtering to supported Azure service resources through service endpoints.", ["https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-service-endpoint-policies-overview"]),
            ("4.1.6", "On-premises clients must resolve a Private Link endpoint's name and reach it privately. Which design is required?", ["Private DNS resolution plus VPN or ExpressRoute routing to the VNet", "A public DNS zone only", "Traffic Manager priority routing", "A public load balancer"], "a", "Private Link is reachable from on-premises over connected private networks, while DNS forwarding must resolve the service name to the private endpoint.", ["https://learn.microsoft.com/en-us/azure/private-link/private-endpoint-dns"]),
        ],
        [
            ("5.1.1", "An operator needs a stateful allow rule for application traffic at the workload subnet boundary. Which resource should be configured?", ["NSG", "Traffic Manager", "Private DNS zone", "ExpressRoute circuit"], "a", "An NSG contains stateful inbound and outbound rules applied to subnet or NIC scope.", ["https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview"]),
            ("5.1.5", "A workload rule should refer to a changing set of web-server NICs without listing individual IP addresses. Which feature helps?", ["Application Security Group", "Public IP Prefix", "Local Network Gateway", "Connection Monitor"], "a", "ASGs let NSG rules refer to groups of network interfaces by application role.", ["https://learn.microsoft.com/en-us/azure/virtual-network/application-security-groups"]),
            ("5.1.7", "A team wants current flow logging for a VNet and awareness of the planned flow-log direction. Which option should they use?", ["Virtual network flow logs", "Create new NSG flow logs", "Traffic Manager logs", "BGP community logs only"], "a", "Microsoft recommends virtual network flow logs; NSG flow logs are scheduled to retire, so new deployments should use VNet flow logs.", ["https://learn.microsoft.com/en-us/azure/network-watcher/vnet-flow-logs-overview"]),
            ("5.1.8", "A VM's outbound packet is being denied. Which tool identifies the NSG rule responsible for a specified IP flow?", ["IP flow verify", "Traffic Analytics", "DNS Private Resolver", "ExpressRoute FastPath"], "a", "IP flow verify reports whether a flow is allowed or denied and identifies the matching security rule.", ["https://learn.microsoft.com/en-us/azure/network-watcher/ip-flow-verify-overview"]),
            ("5.2.2", "A small deployment needs essential cloud firewall protection, while a second option requires advanced IDPS. Which SKU distinction is relevant?", ["Basic is for simpler needs; Premium includes advanced capabilities such as IDPS", "Basic includes all Premium capabilities", "Premium is DNS only", "Standard is a WAF policy"], "a", "Azure Firewall Basic, Standard, and Premium differ in features and scale; Premium includes advanced capabilities such as signature-based IDPS.", ["https://learn.microsoft.com/en-us/azure/firewall/overview"]),
            ("5.2.5", "Traffic is sent to Azure Firewall but bypasses inspection. What should be reviewed?", ["Effective routes and firewall policy/rule coverage", "Only the public DNS SOA record", "VPN client package version", "Traffic Manager endpoint priority"], "a", "Firewall inspection requires both policy permitting or denying the intended traffic and routes that steer the traffic through the firewall.", ["https://learn.microsoft.com/en-us/azure/firewall/overview"]),
            ("5.3.3", "A security team wants a WAF to log matched attacks while tuning false positives without blocking requests. Which mode is appropriate?", ["Detection", "Prevention", "Route-based", "Forced tunneling"], "a", "Detection mode logs rule matches but doesn't block; prevention mode enforces blocking behavior.", ["https://learn.microsoft.com/en-us/azure/web-application-firewall/overview"]),
            ("5.3.6", "An organization needs centralized HTTP attack filtering for a regional web app and wants to scope protections to a gateway. What should be implemented?", ["WAF policy associated with Application Gateway", "NSG only", "NAT Gateway", "ExpressRoute Microsoft peering"], "a", "Application Gateway WAF policy defines managed/custom rules and enforcement mode, then is associated with the relevant gateway scope.", ["https://learn.microsoft.com/en-us/azure/web-application-firewall/ag/ag-overview"]),
        ],
    ]
    for domain_no, bank in enumerate(banks, 1):
        questions = []
        for i, (objective, stem, choices, answer, explanation, refs) in enumerate(bank, 1):
            ids = ["a", "b", "c", "d"]
            options = [{"id": ids[j], "text": choices[j]} for j in range(len(choices))]
            questions.append({"id": f"q{domain_no}-{i:03d}", "objective": objective, "type": "single", "stem": stem, "options": options, "answer": answer, "explanation": explanation, "refs": refs})
        write_json(os.path.join(QUESTIONS, f"domain{domain_no}.json"), {"domain": domain_no, "domain_title": DOMAINS[domain_no - 1]["title"], "questions": questions})

def main():
    with open(os.path.join(ROOT, "config.json"), "w", encoding="utf-8") as f:
        json.dump({
            "exam": "AZ-700",
            "title": "Designing and Implementing Microsoft Azure Networking Solutions",
            "description": "Design, implement, monitor, and troubleshoot Azure networking, connectivity, application delivery, private service access, and network security.",
            "doc_title": "AZ-700 Study Guide (Community Edition) — Designing and Implementing Microsoft Azure Networking Solutions",
            "brand": "AZ-700",
            "brand_sub": "Azure Networking Solutions — Study Guide",
            "official_url": BLUEPRINT,
            "weights": {d["title"]: d["weight"] for d in DOMAINS},
            "passing_note": "AZ-700 passes at 700/1000. Microsoft does not publish the raw-score mapping, so the readiness estimate is unofficial and based on percent correct only.",
            "status": "complete",
            "last_refreshed": "2026-12-10",
            "fragments": ["frontmatter.html"] + [f"domain{i}.html" for i in range(1, 6)] + ["appendices.html"],
            "output_html": "AZ-700.html",
        }, f, ensure_ascii=False, indent=2)
        f.write("\n")
    write_frontmatter = build_frontmatter()
    with open(os.path.join(CONTENT, "frontmatter.html"), "w", encoding="utf-8") as f:
        f.write(write_frontmatter + "\n")
    for i, d in enumerate(DOMAINS, 1):
        build_domain(i, d)
    with open(os.path.join(CONTENT, "TEMPLATE_PUBLIC.md"), "w", encoding="utf-8") as f:
        f.write("# AZ-700 official Skills Measured outline\n\n")
        f.write("> Current English blueprint: Skills measured as of July 27, 2026. Titles and weights follow the official study guide.\n")
        f.write(f"> Source: {BLUEPRINT}\n\n")
        for di, d in enumerate(DOMAINS, 1):
            f.write(f"## {d['title']} ({d['weight']}) <!-- domain{di} / d{di} -->\n\n")
            for gi, (g, objs, _, _, _) in enumerate(d["groups"], 1):
                f.write(f"### {g} <!-- g-{di}-{gi} / sg-{di}-{gi} -->\n\n")
                for oi, title in enumerate(objs, 1):
                    code = code_for(di, gi, oi)
                    f.write(f"- **{code}** {title} <!-- o-{code.replace('.', '-')} / {anchor_for(code)} -->\n")
                f.write("\n")
    make_questions()

if __name__ == "__main__":
    main()
