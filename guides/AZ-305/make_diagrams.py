"""Generate original inline SVG diagrams for the AZ-305 public study guide."""

import html
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "assets", "diagrams")
CATALOG = os.path.join(HERE, "content", "diagram_catalog.md")

NAVY = "#123b5d"
BLUE = "#1473b9"
CYAN = "#4aa6d8"
PALE = "#eaf3f9"
INK = "#263746"
MUTED = "#657786"
LINE = "#c8d6e2"
GREEN = "#26734d"
AMBER = "#b56b16"
WHITE = "#ffffff"
FONT = "font-family='Segoe UI,Arial,sans-serif'"


def esc(value):
    return html.escape(str(value), quote=True)


def text(x, y, value, size=14, color=INK, weight="400", anchor="middle"):
    return (
        f"<text x='{x}' y='{y}' text-anchor='{anchor}' fill='{color}' "
        f"font-size='{size}' font-weight='{weight}'>{esc(value)}</text>"
    )


def box(x, y, w, h, title, sub="", fill=BLUE, color=WHITE):
    out = f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='10' fill='{fill}' stroke='{LINE}'/>"
    out += text(x + w / 2, y + 25, title, 14, color, "700")
    if sub:
        out += text(x + w / 2, y + 47, sub, 11, color)
    return out


def arrow(x1, y1, x2, y2, color=MUTED, dash=False):
    dashes = " stroke-dasharray='6 4'" if dash else ""
    return (
        f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{color}' "
        f"stroke-width='2' marker-end='url(#arrow)'{dashes}/>"
    )


def frame(title, body, width=800, height=230):
    defs = (
        "<defs><marker id='arrow' markerWidth='10' markerHeight='10' refX='8' "
        "refY='3' orient='auto'><path d='M0,0 L8,3 L0,6 Z' fill='#657786'/>"
        "</marker></defs>"
    )
    return (
        f"<svg viewBox='0 0 {width} {height}' xmlns='http://www.w3.org/2000/svg' "
        f"role='img' aria-label='{esc(title)}' {FONT}><title>{esc(title)}</title>"
        f"<rect width='{width}' height='{height}' fill='{WHITE}'/>"
        f"{defs}{text(width / 2, 27, title, 18, NAVY, '700')}{body}</svg>"
    )


DIAGRAMS = {}

body = box(35, 75, 170, 72, "Sources", "apps · VMs · platform", NAVY)
body += arrow(205, 111, 260, 111, BLUE)
body += box(260, 75, 170, 72, "Collect", "agent · diagnostics", BLUE)
body += arrow(430, 111, 485, 111, BLUE)
body += box(485, 75, 145, 72, "Analyze", "logs · metrics", CYAN, NAVY)
body += arrow(630, 111, 680, 111, BLUE)
body += box(680, 75, 95, 72, "Act", "alerts", GREEN)
body += text(400, 190, "Choose destinations and retention to match investigation, compliance, and cost needs", 12, MUTED)
DIAGRAMS["monitoring-pipeline"] = ("Telemetry collection, analysis, and response", frame("Azure monitoring flow", body))

body = box(45, 80, 175, 72, "Identity", "user · group · workload", NAVY)
body += arrow(220, 116, 290, 116, BLUE)
body += box(290, 80, 180, 72, "Authenticate", "prove identity", BLUE)
body += arrow(470, 116, 540, 116, BLUE)
body += box(540, 80, 205, 72, "Authorize", "role · scope · condition", GREEN)
body += text(400, 191, "Apply least privilege to Azure control-plane access and separately govern application/data access", 12, MUTED)
DIAGRAMS["identity-controls"] = ("Authentication and authorization boundaries", frame("Identity to authorized access", body))

body = box(55, 70, 145, 70, "Tenant", "root policy", NAVY)
body += arrow(200, 105, 260, 105, BLUE)
body += box(260, 70, 155, 70, "Management", "groups", BLUE)
body += arrow(415, 105, 475, 105, BLUE)
body += box(475, 70, 135, 70, "Subscription", "billing + limits", CYAN, NAVY)
body += arrow(610, 105, 670, 105, BLUE)
body += box(670, 70, 105, 70, "Resources", "tags", GREEN)
body += text(400, 188, "Governance and RBAC inherit down hierarchy; tags add business metadata, not security boundaries", 12, MUTED)
DIAGRAMS["governance-scopes"] = ("Azure management and governance hierarchy", frame("Governance scope and inheritance", body))

body = box(45, 75, 210, 72, "Relational data", "managed SQL · compatible SQL", NAVY)
body += arrow(255, 111, 315, 111, BLUE)
body += box(315, 75, 175, 72, "Choose target", "feature · control · SLA", BLUE)
body += arrow(490, 111, 550, 111, BLUE)
body += box(550, 75, 205, 72, "Scale + protect", "tier · replicas · backups", GREEN)
body += text(400, 190, "Compare managed database, managed instance, and SQL on VMs against compatibility and operations", 12, MUTED)
DIAGRAMS["relational-service-choice"] = ("Relational database placement and protection decisions", frame("Relational data design", body))

body = box(45, 75, 175, 72, "Objects", "blob / data lake", BLUE)
body += arrow(220, 111, 280, 111, CYAN)
body += box(280, 75, 175, 72, "Lifecycle", "hot → cool → archive", NAVY)
body += arrow(455, 111, 515, 111, CYAN)
body += box(515, 75, 240, 72, "Protection", "redundancy · version · backup", GREEN)
body += text(400, 190, "Select redundancy, retention, recovery, and access tier independently for data requirements", 12, MUTED)
DIAGRAMS["object-storage-protection"] = ("Object storage access and data protection", frame("Unstructured data lifecycle", body))

body = box(40, 78, 165, 70, "Operational data", "sources", BLUE)
body += arrow(205, 113, 260, 113, CYAN)
body += box(260, 78, 165, 70, "Ingest", "batch · stream", NAVY)
body += arrow(425, 113, 480, 113, CYAN)
body += box(480, 78, 165, 70, "Transform", "orchestrate", BLUE)
body += arrow(645, 113, 700, 113, CYAN)
body += box(700, 78, 70, 70, "Analyze", "serve", GREEN)
body += text(400, 194, "Separate movement/orchestration from analytical storage and query engines", 12, MUTED)
DIAGRAMS["data-integration-flow"] = ("Data ingestion, transformation, and analytical serving", frame("Data integration pipeline", body))

body = box(35, 72, 160, 70, "Workload", "define RTO · RPO", NAVY)
body += arrow(195, 107, 250, 107, BLUE)
body += box(250, 72, 160, 70, "Protect", "backup · replication", BLUE)
body += arrow(410, 107, 465, 107, BLUE)
body += box(465, 72, 150, 70, "Recover", "ordered dependencies", AMBER, NAVY)
body += arrow(615, 107, 670, 107, BLUE)
body += box(670, 72, 100, 70, "Test", "restore · failover", GREEN)
body += text(400, 190, "Use backups for point-in-time recovery; replication and failover address continuity objectives", 12, MUTED)
DIAGRAMS["recovery-architecture"] = ("Recovery objectives mapped to protection and recovery", frame("Business continuity design", body))

body = box(40, 78, 165, 70, "Workload", "requirements", NAVY)
body += arrow(205, 113, 260, 113, BLUE)
body += box(260, 78, 165, 70, "VM", "OS / control", BLUE)
body += arrow(425, 113, 480, 113, BLUE)
body += box(480, 78, 165, 70, "Containers", "portable / orchestration", CYAN, NAVY)
body += arrow(645, 113, 700, 113, BLUE)
body += box(700, 78, 70, 70, "Functions", "events", GREEN)
body += text(400, 195, "Place compute according to control, portability, operational capacity, and execution model", 12, MUTED)
DIAGRAMS["compute-platform-choice"] = ("Compute platform choices by workload characteristics", frame("Compute design decision", body))

body = box(35, 75, 165, 72, "Producer", "business change", BLUE)
body += arrow(200, 111, 255, 111, CYAN)
body += box(255, 75, 170, 72, "Broker / events", "queue · topic · event", NAVY)
body += arrow(425, 111, 480, 111, CYAN)
body += box(480, 75, 165, 72, "Consumers", "independent services", GREEN)
body += arrow(645, 111, 695, 111, CYAN)
body += box(695, 75, 80, 72, "API", "managed", AMBER, NAVY)
body += text(400, 190, "Choose durable messaging for commands; event routing for notifications; API management for synchronous contracts", 12, MUTED)
DIAGRAMS["app-messaging-pattern"] = ("Application integration patterns", frame("Messaging, events, and API integration", body))

body = box(40, 75, 175, 72, "Assess", "inventory · dependencies", NAVY)
body += arrow(215, 111, 275, 111, BLUE)
body += box(275, 75, 175, 72, "Prepare", "landing zone · target", BLUE)
body += arrow(450, 111, 510, 111, BLUE)
body += box(510, 75, 145, 72, "Migrate", "right-size · transfer", CYAN, NAVY)
body += arrow(655, 111, 710, 111, BLUE)
body += box(710, 75, 60, 72, "Validate", "test", GREEN)
body += text(400, 191, "Choose workload-specific tools after target, downtime, data volume, and dependency requirements are known", 12, MUTED)
DIAGRAMS["migration-wave"] = ("Cloud migration assessment and execution phases", frame("Migration design lifecycle", body))

body = box(35, 77, 165, 70, "Users", "global · on-premises", NAVY)
body += arrow(200, 112, 260, 112, BLUE)
body += box(260, 77, 165, 70, "Edge", "Front Door · WAF", BLUE)
body += arrow(425, 112, 485, 112, BLUE)
body += box(485, 77, 150, 70, "Azure VNet", "routes · firewall", CYAN, NAVY)
body += arrow(635, 112, 695, 112, BLUE)
body += box(695, 77, 80, 70, "Hybrid", "VPN · ER", GREEN)
body += text(400, 192, "Differentiate internet ingress, regional L7 routing, private connectivity, and network filtering", 12, MUTED)
DIAGRAMS["network-connectivity"] = ("Internet, virtual network, and hybrid connectivity", frame("Network solution boundaries", body))


def main():
    os.makedirs(OUT, exist_ok=True)
    catalog = ["# AZ-305 original diagram catalog", ""]
    for diagram_id, (concept, source) in DIAGRAMS.items():
        with open(os.path.join(OUT, diagram_id + ".svg"), "w", encoding="utf-8") as file:
            file.write(source + "\n")
        catalog.append(f"- `{diagram_id}` — {concept}")
    with open(CATALOG, "w", encoding="utf-8") as file:
        file.write("\n".join(catalog) + "\n")
    print(f"Wrote {len(DIAGRAMS)} original SVG diagrams.")


if __name__ == "__main__":
    main()
