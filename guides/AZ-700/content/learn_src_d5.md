# AZ-700 Domain 5 research notes

Blueprint: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-700

Sources below were searched/fetched from public Microsoft Learn documentation. Notes are paraphrased; each objective is linked to its skill-group research.

## 5.1 — Implement and manage network security groups

Research summary: NSGs apply stateful allow/deny rules at subnet or NIC scope. Application Security Groups let rules name groups of workload interfaces rather than hard-coding every address; Network Watcher and flow logs help verify observed behavior. Lower numeric priority values are evaluated first; the first matching NSG rule determines the result. When both subnet and NIC NSGs apply, traffic must be permitted through both applicable rule sets. Use virtual network flow logs (the current direction for flow logging) and IP flow verify to pair traffic evidence with the effective rule decision.

Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview
- https://learn.microsoft.com/en-us/azure/network-watcher/vnet-flow-logs-overview
- https://learn.microsoft.com/en-us/azure/network-watcher/ip-flow-verify-overview
- https://learn.microsoft.com/en-us/azure/virtual-network-manager/overview

### 5.1.1 — Create a network security group (NSG)
Research note: Treat this as a create a network security group (NSG) design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Lower numeric priority values are evaluated first; the first matching NSG rule determines the result.
Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview
- https://learn.microsoft.com/en-us/azure/network-watcher/vnet-flow-logs-overview
- https://learn.microsoft.com/en-us/azure/network-watcher/ip-flow-verify-overview
- https://learn.microsoft.com/en-us/azure/virtual-network-manager/overview

### 5.1.2 — Associate a NSG to a subnet or network interface
Research note: Treat this as a associate a NSG to a subnet or network interface design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. When both subnet and NIC NSGs apply, traffic must be permitted through both applicable rule sets.
Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview
- https://learn.microsoft.com/en-us/azure/network-watcher/vnet-flow-logs-overview
- https://learn.microsoft.com/en-us/azure/network-watcher/ip-flow-verify-overview
- https://learn.microsoft.com/en-us/azure/virtual-network-manager/overview

### 5.1.3 — Create an application security group (ASG)
Research note: Treat this as a create an application security group (ASG) design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Use virtual network flow logs (the current direction for flow logging) and IP flow verify to pair traffic evidence with the effective rule decision.
Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview
- https://learn.microsoft.com/en-us/azure/network-watcher/vnet-flow-logs-overview
- https://learn.microsoft.com/en-us/azure/network-watcher/ip-flow-verify-overview
- https://learn.microsoft.com/en-us/azure/virtual-network-manager/overview

### 5.1.4 — Associate an ASG to a network interface
Research note: Treat this as a associate an ASG to a network interface design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Lower numeric priority values are evaluated first; the first matching NSG rule determines the result.
Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview
- https://learn.microsoft.com/en-us/azure/network-watcher/vnet-flow-logs-overview
- https://learn.microsoft.com/en-us/azure/network-watcher/ip-flow-verify-overview
- https://learn.microsoft.com/en-us/azure/virtual-network-manager/overview

### 5.1.5 — Create and configure NSG inbound and outbound security rules
Research note: Treat this as a create and configure NSG inbound and outbound security rules design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. When both subnet and NIC NSGs apply, traffic must be permitted through both applicable rule sets.
Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview
- https://learn.microsoft.com/en-us/azure/network-watcher/vnet-flow-logs-overview
- https://learn.microsoft.com/en-us/azure/network-watcher/ip-flow-verify-overview
- https://learn.microsoft.com/en-us/azure/virtual-network-manager/overview

### 5.1.6 — Implement virtual network flow logs
Research note: Treat this as a implement virtual network flow logs design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Use virtual network flow logs (the current direction for flow logging) and IP flow verify to pair traffic evidence with the effective rule decision.
Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview
- https://learn.microsoft.com/en-us/azure/network-watcher/vnet-flow-logs-overview
- https://learn.microsoft.com/en-us/azure/network-watcher/ip-flow-verify-overview
- https://learn.microsoft.com/en-us/azure/virtual-network-manager/overview

### 5.1.7 — Interpret virtual network flow logs
Research note: Treat this as a interpret virtual network flow logs design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Lower numeric priority values are evaluated first; the first matching NSG rule determines the result.
Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview
- https://learn.microsoft.com/en-us/azure/network-watcher/vnet-flow-logs-overview
- https://learn.microsoft.com/en-us/azure/network-watcher/ip-flow-verify-overview
- https://learn.microsoft.com/en-us/azure/virtual-network-manager/overview

### 5.1.8 — Verify IP flow
Research note: Treat this as a verify IP flow design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. When both subnet and NIC NSGs apply, traffic must be permitted through both applicable rule sets.
Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview
- https://learn.microsoft.com/en-us/azure/network-watcher/vnet-flow-logs-overview
- https://learn.microsoft.com/en-us/azure/network-watcher/ip-flow-verify-overview
- https://learn.microsoft.com/en-us/azure/virtual-network-manager/overview

### 5.1.9 — Configure an NSG for remote server administration, including Azure Bastion
Research note: Treat this as a configure an NSG for remote server administration, including Azure Bastion design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Use virtual network flow logs (the current direction for flow logging) and IP flow verify to pair traffic evidence with the effective rule decision.
Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview
- https://learn.microsoft.com/en-us/azure/network-watcher/vnet-flow-logs-overview
- https://learn.microsoft.com/en-us/azure/network-watcher/ip-flow-verify-overview
- https://learn.microsoft.com/en-us/azure/virtual-network-manager/overview

### 5.1.10 — Implement and manage virtual network security by using Azure Virtual Network Manager
Research note: Treat this as a implement and manage virtual network security by using Azure Virtual Network Manager design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Lower numeric priority values are evaluated first; the first matching NSG rule determines the result.
Sources:
- https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview
- https://learn.microsoft.com/en-us/azure/network-watcher/vnet-flow-logs-overview
- https://learn.microsoft.com/en-us/azure/network-watcher/ip-flow-verify-overview
- https://learn.microsoft.com/en-us/azure/virtual-network-manager/overview
## 5.2 — Design and implement Azure Firewall and Azure Firewall Manager

Research summary: Azure Firewall is a managed, stateful network firewall for centralized ingress, egress, and east-west inspection. Firewall Policy provides reusable rule collections; Firewall Manager coordinates policies and secure hubs across environments. Standard adds threat intelligence and L3–L7 filtering; Premium adds advanced capabilities such as IDPS and TLS inspection, subject to scenario requirements. Use the dedicated AzureFirewallSubnet and plan routes so traffic actually traverses the firewall. Secure Virtual Hub deployment uses Virtual WAN routing integration; don't assume a classic hub VNet route table is the same configuration.

Sources:
- https://learn.microsoft.com/en-us/azure/firewall/overview
- https://learn.microsoft.com/en-us/azure/firewall/policy-overview
- https://learn.microsoft.com/en-us/azure/firewall-manager/overview
- https://learn.microsoft.com/en-us/azure/firewall-manager/secure-cloud-network

### 5.2.1 — Map requirements to features and capabilities of Azure Firewall
Research note: Treat this as a map requirements to features and capabilities of Azure Firewall design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Standard adds threat intelligence and L3–L7 filtering; Premium adds advanced capabilities such as IDPS and TLS inspection, subject to scenario requirements.
Sources:
- https://learn.microsoft.com/en-us/azure/firewall/overview
- https://learn.microsoft.com/en-us/azure/firewall/policy-overview
- https://learn.microsoft.com/en-us/azure/firewall-manager/overview
- https://learn.microsoft.com/en-us/azure/firewall-manager/secure-cloud-network

### 5.2.2 — Select an appropriate Azure Firewall SKU
Research note: Treat this as a select an appropriate Azure Firewall SKU design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Use the dedicated AzureFirewallSubnet and plan routes so traffic actually traverses the firewall.
Sources:
- https://learn.microsoft.com/en-us/azure/firewall/overview
- https://learn.microsoft.com/en-us/azure/firewall/policy-overview
- https://learn.microsoft.com/en-us/azure/firewall-manager/overview
- https://learn.microsoft.com/en-us/azure/firewall-manager/secure-cloud-network

### 5.2.3 — Design an Azure Firewall deployment
Research note: Treat this as a design an Azure Firewall deployment design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Secure Virtual Hub deployment uses Virtual WAN routing integration; don't assume a classic hub VNet route table is the same configuration.
Sources:
- https://learn.microsoft.com/en-us/azure/firewall/overview
- https://learn.microsoft.com/en-us/azure/firewall/policy-overview
- https://learn.microsoft.com/en-us/azure/firewall-manager/overview
- https://learn.microsoft.com/en-us/azure/firewall-manager/secure-cloud-network

### 5.2.4 — Create and implement an Azure Firewall deployment
Research note: Treat this as a create and implement an Azure Firewall deployment design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Standard adds threat intelligence and L3–L7 filtering; Premium adds advanced capabilities such as IDPS and TLS inspection, subject to scenario requirements.
Sources:
- https://learn.microsoft.com/en-us/azure/firewall/overview
- https://learn.microsoft.com/en-us/azure/firewall/policy-overview
- https://learn.microsoft.com/en-us/azure/firewall-manager/overview
- https://learn.microsoft.com/en-us/azure/firewall-manager/secure-cloud-network

### 5.2.5 — Configure Azure Firewall rules
Research note: Treat this as a configure Azure Firewall rules design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Use the dedicated AzureFirewallSubnet and plan routes so traffic actually traverses the firewall.
Sources:
- https://learn.microsoft.com/en-us/azure/firewall/overview
- https://learn.microsoft.com/en-us/azure/firewall/policy-overview
- https://learn.microsoft.com/en-us/azure/firewall-manager/overview
- https://learn.microsoft.com/en-us/azure/firewall-manager/secure-cloud-network

### 5.2.6 — Create and implement Azure Firewall Manager policies
Research note: Treat this as a create and implement Azure Firewall Manager policies design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Secure Virtual Hub deployment uses Virtual WAN routing integration; don't assume a classic hub VNet route table is the same configuration.
Sources:
- https://learn.microsoft.com/en-us/azure/firewall/overview
- https://learn.microsoft.com/en-us/azure/firewall/policy-overview
- https://learn.microsoft.com/en-us/azure/firewall-manager/overview
- https://learn.microsoft.com/en-us/azure/firewall-manager/secure-cloud-network

### 5.2.7 — Create a secure hub by deploying Azure Firewall inside an Azure Virtual WAN hub
Research note: Treat this as a create a secure hub by deploying Azure Firewall inside an Azure Virtual WAN hub design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Standard adds threat intelligence and L3–L7 filtering; Premium adds advanced capabilities such as IDPS and TLS inspection, subject to scenario requirements.
Sources:
- https://learn.microsoft.com/en-us/azure/firewall/overview
- https://learn.microsoft.com/en-us/azure/firewall/policy-overview
- https://learn.microsoft.com/en-us/azure/firewall-manager/overview
- https://learn.microsoft.com/en-us/azure/firewall-manager/secure-cloud-network
## 5.3 — Design and implement a Web Application Firewall (WAF) deployment

Research summary: WAF inspects HTTP(S) requests for common web attacks, complementing rather than replacing network-layer controls. Azure WAF policies attach to supported application delivery services and define managed/custom rules and enforcement behavior. Detection mode logs matches without blocking; prevention mode blocks requests that match configured blocking rules. Choose the WAF platform based on delivery topology: global edge filtering with Front Door or regional application gateway protection. Tune exclusions and custom rules carefully using logs; associate the policy with the intended frontend, listener, route, or endpoint scope.

Sources:
- https://learn.microsoft.com/en-us/azure/web-application-firewall/overview
- https://learn.microsoft.com/en-us/azure/web-application-firewall/afds/afds-overview
- https://learn.microsoft.com/en-us/azure/web-application-firewall/ag/ag-overview

### 5.3.1 — Map requirements to features and capabilities of WAF
Research note: Treat this as a map requirements to features and capabilities of WAF design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Detection mode logs matches without blocking; prevention mode blocks requests that match configured blocking rules.
Sources:
- https://learn.microsoft.com/en-us/azure/web-application-firewall/overview
- https://learn.microsoft.com/en-us/azure/web-application-firewall/afds/afds-overview
- https://learn.microsoft.com/en-us/azure/web-application-firewall/ag/ag-overview

### 5.3.2 — Design a WAF deployment
Research note: Treat this as a design a WAF deployment design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Choose the WAF platform based on delivery topology: global edge filtering with Front Door or regional application gateway protection.
Sources:
- https://learn.microsoft.com/en-us/azure/web-application-firewall/overview
- https://learn.microsoft.com/en-us/azure/web-application-firewall/afds/afds-overview
- https://learn.microsoft.com/en-us/azure/web-application-firewall/ag/ag-overview

### 5.3.3 — Configure detection or prevention mode
Research note: Treat this as a configure detection or prevention mode design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Tune exclusions and custom rules carefully using logs; associate the policy with the intended frontend, listener, route, or endpoint scope.
Sources:
- https://learn.microsoft.com/en-us/azure/web-application-firewall/overview
- https://learn.microsoft.com/en-us/azure/web-application-firewall/afds/afds-overview
- https://learn.microsoft.com/en-us/azure/web-application-firewall/ag/ag-overview

### 5.3.4 — Configure rule sets for WAF on Azure Front Door
Research note: Treat this as a configure rule sets for WAF on Azure Front Door design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Detection mode logs matches without blocking; prevention mode blocks requests that match configured blocking rules.
Sources:
- https://learn.microsoft.com/en-us/azure/web-application-firewall/overview
- https://learn.microsoft.com/en-us/azure/web-application-firewall/afds/afds-overview
- https://learn.microsoft.com/en-us/azure/web-application-firewall/ag/ag-overview

### 5.3.5 — Configure rule sets for WAF on Application Gateway
Research note: Treat this as a configure rule sets for WAF on Application Gateway design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Choose the WAF platform based on delivery topology: global edge filtering with Front Door or regional application gateway protection.
Sources:
- https://learn.microsoft.com/en-us/azure/web-application-firewall/overview
- https://learn.microsoft.com/en-us/azure/web-application-firewall/afds/afds-overview
- https://learn.microsoft.com/en-us/azure/web-application-firewall/ag/ag-overview

### 5.3.6 — Implement a WAF policy
Research note: Treat this as a implement a WAF policy design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Tune exclusions and custom rules carefully using logs; associate the policy with the intended frontend, listener, route, or endpoint scope.
Sources:
- https://learn.microsoft.com/en-us/azure/web-application-firewall/overview
- https://learn.microsoft.com/en-us/azure/web-application-firewall/afds/afds-overview
- https://learn.microsoft.com/en-us/azure/web-application-firewall/ag/ag-overview

### 5.3.7 — Associate a WAF policy
Research note: Treat this as a associate a WAF policy design decision: validate the workload requirement, choose the Azure network control that satisfies it, and verify its scope and dependencies. Detection mode logs matches without blocking; prevention mode blocks requests that match configured blocking rules.
Sources:
- https://learn.microsoft.com/en-us/azure/web-application-firewall/overview
- https://learn.microsoft.com/en-us/azure/web-application-firewall/afds/afds-overview
- https://learn.microsoft.com/en-us/azure/web-application-firewall/ag/ag-overview
