# AZ-305 Domain 4 research pack

## Design infrastructure solutions — 30–35%

**Blueprint:** https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-305 (Skills measured as of April 17, 2026).

This objective-mapped pack was prepared using Microsoft Learn MCP search for each product/architecture area and Microsoft Learn MCP fetch for high-value reference pages. Notes are concise paraphrases; citations are the public Learn URLs retrieved and used for the corresponding objective. The official blueprint was fetched directly from Microsoft Learn. No commercial courseware, exam dumps, or third-party study material was used.

## 4.1 Design compute solutions

### 4.1.1 Specify components of a compute solution based on workload requirements (`obj-4-1-1`)

- **Research note:** A solution review must choose compute hosting, scaling, storage, networking, and operations boundaries. Map runtime, control, scale, availability, and operational requirements to an Azure compute service and its dependencies.
- **Objective facts:** The hosting decision depends on workload behavior and operational ownership. Compute selection is not only a VM-size decision; network, identity, persistence, and recovery are part of the design.

**Sources:**
- [Choose an Azure compute service](https://learn.microsoft.com/azure/architecture/guide/technology-choices/compute-decision-tree)
- [What is Azure Virtual Machines?](https://learn.microsoft.com/azure/virtual-machines/overview)

### 4.1.2 Recommend a virtual machine-based solution (`obj-4-1-2`)

- **Research note:** A legacy workload requires a custom operating system, installed software, and administrative control. Use Azure Virtual Machines when OS-level control or compatibility requires IaaS, and design VM size, disks, network, and availability together.
- **Objective facts:** VMs provide control over the guest operating system and installed software. VMs transfer patching, configuration, and much of the runtime management to the customer.

**Sources:**
- [What is Azure Virtual Machines?](https://learn.microsoft.com/azure/virtual-machines/overview)
- [Choose an Azure compute service](https://learn.microsoft.com/azure/architecture/guide/technology-choices/compute-decision-tree)

### 4.1.3 Recommend a container-based solution (`obj-4-1-3`)

- **Research note:** A service consists of containerized components that require orchestration, scaling, and controlled rollout. Choose AKS when Kubernetes control and orchestration are required; consider a managed container platform when cluster administration is unnecessary.
- **Objective facts:** AKS is a managed Kubernetes service that reduces cluster control-plane operations. Containerization does not remove the need to design persistent data, identity, ingress, and observability.

**Sources:**
- [What is Azure Kubernetes Service (AKS)?](https://learn.microsoft.com/azure/aks/what-is-aks)
- [Choose an Azure compute service](https://learn.microsoft.com/azure/architecture/guide/technology-choices/compute-decision-tree)

### 4.1.4 Recommend a serverless-based solution (`obj-4-1-4`)

- **Research note:** Irregular event-driven tasks should scale automatically without managing servers. Use Azure Functions for trigger-based code when its execution model, hosting plan, duration, and networking fit.
- **Objective facts:** Functions connects code to services through triggers and bindings. Select the hosting plan based on scaling, warm-instance, networking, and cost needs.

**Sources:**
- [What is Azure Functions?](https://learn.microsoft.com/azure/azure-functions/functions-overview)
- [Choose an Azure compute service](https://learn.microsoft.com/azure/architecture/guide/technology-choices/compute-decision-tree)

### 4.1.5 Recommend a compute solution for batch processing (`obj-4-1-5`)

- **Research note:** A large set of independent jobs must run in parallel with queue-based scheduling and worker-pool control. Use Azure Batch for managed pools of compute nodes and scheduled or queued batch jobs.
- **Objective facts:** Batch is designed to execute large-scale parallel and high-performance computing jobs. For event-triggered short functions, Functions may fit better; Batch targets coordinated compute pools and jobs.

**Sources:**
- [Azure Batch documentation](https://learn.microsoft.com/azure/batch/)
- [Choose an Azure compute service](https://learn.microsoft.com/azure/architecture/guide/technology-choices/compute-decision-tree)

## 4.2 Design an application architecture

### 4.2.1 Recommend a messaging architecture (`obj-4-2-1`)

- **Research note:** Producers and consumers must be decoupled, buffer spikes, and reliably process commands. Use Azure Service Bus queues or topics when durable enterprise messaging, competing consumers, sessions, or dead-letter handling are needed.
- **Objective facts:** Queues support point-to-point competing consumers; topics and subscriptions support publish-subscribe. Event Grid is for event distribution, not a substitute for durable command queues.

**Sources:**
- [What is Azure Service Bus?](https://learn.microsoft.com/azure/service-bus-messaging/service-bus-messaging-overview)
- [What is Azure Event Grid?](https://learn.microsoft.com/azure/event-grid/overview)

### 4.2.2 Recommend an event-driven architecture (`obj-4-2-2`)

- **Research note:** Services need to react to resource or business state changes without tight coupling. Use Azure Event Grid for event routing and subscriptions, with Functions or other handlers for processing.
- **Objective facts:** Event Grid provides push and pull delivery options for HTTP events. Use a message broker such as Service Bus when consumers need durable command processing or ordered sessions.

**Sources:**
- [What is Azure Event Grid?](https://learn.microsoft.com/azure/event-grid/overview)
- [What is Azure Service Bus?](https://learn.microsoft.com/azure/service-bus-messaging/service-bus-messaging-overview)

### 4.2.3 Recommend a solution for API integration (`obj-4-2-3`)

- **Research note:** An organization needs a governed front door for APIs with authentication, quotas, routing, and developer onboarding. Use Azure API Management to publish, secure, transform, route, and observe APIs.
- **Objective facts:** The gateway handles runtime requests; the management plane configures APIs and policies. API Management governs API traffic and lifecycle; it is not the application backend itself.

**Sources:**
- [What is Azure API Management?](https://learn.microsoft.com/azure/api-management/api-management-key-concepts)
- [About Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/overview)

### 4.2.4 Recommend a caching solution for applications (`obj-4-2-4`)

- **Research note:** A read-heavy application repeatedly requests the same low-change data and needs lower latency. Introduce a cache near the application and define expiration, invalidation, and fallback behavior; use a managed Redis-compatible cache when appropriate.
- **Objective facts:** Caching reduces repeated backend work and latency for reusable data. Cache is an optimization, not the authoritative source of data; plan for stale or missing entries.

**Sources:**
- [Caching guidance](https://learn.microsoft.com/azure/architecture/best-practices/caching)
- [What is Azure API Management?](https://learn.microsoft.com/azure/api-management/api-management-key-concepts)

### 4.2.5 Recommend an application configuration management solution (`obj-4-2-5`)

- **Research note:** Many service instances need consistent, centrally managed feature flags and settings without redeployment. Use Azure App Configuration for centrally managed settings and feature flags, with Key Vault references for secrets.
- **Objective facts:** App Configuration separates application settings from application code. Store secrets in Key Vault rather than treating a configuration store as a secret vault.

**Sources:**
- [Azure App Configuration overview](https://learn.microsoft.com/azure/azure-app-configuration/overview)
- [About Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/overview)

### 4.2.6 Recommend an automated deployment solution for applications (`obj-4-2-6`)

- **Research note:** Application releases need repeatable promotion, approvals, and safe rollback across environments. Use a CI/CD pipeline with versioned artifacts, environment-specific configuration, and deployment slots or progressive rollout where supported.
- **Objective facts:** Deployment slots support staged validation and controlled swaps for App Service. Infrastructure provisioning and application release are related but distinct automation concerns.

**Sources:**
- [Azure App Service deployment best practices](https://learn.microsoft.com/azure/app-service/deploy-best-practices)
- [Azure App Configuration overview](https://learn.microsoft.com/azure/azure-app-configuration/overview)

## 4.3 Design migrations

### 4.3.1 Evaluate a migration solution that leverages the Microsoft Cloud Adoption Framework for Azure (`obj-4-3-1`)

- **Research note:** A portfolio migration needs business alignment, governance, landing zones, and repeatable waves. Use CAF methodology to plan, prepare the landing zone, assess workloads, migrate, and govern the estate.
- **Objective facts:** CAF covers strategy, plan, ready, adopt, govern, and manage disciplines. A migration tool alone does not establish a governed target environment.

**Sources:**
- [Cloud Adoption Framework migration guidance](https://learn.microsoft.com/azure/cloud-adoption-framework/migrate/)
- [What is Azure Migrate?](https://learn.microsoft.com/azure/migrate/migrate-services-overview)

### 4.3.2 Evaluate on-premises servers, data, and applications for migration (`obj-4-3-2`)

- **Research note:** The migration team lacks a validated inventory, dependency map, sizing baseline, and readiness view. Use Azure Migrate discovery and assessment, then validate compatibility, dependencies, performance, and target sizing.
- **Objective facts:** Assessment is a point-in-time view; performance history can inform sizing. An assessment is not itself a migration or proof that application owners have approved cutover.

**Sources:**
- [What is Azure Migrate?](https://learn.microsoft.com/azure/migrate/migrate-services-overview)
- [Build migration plan with Azure Migrate](https://learn.microsoft.com/azure/migrate/concepts-migration-planning)

### 4.3.3 Recommend a solution for migrating workloads to infrastructure as a service (IaaS) and platform as a service (PaaS) (`obj-4-3-3`)

- **Research note:** Some workloads require operating-system control while others can move to a managed platform. Use a rehost path for compatible server workloads and select PaaS modernization when app changes and managed-service fit justify it.
- **Objective facts:** IaaS preserves more customer control and operational responsibility. Do not force a PaaS target when compatibility, control, or support requirements rule it out.

**Sources:**
- [Cloud Adoption Framework migration guidance](https://learn.microsoft.com/azure/cloud-adoption-framework/migrate/)
- [What is Azure Migrate?](https://learn.microsoft.com/azure/migrate/migrate-services-overview)

### 4.3.4 Recommend a solution for migrating databases (`obj-4-3-4`)

- **Research note:** A database migration must preserve compatibility and meet an approved downtime window. Assess source-target compatibility, then select an Azure Database Migration Service or supported native migration path for online/offline needs.
- **Objective facts:** Azure Migrate can assess estate readiness; DMS supports guided database migration scenarios. Database migration method depends on engine, target, data size, change rate, and cutover tolerance.

**Sources:**
- [Azure Database Migration Service overview](https://learn.microsoft.com/azure/dms/dms-overview)
- [Build migration plan with Azure Migrate](https://learn.microsoft.com/azure/migrate/concepts-migration-planning)

### 4.3.5 Recommend a solution for migrating unstructured data (`obj-4-3-5`)

- **Research note:** A large file estate has limited bandwidth and must move with integrity checks and minimal interruption. Choose online transfer tools such as AzCopy or Storage Mover for suitable cases, or Data Box for offline bulk transfer.
- **Objective facts:** AzCopy supports scripted transfer; Data Box addresses large transfers when network upload is impractical. Choose based on volume, bandwidth, sync needs, metadata, and cutover plan.

**Sources:**
- [Migrating your data to Azure - overview](https://learn.microsoft.com/azure/storage/common/storage-migration-overview)
- [Introduction to Azure Blob Storage](https://learn.microsoft.com/azure/storage/blobs/storage-blobs-introduction)

## 4.4 Design network solutions

### 4.4.1 Recommend a connectivity solution that connects Azure resources to the internet (`obj-4-4-1`)

- **Research note:** A public web application needs global ingress, acceleration, and protection at the edge. Use Azure Front Door for global HTTP(S) entry and routing; choose an appropriate public egress design for outbound traffic.
- **Objective facts:** Front Door routes internet-facing web traffic across global edge locations. Inbound global web routing and outbound source NAT are separate network requirements.

**Sources:**
- [What is Azure Front Door?](https://learn.microsoft.com/azure/frontdoor/front-door-overview)
- [What is Azure Virtual Network?](https://learn.microsoft.com/azure/virtual-network/virtual-networks-overview)

### 4.4.2 Recommend a connectivity solution that connects Azure resources to on-premises networks (`obj-4-4-2`)

- **Research note:** A datacenter needs private, predictable connectivity to Azure VNets with an agreed bandwidth and resilience target. Use ExpressRoute for private provider connectivity or VPN Gateway for encrypted tunnels over the internet, based on requirements.
- **Objective facts:** ExpressRoute traffic does not traverse the public internet; VPN uses encrypted tunnels over the internet. Neither option automatically provides a complete resilient design without redundant circuits or gateways.

**Sources:**
- [What is Azure ExpressRoute?](https://learn.microsoft.com/azure/expressroute/expressroute-introduction)
- [About VPN Gateway](https://learn.microsoft.com/azure/vpn-gateway/vpn-gateway-about-vpngateways)

### 4.4.3 Recommend a solution to optimize network performance (`obj-4-4-3`)

- **Research note:** A globally distributed application has latency-sensitive users and chatty regional dependencies. Use network measurement, right-sized routing, peering/placement, caching, and an edge delivery service where traffic patterns justify them.
- **Objective facts:** Azure Network Watcher provides network diagnostics and connectivity/performance tools. Measure the end-to-end path before changing topology; bandwidth and latency are distinct.

**Sources:**
- [What is Azure Network Watcher?](https://learn.microsoft.com/azure/network-watcher/network-watcher-overview)
- [What is Azure Front Door?](https://learn.microsoft.com/azure/frontdoor/front-door-overview)

### 4.4.4 Recommend a solution to optimize network security (`obj-4-4-4`)

- **Research note:** Private application tiers must limit exposure and enforce centralized inspection of allowed flows. Use network segmentation, NSGs, private endpoints, and Azure Firewall or a WAF at the appropriate layer.
- **Objective facts:** NSGs filter traffic at network interfaces/subnets; Azure Firewall provides centralized network filtering. A WAF addresses web-layer threats; it does not replace network-layer segmentation.

**Sources:**
- [What is Azure Firewall?](https://learn.microsoft.com/azure/firewall/overview)
- [What is Azure Virtual Network?](https://learn.microsoft.com/azure/virtual-network/virtual-networks-overview)

### 4.4.5 Recommend a load-balancing and routing solution (`obj-4-4-5`)

- **Research note:** An application needs either global HTTP routing, regional layer-7 routing, or transport-layer distribution. Select Front Door for global web entry, Application Gateway for regional HTTP(S) routing/WAF, or Load Balancer for layer-4 traffic.
- **Objective facts:** Front Door, Application Gateway, and Load Balancer serve different layers and scopes. Traffic Manager is DNS-based routing; it does not proxy each request like Front Door.

**Sources:**
- [What is Azure Front Door?](https://learn.microsoft.com/azure/frontdoor/front-door-overview)
- [What is Azure Application Gateway?](https://learn.microsoft.com/azure/application-gateway/overview)
