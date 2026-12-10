# Domain 4 research — INCOMPLETE

Only the objectives below have been researched; all other blueprint objectives remain outstanding.

## 4.1.3 Configure DNS forwarding and conditional forwarding

A DNS server can send unresolved names to general forwarders or send a selected namespace to designated servers through a conditional forwarder.

- A conditional forwarder targets a specified DNS namespace; a server-level forwarder handles otherwise unresolved queries.
- A server cannot host a primary, secondary, or stub zone and a conditional forwarder with the same DNS name.
- A terminal negative response such as NXDOMAIN does not normally cause a fallback; a timeout may permit another path if recursion settings and the time budget allow it.

Sources:
- https://learn.microsoft.com/en-us/windows-server/networking/dns/forwarding


## 4.2.1 Implement and configure the Dynamic Host Configuration Protocol (DHCP) server role

A DHCP server supplies IP configuration to clients from an active scope.

- Install the DHCP Server role and authorize the server in AD DS when deploying in a domain.
- An unauthorized domain DHCP server does not lease addresses; configure appropriate gateway and DNS options for clients.

Sources:
- https://learn.microsoft.com/en-us/windows-server/networking/technologies/dhcp/quickstart-install-configure-dhcp-server

## 4.2.2 Troubleshoot IP addressing in hybrid environments

Hybrid connectivity diagnosis separates address configuration from filtering, routing, and the destination service.

- On an Azure VM, inspect effective network security rules and routes as well as the guest network configuration.
- A subnet-level allow does not override a deny at the NIC level; traffic must pass both applicable NSGs.

Sources:
- https://learn.microsoft.com/en-us/troubleshoot/azure/virtual-network/virtual-network-troubleshoot-connectivity-problem-between-vms

## 4.2.3 Create and manage DHCP scopes

A DHCP scope groups addresses and settings for clients on a subnet.

- A scope includes an address range, subnet mask, lease duration, and optional settings such as DNS and gateway.
- Exclusion ranges prevent the server from leasing specified addresses within the scope.

Sources:
- https://learn.microsoft.com/en-us/windows-server/networking/technologies/dhcp/dhcp-scopes

## 4.2.4 Create IP reservations

A reservation associates a DHCP client identifier with an address so that the server leases the intended address to that client.

- An IPv4 reservation can use the NIC MAC address as its client identifier.
- The device still uses DHCP; a reservation is different from manually setting a static address on the device.

Sources:
- https://learn.microsoft.com/en-us/windows-server/networking/technologies/dhcp/quickstart-install-configure-dhcp-server

## 4.2.5 Implement high availability for DHCP

Windows DHCP failover shares DHCPv4 scope information and leases between two partner servers.

- Load balance lets both partners serve clients; hot standby keeps one as the active server and the other as standby.
- DHCP failover supports IPv4 scopes, not IPv6 scopes, and changed scope settings must be manually replicated to the partner.

Sources:
- https://learn.microsoft.com/en-us/windows-server/networking/technologies/dhcp/dhcp-failover

## 4.1.1 Integrate domain name system (DNS) with AD DS

AD-integrated DNS zones store zone data in Active Directory and use AD replication to distribute it.

- Domain controllers hosting an AD-integrated primary zone can process updates to that zone.
- AD-integrated zones support secure dynamic updates and access control on zone data.
- The replication scope can be domain-wide, forest-wide, or a specific application partition.

Sources:
- https://learn.microsoft.com/en-us/windows-server/networking/dns/zone-types

## 4.1.2 Create and manage DNS zones and records

DNS zones hold records for a portion of the DNS namespace and enable authoritative answers.

- A primary zone is writable; a secondary zone is a read-only copy populated by zone transfer.
- A stub zone stores records needed to identify authoritative name servers rather than all zone data.
- A reverse lookup zone supports lookups that start with an IP address and return a name.

Sources:
- https://learn.microsoft.com/en-us/windows-server/networking/dns/zone-types

## 4.1.4 Configure DNS name resolution in a hybrid environment

Hybrid DNS requires query paths between on-premises DNS infrastructure and Azure DNS namespaces.

- An Azure DNS Private Resolver inbound endpoint can receive forwarded queries from on-premises networks over suitable connectivity.
- Outbound endpoints and forwarding rulesets can forward matching Azure-originated DNS queries to specified on-premises DNS servers.
- Configure conditional forwarding for the intended namespaces and verify reachability in both directions.

Sources:
- https://learn.microsoft.com/en-us/azure/dns/private-resolver-hybrid-dns

## 4.1.5 Implement DNS policies

Windows DNS policies use criteria to select how the DNS server responds to queries.

- Client subnet objects identify source networks for policy matching.
- A zone can contain multiple zone scopes with different record sets or answers for the same name.
- Recursion scopes specify recursion behavior and forwarders and can be selected by recursion policies.

Sources:
- https://learn.microsoft.com/en-us/windows-server/networking/dns/deploy/dns-policies-overview

## 4.1.6 Implement DNS security extensions (DNSSEC)

DNSSEC signs zone data so validating resolvers can authenticate DNS responses and detect tampering.

- Zone signing produces DNSSEC records containing signatures and key information.
- A DNSSEC-aware validating resolver needs an appropriate trust anchor to validate a signed zone.
- The DNSSEC OK (DO) query bit requests DNSSEC data; the authenticated data (AD) response bit indicates successful validation when set.

Sources:
- https://learn.microsoft.com/en-us/windows-server/networking/dns/validate-dnssec-responses
