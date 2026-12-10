# AZ-700 official Skills Measured outline

> Current English blueprint: Skills measured as of July 27, 2026. Titles and weights follow the official study guide.
> Source: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-700

## Design and implement core networking infrastructure (25–30%) <!-- domain1 / d1 -->

### Design and implement IP addressing for Azure resources <!-- g-1-1 / sg-1-1 -->

- **1.1.1** Plan and implement network segmentation and address spaces <!-- o-1-1-1 / obj-1-1-1 -->
- **1.1.2** Create a virtual network (VNet) <!-- o-1-1-2 / obj-1-1-2 -->
- **1.1.3** Plan and configure subnetting for services, including virtual network gateways, private endpoints, service endpoints, firewalls, application gateways, VNet-integrated platform services, and Azure Bastion <!-- o-1-1-3 / obj-1-1-3 -->
- **1.1.4** Plan and configure subnet delegation <!-- o-1-1-4 / obj-1-1-4 -->
- **1.1.5** Plan and configure shared or dedicated subnets <!-- o-1-1-5 / obj-1-1-5 -->
- **1.1.6** Create a Public IP Prefix <!-- o-1-1-6 / obj-1-1-6 -->
- **1.1.7** Choose when to use a public IP address prefix <!-- o-1-1-7 / obj-1-1-7 -->
- **1.1.8** Plan and implement a Custom IP address prefix (bring your own IP) <!-- o-1-1-8 / obj-1-1-8 -->
- **1.1.9** Create a public IP address <!-- o-1-1-9 / obj-1-1-9 -->
- **1.1.10** Associate public IP addresses to resources <!-- o-1-1-10 / obj-1-1-10 -->

### Design and implement name resolution <!-- g-1-2 / sg-1-2 -->

- **1.2.1** Design name resolution inside a VNet <!-- o-1-2-1 / obj-1-2-1 -->
- **1.2.2** Configure DNS settings for a VNet <!-- o-1-2-2 / obj-1-2-2 -->
- **1.2.3** Design public DNS zones <!-- o-1-2-3 / obj-1-2-3 -->
- **1.2.4** Design private DNS zones <!-- o-1-2-4 / obj-1-2-4 -->
- **1.2.5** Configure public and private DNS zones <!-- o-1-2-5 / obj-1-2-5 -->
- **1.2.6** Link a private DNS zone to a VNet <!-- o-1-2-6 / obj-1-2-6 -->
- **1.2.7** Design and implement Azure DNS Private Resolver <!-- o-1-2-7 / obj-1-2-7 -->

### Design and implement VNet connectivity and routing <!-- g-1-3 / sg-1-3 -->

- **1.3.1** Design service chaining, including gateway transit <!-- o-1-3-1 / obj-1-3-1 -->
- **1.3.2** Implement VNet peering <!-- o-1-3-2 / obj-1-3-2 -->
- **1.3.3** Implement and manage virtual network connectivity by using Azure Virtual Network Manager <!-- o-1-3-3 / obj-1-3-3 -->
- **1.3.4** Design and implement user-defined routes (UDRs) <!-- o-1-3-4 / obj-1-3-4 -->
- **1.3.5** Associate a route table with a subnet <!-- o-1-3-5 / obj-1-3-5 -->
- **1.3.6** Configure forced tunneling <!-- o-1-3-6 / obj-1-3-6 -->
- **1.3.7** Diagnose and resolve routing issues <!-- o-1-3-7 / obj-1-3-7 -->
- **1.3.8** Design and implement Azure Route Server <!-- o-1-3-8 / obj-1-3-8 -->
- **1.3.9** Identify appropriate use cases for Azure NAT Gateway <!-- o-1-3-9 / obj-1-3-9 -->
- **1.3.10** Implement Azure NAT Gateway <!-- o-1-3-10 / obj-1-3-10 -->

### Monitor networks <!-- g-1-4 / sg-1-4 -->

- **1.4.1** Configure monitoring, network diagnostics, and logs in Azure Network Watcher <!-- o-1-4-1 / obj-1-4-1 -->
- **1.4.2** Monitor and troubleshoot network health by using Azure Network Watcher <!-- o-1-4-2 / obj-1-4-2 -->
- **1.4.3** Monitor and troubleshoot networks by using Azure Monitor for Networks <!-- o-1-4-3 / obj-1-4-3 -->
- **1.4.4** Activate and monitor distributed denial-of-service (DDoS) protection <!-- o-1-4-4 / obj-1-4-4 -->
- **1.4.5** Evaluate network security recommendations identified by Microsoft Defender for Cloud Secure Score <!-- o-1-4-5 / obj-1-4-5 -->
- **1.4.6** Evaluate network security recommendations identified by Microsoft Defender for Cloud attack path analysis <!-- o-1-4-6 / obj-1-4-6 -->
- **1.4.7** Identify network resources by using Cloud Security Explorer in Microsoft Defender for Cloud <!-- o-1-4-7 / obj-1-4-7 -->

## Design, implement, and manage connectivity services (20–25%) <!-- domain2 / d2 -->

### Design, implement, and manage a site-to-site VPN connection <!-- g-2-1 / sg-2-1 -->

- **2.1.1** Design a site-to-site VPN connection, including for high availability <!-- o-2-1-1 / obj-2-1-1 -->
- **2.1.2** Select an appropriate virtual network gateway stock-keeping unit (SKU) for site-to-site VPN requirements <!-- o-2-1-2 / obj-2-1-2 -->
- **2.1.3** Implement a site-to-site VPN connection <!-- o-2-1-3 / obj-2-1-3 -->
- **2.1.4** Identify when to use a policy-based VPN versus a route-based VPN connection <!-- o-2-1-4 / obj-2-1-4 -->
- **2.1.5** Create and configure a local network gateway <!-- o-2-1-5 / obj-2-1-5 -->
- **2.1.6** Create and configure an IPsec/Internet Key Exchange (IKE) policy <!-- o-2-1-6 / obj-2-1-6 -->
- **2.1.7** Create and configure a virtual network gateway <!-- o-2-1-7 / obj-2-1-7 -->
- **2.1.8** Diagnose and resolve virtual network gateway connectivity issues <!-- o-2-1-8 / obj-2-1-8 -->
- **2.1.9** Implement Azure Extended Network <!-- o-2-1-9 / obj-2-1-9 -->

### Design, implement, and manage a point-to-site VPN connection <!-- g-2-2 / sg-2-2 -->

- **2.2.1** Select an appropriate virtual network gateway SKU for point-to-site VPN requirements <!-- o-2-2-1 / obj-2-2-1 -->
- **2.2.2** Select and configure a tunnel type <!-- o-2-2-2 / obj-2-2-2 -->
- **2.2.3** Select an appropriate authentication method <!-- o-2-2-3 / obj-2-2-3 -->
- **2.2.4** Configure RADIUS authentication <!-- o-2-2-4 / obj-2-2-4 -->
- **2.2.5** Configure authentication by using Microsoft Entra ID <!-- o-2-2-5 / obj-2-2-5 -->
- **2.2.6** Implement a VPN client configuration file <!-- o-2-2-6 / obj-2-2-6 -->
- **2.2.7** Diagnose and resolve client-side and authentication issues <!-- o-2-2-7 / obj-2-2-7 -->
- **2.2.8** Specify Azure requirements for Always On VPN <!-- o-2-2-8 / obj-2-2-8 -->
- **2.2.9** Specify Azure requirements for Azure Network Adapter <!-- o-2-2-9 / obj-2-2-9 -->

### Design and implement Azure ExpressRoute <!-- g-2-3 / sg-2-3 -->

- **2.3.1** Select an ExpressRoute connectivity model <!-- o-2-3-1 / obj-2-3-1 -->
- **2.3.2** Select an appropriate ExpressRoute SKU and tier <!-- o-2-3-2 / obj-2-3-2 -->
- **2.3.3** Design and implement ExpressRoute to meet requirements, including cross-region connectivity, redundancy, and disaster recovery <!-- o-2-3-3 / obj-2-3-3 -->
- **2.3.4** Design and implement ExpressRoute options, including Global Reach, FastPath, and ExpressRoute Direct <!-- o-2-3-4 / obj-2-3-4 -->
- **2.3.5** Choose between Azure private peering only, Microsoft peering only, or both <!-- o-2-3-5 / obj-2-3-5 -->
- **2.3.6** Configure Azure private peering <!-- o-2-3-6 / obj-2-3-6 -->
- **2.3.7** Configure Microsoft peering <!-- o-2-3-7 / obj-2-3-7 -->
- **2.3.8** Create and configure an ExpressRoute gateway <!-- o-2-3-8 / obj-2-3-8 -->
- **2.3.9** Connect a virtual network to an ExpressRoute circuit <!-- o-2-3-9 / obj-2-3-9 -->
- **2.3.10** Recommend a route advertisement configuration <!-- o-2-3-10 / obj-2-3-10 -->
- **2.3.11** Configure encryption over ExpressRoute <!-- o-2-3-11 / obj-2-3-11 -->
- **2.3.12** Implement Bidirectional Forwarding Detection <!-- o-2-3-12 / obj-2-3-12 -->
- **2.3.13** Diagnose and resolve ExpressRoute connection issues <!-- o-2-3-13 / obj-2-3-13 -->

### Design and implement an Azure Virtual WAN architecture <!-- g-2-4 / sg-2-4 -->

- **2.4.1** Select a Virtual WAN SKU <!-- o-2-4-1 / obj-2-4-1 -->
- **2.4.2** Design a Virtual WAN architecture, including selecting types and services <!-- o-2-4-2 / obj-2-4-2 -->
- **2.4.3** Create a virtual hub in Virtual WAN <!-- o-2-4-3 / obj-2-4-3 -->
- **2.4.4** Choose an appropriate scale unit for each gateway type <!-- o-2-4-4 / obj-2-4-4 -->
- **2.4.5** Deploy a gateway into a virtual hub <!-- o-2-4-5 / obj-2-4-5 -->
- **2.4.6** Configure virtual hub routing <!-- o-2-4-6 / obj-2-4-6 -->
- **2.4.7** Integrate a virtual hub with a third-party NVA for cloud connectivity <!-- o-2-4-7 / obj-2-4-7 -->

## Design and implement application delivery services (15–20%) <!-- domain3 / d3 -->

### Design and implement Azure Load Balancer and Azure Traffic Manager <!-- g-3-1 / sg-3-1 -->

- **3.1.1** Map requirements to features and capabilities of Azure Load Balancer <!-- o-3-1-1 / obj-3-1-1 -->
- **3.1.2** Identify appropriate use cases for Azure Load Balancer <!-- o-3-1-2 / obj-3-1-2 -->
- **3.1.3** Choose an Azure Load Balancer SKU and tier <!-- o-3-1-3 / obj-3-1-3 -->
- **3.1.4** Choose between public and internal load balancers <!-- o-3-1-4 / obj-3-1-4 -->
- **3.1.5** Choose between regional and cross-region load balancers <!-- o-3-1-5 / obj-3-1-5 -->
- **3.1.6** Create and configure an Azure Load Balancer <!-- o-3-1-6 / obj-3-1-6 -->
- **3.1.7** Implement Azure Traffic Manager <!-- o-3-1-7 / obj-3-1-7 -->
- **3.1.8** Implement Gateway Load Balancer <!-- o-3-1-8 / obj-3-1-8 -->
- **3.1.9** Implement a load balancing rule <!-- o-3-1-9 / obj-3-1-9 -->
- **3.1.10** Create and configure inbound NAT rules <!-- o-3-1-10 / obj-3-1-10 -->
- **3.1.11** Create and configure explicit outbound rules, including source network address translation (SNAT) <!-- o-3-1-11 / obj-3-1-11 -->

### Design and implement Azure Application Gateway <!-- g-3-2 / sg-3-2 -->

- **3.2.1** Map requirements to features and capabilities of Azure Application Gateway <!-- o-3-2-1 / obj-3-2-1 -->
- **3.2.2** Identify appropriate use cases for Azure Application Gateway <!-- o-3-2-2 / obj-3-2-2 -->
- **3.2.3** Choose between manual and autoscale <!-- o-3-2-3 / obj-3-2-3 -->
- **3.2.4** Create a backend pool <!-- o-3-2-4 / obj-3-2-4 -->
- **3.2.5** Configure health probes <!-- o-3-2-5 / obj-3-2-5 -->
- **3.2.6** Configure listeners <!-- o-3-2-6 / obj-3-2-6 -->
- **3.2.7** Configure routing rules <!-- o-3-2-7 / obj-3-2-7 -->
- **3.2.8** Configure HTTP settings <!-- o-3-2-8 / obj-3-2-8 -->
- **3.2.9** Configure Transport Layer Security (TLS) <!-- o-3-2-9 / obj-3-2-9 -->
- **3.2.10** Configure rewrite rule sets <!-- o-3-2-10 / obj-3-2-10 -->

### Design and implement Azure Front Door <!-- g-3-3 / sg-3-3 -->

- **3.3.1** Map requirements to features and capabilities of Azure Front Door <!-- o-3-3-1 / obj-3-3-1 -->
- **3.3.2** Identify appropriate use cases for Azure Front Door <!-- o-3-3-2 / obj-3-3-2 -->
- **3.3.3** Choose an appropriate tier <!-- o-3-3-3 / obj-3-3-3 -->
- **3.3.4** Configure an Azure Front Door, including routing, origins, and endpoints <!-- o-3-3-4 / obj-3-3-4 -->
- **3.3.5** Configure TLS termination and end-to-end TLS encryption <!-- o-3-3-5 / obj-3-3-5 -->
- **3.3.6** Configure caching <!-- o-3-3-6 / obj-3-3-6 -->
- **3.3.7** Configure traffic acceleration <!-- o-3-3-7 / obj-3-3-7 -->
- **3.3.8** Implement rules, URL rewrite, and URL redirect <!-- o-3-3-8 / obj-3-3-8 -->
- **3.3.9** Secure an origin by using Azure Private Link in Azure Front Door <!-- o-3-3-9 / obj-3-3-9 -->

## Design and implement private access to Azure services (10–15%) <!-- domain4 / d4 -->

### Design and implement Azure Private Link service and Azure private endpoints <!-- g-4-1 / sg-4-1 -->

- **4.1.1** Plan private endpoints <!-- o-4-1-1 / obj-4-1-1 -->
- **4.1.2** Create private endpoints <!-- o-4-1-2 / obj-4-1-2 -->
- **4.1.3** Configure access to private endpoints <!-- o-4-1-3 / obj-4-1-3 -->
- **4.1.4** Create a Private Link service <!-- o-4-1-4 / obj-4-1-4 -->
- **4.1.5** Integrate Private Link and Private Endpoint with DNS <!-- o-4-1-5 / obj-4-1-5 -->
- **4.1.6** Integrate a Private Link service with on-premises clients <!-- o-4-1-6 / obj-4-1-6 -->

### Design and implement service endpoints <!-- g-4-2 / sg-4-2 -->

- **4.2.1** Choose when to use a service endpoint <!-- o-4-2-1 / obj-4-2-1 -->
- **4.2.2** Create service endpoints <!-- o-4-2-2 / obj-4-2-2 -->
- **4.2.3** Configure service endpoint policies <!-- o-4-2-3 / obj-4-2-3 -->
- **4.2.4** Configure access to service endpoints <!-- o-4-2-4 / obj-4-2-4 -->

## Design and implement Azure network security services (15–20%) <!-- domain5 / d5 -->

### Implement and manage network security groups <!-- g-5-1 / sg-5-1 -->

- **5.1.1** Create a network security group (NSG) <!-- o-5-1-1 / obj-5-1-1 -->
- **5.1.2** Associate a NSG to a subnet or network interface <!-- o-5-1-2 / obj-5-1-2 -->
- **5.1.3** Create an application security group (ASG) <!-- o-5-1-3 / obj-5-1-3 -->
- **5.1.4** Associate an ASG to a network interface <!-- o-5-1-4 / obj-5-1-4 -->
- **5.1.5** Create and configure NSG inbound and outbound security rules <!-- o-5-1-5 / obj-5-1-5 -->
- **5.1.6** Implement virtual network flow logs <!-- o-5-1-6 / obj-5-1-6 -->
- **5.1.7** Interpret virtual network flow logs <!-- o-5-1-7 / obj-5-1-7 -->
- **5.1.8** Verify IP flow <!-- o-5-1-8 / obj-5-1-8 -->
- **5.1.9** Configure an NSG for remote server administration, including Azure Bastion <!-- o-5-1-9 / obj-5-1-9 -->
- **5.1.10** Implement and manage virtual network security by using Azure Virtual Network Manager <!-- o-5-1-10 / obj-5-1-10 -->

### Design and implement Azure Firewall and Azure Firewall Manager <!-- g-5-2 / sg-5-2 -->

- **5.2.1** Map requirements to features and capabilities of Azure Firewall <!-- o-5-2-1 / obj-5-2-1 -->
- **5.2.2** Select an appropriate Azure Firewall SKU <!-- o-5-2-2 / obj-5-2-2 -->
- **5.2.3** Design an Azure Firewall deployment <!-- o-5-2-3 / obj-5-2-3 -->
- **5.2.4** Create and implement an Azure Firewall deployment <!-- o-5-2-4 / obj-5-2-4 -->
- **5.2.5** Configure Azure Firewall rules <!-- o-5-2-5 / obj-5-2-5 -->
- **5.2.6** Create and implement Azure Firewall Manager policies <!-- o-5-2-6 / obj-5-2-6 -->
- **5.2.7** Create a secure hub by deploying Azure Firewall inside an Azure Virtual WAN hub <!-- o-5-2-7 / obj-5-2-7 -->

### Design and implement a Web Application Firewall (WAF) deployment <!-- g-5-3 / sg-5-3 -->

- **5.3.1** Map requirements to features and capabilities of WAF <!-- o-5-3-1 / obj-5-3-1 -->
- **5.3.2** Design a WAF deployment <!-- o-5-3-2 / obj-5-3-2 -->
- **5.3.3** Configure detection or prevention mode <!-- o-5-3-3 / obj-5-3-3 -->
- **5.3.4** Configure rule sets for WAF on Azure Front Door <!-- o-5-3-4 / obj-5-3-4 -->
- **5.3.5** Configure rule sets for WAF on Application Gateway <!-- o-5-3-5 / obj-5-3-5 -->
- **5.3.6** Implement a WAF policy <!-- o-5-3-6 / obj-5-3-6 -->
- **5.3.7** Associate a WAF policy <!-- o-5-3-7 / obj-5-3-7 -->

