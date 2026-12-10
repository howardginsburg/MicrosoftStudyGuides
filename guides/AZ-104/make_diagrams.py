"""Generate original, clean-room SVGs for the AZ-104 public study guide."""
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "assets" / "diagrams"
OUT.mkdir(parents=True, exist_ok=True)

NAVY, BLUE, PALE, INK, MUTED, GREEN, AMBER, LINE, WHITE = (
    "#123b5d", "#1672b8", "#eaf3fa", "#1f2933", "#5b6875",
    "#16804a", "#b45309", "#cbd5df", "#ffffff"
)


def text(x, y, value, size=14, color=INK, weight=500, anchor="middle"):
    return (f"<text x='{x}' y='{y}' text-anchor='{anchor}' fill='{color}' "
            f"font-size='{size}' font-weight='{weight}'>{escape(value)}</text>")


def card(x, y, w, h, title, detail="", color=BLUE):
    content = (f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='10' "
               f"fill='{color}'/><text x='{x+w/2}' y='{y+h/2-3}' text-anchor='middle' "
               f"fill='{WHITE}' font-size='15' font-weight='700'>{escape(title)}</text>")
    if detail:
        content += (f"<text x='{x+w/2}' y='{y+h/2+17}' text-anchor='middle' "
                    f"fill='{WHITE}' font-size='11.5'>{escape(detail)}</text>")
    return content


def arrow(x1, y1, x2, y2, color=MUTED):
    return (f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{color}' "
            "stroke-width='2' marker-end='url(#arrow)'/>")


def make_svg(title, width, height, body):
    return (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {width} {height}' "
            f"role='img' aria-label='{escape(title)}'><title>{escape(title)}</title>"
            f"<defs><marker id='arrow' markerWidth='9' markerHeight='9' refX='7' "
            f"refY='3' orient='auto'><path d='M0,0 L7,3 L0,6 Z' fill='{MUTED}'/>"
            f"</marker></defs><rect width='100%' height='100%' fill='{WHITE}'/>"
            f"{body}</svg>")


DIAGRAMS = {
    "identity-governance": ("Identity and governance layers", 800, 280,
        card(30, 95, 155, 70, "Microsoft Entra", "users, groups, guests", NAVY)
        + arrow(185, 130, 270, 130)
        + card(275, 95, 155, 70, "Azure RBAC", "principal + role + scope", BLUE)
        + arrow(430, 130, 515, 130)
        + card(520, 95, 130, 70, "Azure Policy", "compliance", GREEN)
        + arrow(650, 130, 710, 130)
        + card(690, 95, 95, 70, "Resources", "governed", NAVY)
        + text(400, 55, "Identity grants access; policy evaluates desired state", 17, NAVY, 700)),
    "rbac-scope": ("Azure role assignment scope hierarchy", 800, 290,
        text(400, 35, "Permissions flow from parent scopes to children", 17, NAVY, 700)
        + card(285, 60, 230, 48, "Management group", color=NAVY)
        + arrow(400, 108, 400, 137)
        + card(285, 140, 230, 48, "Subscription")
        + arrow(400, 188, 260, 218) + arrow(400, 188, 540, 218)
        + card(130, 220, 230, 48, "Resource group", color=GREEN)
        + card(425, 220, 230, 48, "Individual resource", color=GREEN)),
    "storage-resilience": ("Azure Storage redundancy choices", 800, 300,
        text(400, 35, "Choose replica geography and read access to match the recovery need", 16, NAVY, 700)
        + card(35, 85, 165, 90, "LRS", "one datacenter", BLUE)
        + card(220, 85, 165, 90, "ZRS", "zones in one region", GREEN)
        + card(405, 85, 165, 90, "GRS / GZRS", "secondary region", NAVY)
        + card(590, 85, 175, 90, "RA variants", "read secondary copy", AMBER)
        + text(400, 225, "Replication choice affects durability, availability, cost, and failover behavior", 13, MUTED)),
    "blob-lifecycle": ("Azure Blob lifecycle management", 800, 260,
        text(400, 35, "Policy rules move or remove blobs as their age or state changes", 16, NAVY, 700)
        + card(70, 95, 190, 75, "Hot", "frequent access", BLUE)
        + arrow(260, 132, 340, 132)
        + card(340, 95, 150, 75, "Cool", "infrequent access", GREEN)
        + arrow(490, 132, 565, 132)
        + card(565, 95, 155, 75, "Archive", "offline; rehydrate", AMBER)
        + text(400, 215, "Optional policy actions can delete old versions, snapshots, or base blobs", 13, MUTED)),
    "arm-deployment": ("ARM and Bicep deployment workflow", 800, 265,
        card(45, 100, 160, 70, "Bicep source", "declarative desired state", NAVY)
        + arrow(205, 135, 305, 135)
        + card(310, 100, 165, 70, "ARM deployment", "validate and orchestrate", BLUE)
        + arrow(475, 135, 590, 135)
        + card(595, 100, 165, 70, "Azure resources", "repeatable deployment", GREEN)
        + text(400, 55, "Parameters customize environments; dependencies determine deployment order", 14, MUTED)),
    "vm-availability": ("Virtual machine availability options", 800, 300,
        text(400, 35, "Resilience design depends on the failure domain to withstand", 16, NAVY, 700)
        + card(55, 85, 205, 85, "Availability set", "fault + update domains", BLUE)
        + card(300, 85, 205, 85, "Availability zones", "separate datacenters", GREEN)
        + card(545, 85, 205, 85, "Scale set", "many VMs + autoscale", NAVY)
        + text(400, 225, "Availability features reduce correlated outages; they are not a backup strategy", 13, MUTED)),
    "container-options": ("Azure container service choices", 800, 280,
        card(55, 90, 205, 90, "Container Instances", "simple, isolated container", BLUE)
        + card(300, 90, 205, 90, "Container Apps", "managed app + scale", GREEN)
        + card(545, 90, 205, 90, "Container Registry", "private image storage", NAVY)
        + text(400, 225, "Choose the hosting option by orchestration, scaling, and operational needs", 13, MUTED)),
    "app-service-flow": ("App Service deployment and traffic flow", 800, 280,
        card(45, 95, 170, 80, "Custom domain", "DNS mapping", NAVY)
        + arrow(215, 135, 310, 135)
        + card(315, 95, 190, 80, "App Service", "TLS + app settings", BLUE)
        + arrow(505, 135, 600, 135)
        + card(605, 95, 150, 80, "Slots", "stage + swap", GREEN)
        + text(400, 225, "Plan defines the compute boundary; deployment slots belong to a web app", 13, MUTED)),
    "network-security": ("Azure network security and private access", 800, 300,
        card(40, 100, 165, 80, "Subnet", "NSG rules", BLUE)
        + arrow(205, 140, 315, 140)
        + card(320, 100, 170, 80, "Private endpoint", "private IP to PaaS", GREEN)
        + arrow(490, 140, 600, 140)
        + card(605, 100, 155, 80, "Azure PaaS", "private-link service", NAVY)
        + text(400, 235, "Service endpoints keep the service public; private endpoints place a NIC in your VNet", 13, MUTED)),
    "load-balancing": ("Azure load balancing layers", 800, 280,
        card(95, 95, 260, 85, "Azure Load Balancer", "Layer 4: TCP/UDP", BLUE)
        + card(445, 95, 260, 85, "Application Gateway", "Layer 7: HTTP(S), WAF", NAVY)
        + arrow(355, 137, 445, 137)
        + text(400, 225, "Select a service by protocol, routing, TLS, and web application firewall requirements", 13, MUTED)),
    "monitor-alert": ("Azure Monitor signal-to-action flow", 800, 285,
        card(35, 100, 155, 75, "Resource", "metrics + logs", NAVY)
        + arrow(190, 137, 295, 137)
        + card(300, 100, 155, 75, "Azure Monitor", "analyze signals", BLUE)
        + arrow(455, 137, 560, 137)
        + card(565, 100, 105, 75, "Alert rule", "condition", AMBER)
        + arrow(670, 137, 755, 137)
        + text(750, 105, "Action", 12, GREEN, 700)
        + text(400, 225, "Action groups notify or automate; processing rules can suppress or route alerts", 13, MUTED)),
    "backup-recovery": ("Azure backup and site recovery", 800, 285,
        card(50, 95, 210, 85, "Azure Backup", "restore protected data", BLUE)
        + arrow(260, 137, 340, 137)
        + card(345, 95, 135, 85, "Vault", "policy + recovery", NAVY)
        + arrow(480, 137, 560, 137)
        + card(565, 95, 190, 85, "Site Recovery", "replicate + fail over", GREEN)
        + text(400, 230, "Backup restores point-in-time data; Site Recovery orchestrates workload failover", 13, MUTED)),
}

for diagram_id, (title, width, height, body) in DIAGRAMS.items():
    (OUT / f"{diagram_id}.svg").write_text(make_svg(title, width, height, body), encoding="utf-8")

catalog = ["# AZ-104 original diagram catalog", "",
           "All artwork is original schematic SVG authored for this guide.", ""]
catalog.extend(f"- `{diagram_id}` — {title}." for diagram_id, (title, _, _, _) in DIAGRAMS.items())
(HERE / "content" / "diagram_catalog.md").write_text("\n".join(catalog) + "\n", encoding="utf-8")
