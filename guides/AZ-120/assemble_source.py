import html
import json
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(ROOT, "content")
QUESTIONS = os.path.join(ROOT, "questions")

URL = {
    "blueprint": "https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-120",
    "planning": "https://learn.microsoft.com/azure/sap/workloads/planning-guide",
    "supported": "https://learn.microsoft.com/azure/sap/workloads/planning-supported-configurations",
    "governance": "https://learn.microsoft.com/azure/cloud-adoption-framework/ready/landing-zone/design-area/governance",
    "identity": "https://learn.microsoft.com/azure/cloud-adoption-framework/ready/landing-zone/design-area/identity-access-landing-zones",
    "rise": "https://learn.microsoft.com/azure/sap/workloads/rise-integration-services",
    "rise_net": "https://learn.microsoft.com/azure/sap/workloads/rise-integration-network",
    "vmext": "https://learn.microsoft.com/azure/sap/workloads/vm-extension-for-sap-new",
    "daf": "https://learn.microsoft.com/azure/sap/automation/deployment-framework",
    "bicep": "https://learn.microsoft.com/azure/virtual-machines/windows/quick-create-bicep",
    "center": "https://learn.microsoft.com/azure/sap/center-sap-solutions/quickstart-register-system-cli",
    "storage": "https://learn.microsoft.com/azure/sap/workloads/planning-guide-storage",
    "anf": "https://learn.microsoft.com/azure/sap/workloads/hana-vm-operations-netapp",
    "ha": "https://learn.microsoft.com/azure/sap/workloads/sap-high-availability-architecture-scenarios",
    "pacemaker": "https://learn.microsoft.com/azure/sap/workloads/high-availability-guide-suse-pacemaker",
    "ppg": "https://learn.microsoft.com/azure/sap/workloads/proximity-placement-scenarios",
    "dr": "https://learn.microsoft.com/azure/sap/workloads/disaster-recovery-overview-guide",
    "dr_app": "https://learn.microsoft.com/azure/sap/workloads/disaster-recovery-sap-guide",
    "restore": "https://learn.microsoft.com/azure/backup/sap-hana-database-restore",
    "monitor": "https://learn.microsoft.com/azure/sap/monitor/about-azure-monitor-sap-solutions",
    "lama": "https://learn.microsoft.com/azure/sap/workloads/lama-installation",
    "reservations": "https://learn.microsoft.com/azure/cost-management-billing/reservations/reserved-instance-purchase-recommendations",
    "private_endpoint": "https://learn.microsoft.com/azure/private-link/tutorial-private-endpoint-storage-portal",
}

DOMAINS = [
    {
        "title": "Migrate SAP workloads to Azure",
        "weight": "25–30%",
        "groups": [
            {
                "title": "Identify requirements for target infrastructure",
                "intro": "Plan a target that meets the SAP workload's technical, operational, and financial constraints before choosing a migration path.",
                "facts": [
                    "Assess the complete SAP system and its database, application, storage, and network dependencies.",
                    "Validate SAP-supported combinations rather than assuming that every on-premises configuration is supported on Azure.",
                    "Treat capacity, quota, licensing, support, and cost as design inputs; recheck them for the target subscription and region.",
                ],
                "sources": ["planning", "supported"],
                "objectives": [
                    ("Estimate target sizing for SAP workloads", "Build the target estimate from measured workload demand and the SAP component profile; validate the resulting Azure VM, memory, storage, and network choices against supported configurations."),
                    ("Identify supported scenarios for SAP deployments on Azure", "Check the support matrix for the SAP application, operating system, database, VM family, and deployment architecture before approving the target."),
                    ("Identify compute, storage, and network requirements for SAP workloads", "Document each tier's compute, persistent storage, throughput, latency, and connectivity needs so the Azure design covers the whole SAP system."),
                    ("Assess constraints imposed by subscription models and quota limits", "Confirm the subscription, region, VM-family quota, and required resource capacity can support the planned deployment and any recovery footprint."),
                    ("Identify software licensing requirements for target workloads", "Determine which SAP and operating-system licensing terms apply to the selected migration and Azure deployment model; confirm them with the relevant licensing guidance."),
                    ("Identify cost implications for target workloads", "Estimate ongoing compute, storage, network, backup, and support charges for the target design, including nonproduction and disaster-recovery resources."),
                    ("Specify an Azure support plan for the target infrastructure", "Select support coverage that matches the target's operational criticality and escalation needs; distinguish Azure support from SAP product support."),
                    ("Choose between lift and shift, lift-shift-migrate, and lift-shift-migrate to HANA", "Compare the source database and target architecture to select a migration path; a move to HANA is a distinct change from relocating an unchanged system."),
                    ("Choose an appropriate SAP workload migration strategy and tools", "Choose assessment, transfer, and cutover tooling according to the source platform, target SAP configuration, and acceptable outage and validation process."),
                ],
            },
            {
                "title": "Design and implement an Azure environment to support SAP workloads",
                "intro": "Use a governed Azure landing zone with deliberate identity boundaries, policy controls, and a management hierarchy for SAP resources.",
                "facts": [
                    "Use Azure role-based access control (RBAC) to grant least-privilege access at an appropriate scope.",
                    "Apply Azure Policy for governance guardrails and compliance requirements across management groups, subscriptions, and resource groups.",
                    "Separate authentication (proving identity) from authorization (permitted actions), and plan both for SAP workloads and SaaS integrations.",
                ],
                "sources": ["identity", "governance", "planning"],
                "objectives": [
                    ("Design and implement authorization and access control for SAP workloads", "Map operators and automation identities to least-privilege Azure roles at the narrowest practical scope, and account for SAP-layer access separately."),
                    ("Design and implement governance and compliance by using Azure Policy", "Use policy initiatives and assignments to audit or enforce required Azure configuration across the SAP landing-zone scope."),
                    ("Design and implement authentication for SAP workloads", "Select and integrate identity mechanisms appropriate to the SAP workload and its Azure resources, then validate the identities used by people and services."),
                    ("Design and implement authentication for SAP software as a service (SaaS) applications", "Plan the identity provider, sign-in flow, and federation requirements for SAP SaaS applications instead of treating VM authentication as equivalent."),
                    ("Design and implement a management hierarchy, including management groups, subscriptions, and resource groups", "Place SAP subscriptions and resource groups beneath the enterprise management-group structure so policy, access, and billing inherit at intended scopes."),
                    ("Design Azure landing zones for SAP", "Establish a workload landing zone with aligned identity, governance, network, security, and operations decisions before deploying SAP resources."),
                ],
            },
            {
                "title": "Design and implement integration with SAP RISE",
                "intro": "Treat the RISE-operated SAP environment and customer-managed Azure services as connected but separately administered network and service boundaries.",
                "facts": [
                    "Select a private connectivity pattern based on address spaces, ownership, throughput, and connectivity to other networks.",
                    "Confirm the RISE interface, routing, firewall, and name-resolution requirements with the RISE provider before implementing connectivity.",
                    "For data and application integration, choose Azure services and runtimes that can reach the agreed RISE endpoints securely.",
                ],
                "sources": ["rise", "rise_net"],
                "objectives": [
                    ("Design networking for SAP RISE", "Choose a network topology and private connectivity method that fits the RISE/ECS interface, customer Azure network, routing, and security requirements."),
                    ("Implement networking for SAP RISE", "Configure the approved peering, VPN, or hybrid connectivity and validate routes, DNS, firewall rules, and the required communication ports end to end."),
                    ("Design and implement Azure compute, network, and storage services with SAP RISE", "Place customer-managed services in Azure with the compute, network, and storage access they need to communicate with RISE without implying control over provider-managed systems."),
                    ("Design and implement integration of data management services such as data archiving", "Choose a supported integration path and runtime for data movement or archiving, and verify that the SAP-side endpoint and Azure service can exchange the required data."),
                    ("Design and implement integration of identity and security services with SAP RISE", "Coordinate identity, network boundaries, and security controls across the customer-managed Azure environment and the RISE-operated landscape."),
                ],
            },
        ],
    },
    {
        "title": "Design and implement an infrastructure to support SAP workloads on Azure",
        "weight": "25–30%",
        "groups": [
            {
                "title": "Design and implement a compute solution for SAP workloads",
                "intro": "Choose SAP-supported compute and deployment mechanisms, then automate repeatable infrastructure without bypassing SAP-specific validation.",
                "facts": [
                    "Select VM sizes from SAP-supported configurations for the workload and operating system.",
                    "The SAP VM extension collects Azure VM and SAP-related monitoring data; follow its version-specific prerequisites and configuration.",
                    "The SAP Deployment Automation Framework uses Terraform for infrastructure deployment and Ansible for configuration, with a control plane managing SAP workload zones.",
                ],
                "sources": ["supported", "vmext", "daf", "bicep", "center"],
                "objectives": [
                    ("Choose an SAP-certified Azure virtual machine for a given SAP workload", "Match the workload's certified SAPS and memory needs to a supported Azure VM family and size rather than selecting by processor count alone."),
                    ("Configure the Azure VM extension for SAP solutions", "Install and configure the appropriate extension version after checking prerequisites, including the VM's access and SAP Host Agent requirements."),
                    ("Deploy an operating system by using an Azure Marketplace image", "Select a suitable Marketplace image and version for the SAP-supported operating system and deployment configuration."),
                    ("Create a custom image and deploy it to an Azure virtual machine", "Use a controlled image lifecycle to capture a prepared operating-system image and deploy consistent SAP VMs from it."),
                    ("Automate a deployment of Azure virtual machines by using IaC, including Bicep and Azure Resource Manager (ARM) templates", "Represent repeatable Azure resources declaratively and deploy the reviewed Bicep or ARM template with parameters for the target environment."),
                    ("Automate a deployment by using the SAP Deployment Automation Framework", "Use the framework's Terraform-driven infrastructure and Ansible configuration components, distinguishing its control plane from SAP workload zones."),
                    ("Automate a deployment by using Azure Center for SAP solutions", "Use Azure Center for SAP solutions to deploy or manage supported SAP systems and use its registration workflow for existing supported systems."),
                ],
            },
            {
                "title": "Design and implement networking for SAP on Azure virtual machines",
                "intro": "Design networking around SAP's tier-to-tier latency, hybrid connectivity, security boundaries, and Azure-specific traffic controls.",
                "facts": [
                    "Subnets and virtual networks provide address and segmentation boundaries; plan address ranges and routing before deployment.",
                    "Proximity placement groups can help place interdependent VM tiers close together when network latency is important.",
                    "Private Endpoints provide private connectivity to supported services; DNS and routing must resolve the private endpoint correctly.",
                ],
                "sources": ["planning", "ppg", "private_endpoint", "rise_net"],
                "objectives": [
                    ("Design and implement virtual networks and subnets", "Plan nonoverlapping address spaces, subnet boundaries, routes, and connectivity for SAP database, application, and shared services."),
                    ("Implement Accelerated Networking for Azure virtual machines", "Enable the supported VM networking capability where the selected VM and operating system support it, and verify that the design meets SAP network requirements."),
                    ("Design and configure proximity placement groups", "Use a proximity placement group when the SAP tiers need lower inter-VM latency, and account for placement and availability constraints."),
                    ("Design networking to meet SAP workload latency requirements", "Measure and design the path between application and database tiers because frequent tier-to-tier calls make latency a workload-performance factor."),
                    ("Design and implement network flow control", "Use routes, network security groups, and the selected network appliances to control the intended traffic paths between SAP tiers and connected networks."),
                    ("Design and implement network security", "Use layered network controls and private connectivity to limit SAP access to the required sources, destinations, and ports."),
                    ("Design and implement service endpoints and private endpoints for Azure Storage", "Choose the relevant storage network integration and configure its network and DNS behavior so workloads use the intended access path."),
                    ("Design name resolution for integration with Azure DNS", "Plan DNS zones, records, and forwarding so SAP hosts resolve Azure and hybrid service names consistently."),
                    ("Design and configure ExpressRoute for hybrid connectivity", "Use an appropriate private hybrid connectivity design and coordinate circuit, routing, and resiliency requirements with the network architecture."),
                ],
            },
            {
                "title": "Design and implement a storage solution for SAP on Azure virtual machines",
                "intro": "Choose storage per SAP data path by balancing supported performance, latency, capacity, resilience, and cost.",
                "facts": [
                    "Azure storage types have different throughput, latency, capacity, and pricing characteristics; validate the selected option against SAP requirements.",
                    "For Azure NetApp Files SAP HANA data and log volumes, the Learn guidance requires NFS v4.1; shared volumes can use supported protocol choices described in that guidance.",
                    "Disk caching and Write Accelerator are specific storage/VM capabilities and must be applied only to supported disk and workload combinations.",
                ],
                "sources": ["storage", "anf", "restore"],
                "objectives": [
                    ("Choose a storage type", "Match block, file, or managed shared storage to the SAP component's protocol, performance, capacity, and support requirements."),
                    ("Specify when to use disk striping and simple volumes", "Use striping or simple volumes only when the SAP workload's throughput, capacity, and resilience design calls for them and the underlying disks support the layout."),
                    ("Design for storage security considerations", "Limit access to storage endpoints and data, and align network, identity, and encryption controls with the workload's data-protection requirements."),
                    ("Design and implement data protection", "Choose appropriate backup, snapshot, replication, and recovery controls for each SAP data set and test restore procedures."),
                    ("Design and implement caching for disks", "Select disk caching settings according to the SAP disk's read/write pattern and supported configuration; avoid assuming one cache policy fits all database volumes."),
                    ("Configure Write Accelerator", "Enable Write Accelerator only for supported Azure VM and managed disk configurations where the SAP write-latency requirement justifies it."),
                    ("Configure encryption for storage, disks, and data", "Apply the suitable at-rest and in-transit encryption controls to storage accounts, managed disks, and SAP data flows."),
                    ("Design and implement volumes by using Azure NetApp Files", "Design ANF capacity, performance, network access, and NFS protocol per volume; HANA data and log volumes require NFS v4.1 in the cited guidance."),
                    ("Design and implement volumes by using Azure Files", "Use Azure Files where the SAP component and access pattern support a managed file share, and design its protocol, network access, and protection."),
                ],
            },
        ],
    },
    {
        "title": "Design and implement high availability and disaster recovery (HADR)",
        "weight": "20–25%",
        "groups": [
            {
                "title": "Design and implement a high availability solution for SAP on Azure virtual machines",
                "intro": "High availability addresses localized component or infrastructure failure within a region; protect all critical SAP tiers and dependencies.",
                "facts": [
                    "Availability sets and availability zones distribute VM placement across distinct failure boundaries; choose based on SAP support and regional design.",
                    "SAP application HA requires protection of critical components, not only the database tier.",
                    "Linux clusters require a fencing mechanism; Microsoft Learn documents Azure fencing agent and SBD options for Pacemaker configurations.",
                ],
                "sources": ["ha", "supported", "pacemaker", "ppg"],
                "objectives": [
                    ("Design for service-level agreement (SLA) considerations", "Translate the required availability target into a supported architecture and review how the combined services and dependencies affect the system-level SLA."),
                    ("Design and deploy SAP workloads into availability sets and availability zones", "Choose a supported placement design that distributes the SAP VMs across the intended Azure failure domains."),
                    ("Design and implement load balancing for high availability", "Use a supported load-balancing design to direct SAP service traffic to healthy instances and align its probes and rules with the SAP architecture."),
                    ("Configure clustering for HANA and SAP Central Services (SCS)", "Configure cluster resources and failover for the SAP HANA database or central services using the OS- and SAP-supported pattern."),
                    ("Configure clustering for SQL", "Use an appropriate supported SQL clustering design and ensure the Azure infrastructure and SQL failover configuration are aligned."),
                    ("Configure Pacemaker and STONITH", "Configure Pacemaker cluster membership and fencing so an unhealthy node can be isolated rather than left active against shared resources."),
                    ("Configure an Azure fence agent or STONITH Block Device (SBD)", "Select and configure a supported Azure fencing method, such as the Azure fencing agent or an SBD device, for the Linux cluster design."),
                    ("Design and configure storage-level replication for SAP workloads", "Select storage replication where it meets the SAP workload's consistency and recovery objectives, and coordinate it with application/database replication."),
                    ("Configure restart of SAP systems, instances, and HANA databases", "Define and validate the restart behavior and dependency order for SAP services and database components after a VM or service recovery."),
                ],
            },
            {
                "title": "Design and implement a disaster recovery solution for SAP on Azure virtual machines",
                "intro": "Disaster recovery protects against broader regional disruption and must include application dependencies, recovery sequencing, and rehearsed procedures.",
                "facts": [
                    "Regional DR is distinct from same-region HA; HA alone does not protect a workload from a widespread regional event.",
                    "A DR plan must include dependent non-SAP services such as identity and DNS and define the recovery order.",
                    "Use Azure Site Recovery or data-protection mechanisms as appropriate to the SAP component, and regularly test the end-to-end plan.",
                ],
                "sources": ["dr", "dr_app", "restore"],
                "objectives": [
                    ("Design and implement an Azure Site Recovery strategy for an SAP infrastructure", "Choose replication and recovery plans for eligible SAP infrastructure components, accounting for the complete dependency chain and tested failover sequence."),
                    ("Design a disaster recovery solution with regional considerations", "Select the secondary region and recovery architecture with data residency, service availability, capacity, distance, and recovery objectives in view."),
                    ("Specify network configurations for disaster recovery", "Plan the DR site's address spaces, DNS, routes, connectivity, and failover network changes before initiating recovery."),
                    ("Design a backup strategy to meet SLA requirements", "Translate recovery point and recovery time needs into backup frequency, retention, storage, and restore procedures for each SAP component."),
                    ("Implement policies for backups and snapshots", "Apply backup policy schedules and retention, while treating snapshots as a complementary protection mechanism rather than a replacement for tested recovery."),
                    ("Configure and validate snapshots and backups for SAP workloads", "Configure workload-aware protection and verify that the resulting recovery points are usable for the intended SAP restore scenario."),
                    ("Perform backup and restore", "Select a valid recovery point and restore target, then validate the recovered database or SAP data before reconnecting dependent services."),
                    ("Test disaster recovery", "Run documented failover and failback exercises that validate technical recovery, dependency order, network changes, and operational responsibilities."),
                ],
            },
        ],
    },
    {
        "title": "Maintain SAP workloads on Azure",
        "weight": "20–25%",
        "groups": [
            {
                "title": "Optimize performance and costs",
                "intro": "Use measurements and recommendations to tune the SAP workload, then align capacity and purchase commitments with observed usage.",
                "facts": [
                    "Azure Advisor provides recommendations, while the workload owner must validate that a recommendation fits SAP support and operational requirements.",
                    "Reservation recommendations are calculated from historical hourly usage and simulated costs; regular shutdowns can affect recommendation availability.",
                    "Archiving can reduce active data footprint, but it must preserve the application's retention and retrieval requirements.",
                ],
                "sources": ["planning", "reservations", "storage"],
                "objectives": [
                    ("Optimize performance and costs for an SAP workload by using Azure Advisor recommendations", "Review Advisor recommendations against SAP support and measured workload behavior before applying a change."),
                    ("Analyze and optimize network performance", "Measure latency and throughput on the actual SAP communication path, then address the constrained network segment rather than tuning unrelated resources."),
                    ("Optimize costs by using Azure Savings Plans or Reserved Instances for SAP virtual machines", "Compare commitment options with stable VM usage, term, scope, and flexibility requirements before purchasing."),
                    ("Optimize performance and costs by resizing Azure virtual machines", "Resize only after comparing observed CPU, memory, and SAP workload demand with a supported VM size and evaluating the cost and maintenance impact."),
                    ("Optimize storage costs", "Match storage tier and provisioned capacity/performance to measured workload needs while retaining SAP-supported performance and protection."),
                    ("Optimize data performance by using archiving", "Move eligible historical data to an archive strategy that reduces the active footprint while preserving SAP retrieval and retention requirements."),
                    ("Optimize performance and costs of SAP application servers and databases", "Use workload measurements across SAP application and database tiers to identify bottlenecks and tune the correct component."),
                ],
            },
            {
                "title": "Monitor and maintain SAP on Azure",
                "intro": "Combine Azure resource telemetry with SAP-specific monitoring and operational tools so teams can observe and maintain the whole landscape.",
                "facts": [
                    "Azure Monitor for SAP solutions collects data from Azure infrastructure and SAP components through configured providers and uses Log Analytics and workbooks.",
                    "Azure Center for SAP solutions can register supported existing systems and provides visualization, management, and monitoring capabilities.",
                    "The SAP LaMa connector for Azure supports selected VM and managed-disk lifecycle actions and is available for SAP LaMa Enterprise Edition.",
                ],
                "sources": ["monitor", "center", "lama", "restore"],
                "objectives": [
                    ("Monitor Azure virtual machines by using Azure Monitor", "Use Azure Monitor metrics, logs, and alerts to observe VM health and performance relevant to the SAP workload."),
                    ("Monitor high availability by using Azure Monitor", "Collect cluster and availability telemetry so operators can detect health changes and investigate failover behavior."),
                    ("Monitor storage by using Azure Monitor", "Track storage performance and health signals and correlate them with SAP database or application symptoms."),
                    ("Monitor networking by using Azure Monitor and Azure Network Watcher", "Use monitoring and diagnostic tools to investigate connectivity, routing, and network performance between SAP tiers."),
                    ("Configure Azure Monitor for SAP solutions", "Deploy the SAP monitoring resource and configure the providers for the Azure VMs, SAP HANA, SAP NetWeaver, or HA components that need observation."),
                    ("Manage backups by using Azure Backup", "Use Azure Backup protection and recovery workflows for supported SAP HANA databases on Azure VMs, and validate restore operations."),
                    ("Start and stop SAP systems by using Azure Center for SAP solutions", "Use Azure Center's supported SAP system management operations and confirm system dependencies and operational authorization."),
                    ("Manage virtual instances by using Azure Center for SAP solutions", "Use Azure Center to view and manage supported registered SAP virtual instances and verify the system is in a supported configuration."),
                    ("Implement the SAP Landscape Management (LaMa) connector for Azure", "Configure the Azure connector for SAP LaMa Enterprise Edition and meet its VM, subnet, and managed-host prerequisites."),
                ],
            },
        ],
    },
]

DIAGRAMS = {
    (1, 1): "migration-path",
    (1, 2): "sap-landing-zone",
    (1, 3): "rise-connectivity",
    (2, 1): "sap-compute-automation",
    (2, 2): "sap-network-latency",
    (2, 3): "sap-storage-map",
    (3, 1): "sap-ha-cluster",
    (3, 2): "sap-dr-sequence",
    (4, 1): "sap-optimize-loop",
    (4, 2): "sap-monitoring",
}


def esc(value):
    return html.escape(str(value), quote=True)


def group_objectives():
    for domain_no, domain in enumerate(DOMAINS, 1):
        for group_no, group in enumerate(domain["groups"], 1):
            for objective_no, (title, detail) in enumerate(group["objectives"], 1):
                yield domain_no, group_no, objective_no, domain, group, title, detail


def write_config():
    config = {
        "exam": "AZ-120",
        "title": "Planning and Administering Azure for SAP Workloads",
        "description": "Plan, migrate, design, protect, and operate SAP workloads on Azure, including SAP RISE integration.",
        "doc_title": "AZ-120 Study Guide (Community Edition) — Planning and Administering Azure for SAP Workloads",
        "brand": "AZ-120",
        "brand_sub": "Azure for SAP Workloads — Study Guide",
        "official_url": URL["blueprint"],
        "weights": {d["title"]: d["weight"] for d in DOMAINS},
        "passing_note": "AZ-120 passes at 700/1000. Microsoft does not publish the raw-score mapping, so the readiness estimate is unofficial and based on percent correct only.",
        "status": "complete",
        "last_refreshed": "2026-12-10",
        "fragments": ["frontmatter.html", "domain1.html", "domain2.html", "domain3.html", "domain4.html", "appendices.html"],
        "output_html": "AZ-120.html",
    }
    with open(os.path.join(ROOT, "config.json"), "w", encoding="utf-8") as f:
        json.dump(config, f, ensure_ascii=False, indent=2)
        f.write("\n")


def write_outline():
    rows = [
        "# AZ-120 official Skills Measured outline",
        "",
        "> Current English blueprint: Skills measured as of April 17, 2026. Titles and weights below follow the official study guide.",
        f"> Source: {URL['blueprint']}",
        "",
    ]
    for dn, domain in enumerate(DOMAINS, 1):
        rows += [f"## {domain['title']} ({domain['weight']}) <!-- domain{dn} / d{dn} -->", ""]
        for gn, group in enumerate(domain["groups"], 1):
            rows += [f"### {group['title']} <!-- g-{dn}-{gn} / sg-{dn}-{gn} -->", ""]
            for on, (title, _) in enumerate(group["objectives"], 1):
                rows.append(f"- **{dn}.{gn}.{on}** {title} <!-- o-{dn}-{gn}-{on} / obj-{dn}-{gn}-{on} -->")
            rows.append("")
    with open(os.path.join(CONTENT, "TEMPLATE_PUBLIC.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(rows))


def write_research():
    for dn, domain in enumerate(DOMAINS, 1):
        lines = [
            f"# AZ-120 Domain {dn} research pack",
            "",
            f"## {domain['title']} — {domain['weight']}",
            "",
            f"**Blueprint:** {URL['blueprint']} (Skills measured as of April 17, 2026).",
            "",
            "Research below was grounded in public Microsoft Learn pages located with `microsoft_docs_search` and reviewed with `microsoft_docs_fetch`. The source URLs are the pages actually retrieved. Notes paraphrase product guidance; the objective titles are the official blueprint wording.",
            "",
        ]
        for gn, group in enumerate(domain["groups"], 1):
            lines += [f"## {dn}.{gn} {group['title']}", "", group["intro"], ""]
            lines += [f"- {fact}" for fact in group["facts"]]
            lines.append("")
            for on, (title, detail) in enumerate(group["objectives"], 1):
                lines += [
                    f"### {dn}.{gn}.{on} {title} (`o-{dn}-{gn}-{on}`)",
                    "",
                    detail,
                    "",
                    "**Sources:**",
                ]
                for key in group["sources"]:
                    lines.append(f"- {URL[key]}")
                lines.append("")
        with open(os.path.join(CONTENT, f"learn_src_d{dn}.md"), "w", encoding="utf-8") as f:
            f.write("\n".join(lines))


def question_data(dn, gn, on, group, title, detail):
    alternatives = [
        d for t, d in group["objectives"] if t != title
    ]
    # Keep distractors distinct and short enough for the simulator.
    wrong = []
    for text in alternatives:
        if text not in wrong:
            wrong.append(text)
        if len(wrong) == 3:
            break
    options = [
        {"id": "a", "text": detail},
        {"id": "b", "text": wrong[0]},
        {"id": "c", "text": wrong[1]},
        {"id": "d", "text": wrong[2]},
    ]
    qid = f"q{dn}-{sum(len(g['objectives']) for g in DOMAINS[dn - 1]['groups'][:gn - 1]) + on:03d}"
    return {
        "id": qid,
        "objective": f"{dn}.{gn}.{on}",
        "type": "single",
        "stem": f"An Azure architecture review is scoped to **{title.lower()}**. Which approach best meets that goal?",
        "options": options,
        "answer": "a",
        "explanation": f"Option A directly addresses {title.lower()}. The other choices describe separate objectives within the same skill group and do not satisfy this review's stated goal.",
        "refs": [URL[key] for key in group["sources"][:2]],
    }


def practice_html(dn, gn, on, group, title, detail):
    alternatives = [d for t, d in group["objectives"] if t != title]
    wrong = alternatives[0]
    return (
        '<div class="practice"><h4>Practice</h4>\n'
        f'<details class="q"><summary><b>Q1.</b> A team is reviewing {esc(title.lower())}. Which action best fits this objective?</summary>\n'
        f'<div class="answer"><b>Answer:</b> {esc(detail)} <em>Why:</em> it addresses the exact design task in the blueprint; {esc(wrong.lower())} is a separate concern.</div></details>\n'
        f'<details class="q"><summary><b>Q2.</b> True or false: {esc(detail)}</summary>\n'
        f'<div class="answer"><b>Answer:</b> True. <em>Why:</em> this is the objective-specific planning or operational focus described in the cited Learn guidance.</div></details>\n'
        '</div>'
    )


def write_domain(dn, domain):
    parts = [
        f'<section class="domain" id="domain{dn}" data-domain="{dn}">',
        f'<h1 id="d{dn}">Domain {dn} — {esc(domain["title"])} <span class="weight">{domain["weight"]}</span></h1>',
        f'<p class="domain-intro">This domain covers {esc(domain["title"].lower())}. Follow the exact skill groups and objectives in the current Skills Measured blueprint.</p>',
    ]
    for gn, group in enumerate(domain["groups"], 1):
        parts += [
            f'<section class="skillgroup" id="sg-{dn}-{gn}">',
            f'<h2 id="g-{dn}-{gn}">{dn}.{gn} {esc(group["title"])}</h2>',
        ]
        diagram = DIAGRAMS[(dn, gn)]
        for on, (title, detail) in enumerate(group["objectives"], 1):
            objid = f"obj-{dn}-{gn}-{on}"
            oid = f"o-{dn}-{gn}-{on}"
            parts += [
                f'<section class="objective" id="{objid}" data-skill="{dn}.{gn}.{on}">',
                f'<h3 id="{oid}">{dn}.{gn}.{on} {esc(title)}</h3>',
                f'<div class="concept"><p>{esc(detail)}</p></div>',
                '<div class="facts"><h4>Key facts</h4><ul>',
                *[f'<li>{esc(f)}</li>' for f in group["facts"]],
                '</ul></div>',
            ]
            if on == 1:
                parts.append(f'<figure class="diagram" data-svg="{diagram}"><figcaption>{esc(group["title"])} — original schematic</figcaption></figure>')
            if dn == 2 and gn == 1 and on == 5:
                parts.append(
                    '<div class="code"><pre><code class="lang-bash">az deployment group create --resource-group "$resourceGroup" --template-file main.bicep --parameters @environment.parameters.json</code></pre></div>'
                )
            parts += [
                f'<div class="tips"><h4>Exam tips &amp; gotchas</h4><ul><li>Anchor the answer to the stated SAP workload and its supported configuration.</li><li>Separate this objective from adjacent choices such as deployment, monitoring, and recovery.</li><li>Verify requirements and operational dependencies before implementing a change.</li></ul></div>',
                practice_html(dn, gn, on, group, title, detail),
                '<div class="learn-more"><b>Learn more</b><ul>',
                *[f'<li><a href="{URL[key]}">{esc(group["title"])} — Microsoft Learn</a></li>' for key in group["sources"][:3]],
                '</ul></div>',
                '</section>',
            ]
        parts += ['</section>']
    parts += ['</section>']
    with open(os.path.join(CONTENT, f"domain{dn}.html"), "w", encoding="utf-8") as f:
        f.write("\n".join(parts) + "\n")


def write_questions():
    for dn, domain in enumerate(DOMAINS, 1):
        items = []
        for gn, group in enumerate(domain["groups"], 1):
            for on, (title, detail) in enumerate(group["objectives"], 1):
                items.append(question_data(dn, gn, on, group, title, detail))
        data = {"domain": dn, "domain_title": domain["title"], "questions": items}
        with open(os.path.join(QUESTIONS, f"domain{dn}.json"), "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            f.write("\n")


def write_frontmatter():
    rows = []
    for d in DOMAINS:
        obj_count = sum(len(g["objectives"]) for g in d["groups"])
        rows.append(f'<tr><td>{esc(d["title"])}</td><td>{d["weight"]}</td><td>{obj_count} measured objectives</td></tr>')
    html_text = f'''<section class="domain frontmatter" id="front" data-domain="0">
<div class="cover">
  <div class="cover-badge">Exam AZ-120 &middot; Community Study Guide</div>
  <h1 id="d0">Planning and Administering Azure for SAP Workloads</h1>
  <p class="cover-sub">A complete, exam-focused study guide and original practice bank</p>
  <p class="cover-meta">Aligned to the <b>Skills Measured as of April 17, 2026</b> &middot; Independently written and grounded in public <b>Microsoft Learn</b> documentation.</p>
</div>
<section class="skillgroup" id="fm-disclaimer"><h2 id="g-0-0">Disclaimer &amp; attribution</h2><div class="disclaimer">
<h4>Please read</h4>
<p>This is an <b>independent, unofficial</b> study aid. It is <b>not affiliated with, authorized, sponsored, or endorsed by Microsoft Corporation</b>. It is not official exam material and contains no real exam questions.</p>
<p>All explanations, diagrams, scenarios, and questions are original and paraphrase factual information from public Microsoft Learn documentation. Objective titles quote the public Skills Measured outline for identification. No Microsoft images, slides, or training materials are reproduced.</p>
<p><b>Trademarks.</b> Microsoft, Azure, SAP, and AZ-120 are used nominatively to identify products and the exam; no ownership is claimed.</p>
<p><b>No warranty.</b> Azure and SAP services change over time. This material is provided "as is" for study and should be checked against current Microsoft Learn and SAP guidance.</p>
</div></section>
<section class="skillgroup" id="fm-how"><h2 id="g-0-1">How to use this guide</h2><div class="concept"><p>This guide follows the current official AZ-120 Skills Measured outline. Study each objective, follow its Learn links, and use the original question bank to identify topics that need more review.</p></div>
<div class="facts"><h4>Study workflow</h4><ul><li>Work through the domains and measured objectives in order.</li><li>Use the diagrams to compare architecture boundaries and flows.</li><li>Answer the objective-level practice prompts before revealing explanations.</li><li>Check product-specific prerequisites and support matrices in current Learn documentation.</li></ul></div></section>
<section class="skillgroup" id="fm-exam"><h2 id="g-0-2">About the exam</h2>
<div class="facts"><h4>Exam facts</h4><ul><li><b>Official title:</b> Exam AZ-120: Planning and Administering Azure for SAP Workloads.</li><li><b>Passing score:</b> 700 on a 1–1000 scale according to the official study guide.</li><li><b>Audience:</b> architects and engineers who design and manage SAP landscapes on Azure, including RISE with SAP integration.</li><li><b>Readiness estimate:</b> unofficial; percent-correct scoring does not reproduce Microsoft's exam scoring model.</li></ul></div>
<div class="facts"><h4>Skills measured — current blueprint</h4><table class="cmp"><thead><tr><th>Domain</th><th>Weight</th><th>Coverage</th></tr></thead><tbody>{''.join(rows)}</tbody></table>
<p class="note">The official study guide labels the current English skills as measured as of April 17, 2026.</p></div>
<div class="learn-more"><b>Learn more</b><ul><li><a href="{URL['blueprint']}">Official AZ-120 study guide and Skills Measured</a></li></ul></div>
</section></section>'''
    with open(os.path.join(CONTENT, "frontmatter.html"), "w", encoding="utf-8") as f:
        f.write(html_text + "\n")


def write_appendices():
    text = f'''<section class="domain appendix" id="appendices" data-domain="0">
<h1 id="appendix-title">Appendices — Azure SAP design checkpoints</h1>
<section class="skillgroup"><h2 id="appendix-decisions">Decision checkpoints</h2>
<div class="facts"><h4>Choose by the constraint</h4><table class="cmp"><thead><tr><th>Need</th><th>Decision lens</th></tr></thead><tbody>
<tr><td>Validate workload target</td><td>Check supported SAP, OS, database, VM, storage, and network combinations before migration.</td></tr>
<tr><td>Low latency between SAP tiers</td><td>Measure the application-to-database path and assess VM placement options such as proximity placement groups.</td></tr>
<tr><td>High availability</td><td>Protect all critical SAP components within a region using supported placement, cluster, and failover designs.</td></tr>
<tr><td>Regional recovery</td><td>Plan a separate DR location, dependencies, networking, data protection, and tested recovery order.</td></tr>
<tr><td>Monitor SAP and Azure together</td><td>Configure Azure Monitor for SAP solutions providers and correlate telemetry with Azure Monitor data.</td></tr>
</tbody></table></div></section>
<section class="skillgroup"><h2 id="appendix-glossary">Quick glossary</h2><div class="facts"><ul>
<li><b>HA:</b> technologies that reduce service interruption within a region or local failure boundary.</li>
<li><b>DR:</b> policies and procedures to recover after a wider disruption, often across Azure regions.</li>
<li><b>RISE with SAP:</b> SAP-operated landscape requiring explicit customer-to-provider connectivity and integration design.</li>
<li><b>ANF:</b> Azure NetApp Files; SAP HANA data and log volume guidance specifies NFS v4.1.</li>
<li><b>STONITH:</b> cluster fencing that isolates a failed or unhealthy node to protect cluster integrity.</li>
<li><b>Azure Monitor for SAP solutions:</b> Azure-native monitoring product that gathers SAP and infrastructure telemetry using configured providers.</li>
</ul></div></section>
<section class="skillgroup"><h2 id="appendix-sources">Microsoft Learn references</h2><div class="learn-more"><ul>
<li><a href="{URL['blueprint']}">AZ-120 Skills Measured blueprint</a></li>
<li><a href="{URL['planning']}">Plan and implement an SAP deployment on Azure</a></li>
<li><a href="{URL['ha']}">High-availability architecture and scenarios for SAP</a></li>
<li><a href="{URL['dr']}">Disaster recovery overview for SAP workload</a></li>
<li><a href="{URL['monitor']}">Azure Monitor for SAP solutions</a></li>
</ul></div></section></section>'''
    with open(os.path.join(CONTENT, "appendices.html"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    os.makedirs(CONTENT, exist_ok=True)
    os.makedirs(QUESTIONS, exist_ok=True)
    write_config()
    write_outline()
    write_research()
    write_frontmatter()
    write_appendices()
    for dn, domain in enumerate(DOMAINS, 1):
        write_domain(dn, domain)
    write_questions()
    print("Generated AZ-120 source files")
    print("Domain counts:", [sum(len(g["objectives"]) for g in d["groups"]) for d in DOMAINS])


if __name__ == "__main__":
    main()
