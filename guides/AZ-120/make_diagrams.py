"""Generate original inline SVG schematics for the AZ-120 public study guide."""

import html
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "assets", "diagrams")
CATALOG = os.path.join(HERE, "content", "diagram_catalog.md")
os.makedirs(OUT, exist_ok=True)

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

body = box(35, 75, 165, 72, "Assess", "workload + constraints", NAVY)
body += arrow(200, 111, 250, 111, BLUE)
body += box(250, 75, 165, 72, "Design", "supported Azure target", BLUE)
body += arrow(415, 111, 465, 111, BLUE)
body += box(465, 75, 145, 72, "Migrate", "transfer + validate", CYAN, NAVY)
body += arrow(610, 111, 660, 111, BLUE)
body += box(660, 75, 110, 72, "Operate", "measure + improve", GREEN)
DIAGRAMS["migration-path"] = ("Migration planning sequence", frame("SAP migration planning sequence", body))

body = box(45, 80, 175, 85, "Platform", "identity · connectivity", NAVY)
body += arrow(220, 122, 300, 122, BLUE)
body += box(300, 80, 200, 85, "SAP landing zone", "policy · security · operations", BLUE)
body += arrow(500, 122, 580, 122, BLUE)
body += box(580, 80, 175, 85, "SAP workload", "app · database · shared", GREEN)
body += text(400, 200, "Governance and access scopes should follow the management hierarchy", 12, MUTED)
DIAGRAMS["sap-landing-zone"] = ("SAP landing-zone boundaries", frame("SAP landing-zone design", body))

body = box(45, 84, 175, 72, "Customer Azure", "apps + shared services", BLUE)
body += arrow(220, 120, 310, 120, CYAN)
body += box(310, 84, 180, 72, "Private network", "peering / VPN / hybrid", NAVY)
body += arrow(490, 120, 580, 120, CYAN)
body += box(580, 84, 175, 72, "SAP RISE / ECS", "provider-operated SAP", GREEN)
body += text(400, 196, "Confirm endpoints, routes, ports, DNS, and ownership at the boundary", 12, MUTED)
DIAGRAMS["rise-connectivity"] = ("Customer Azure to SAP RISE connectivity", frame("SAP RISE connectivity boundary", body))

body = box(40, 76, 165, 68, "IaC", "Bicep / ARM", BLUE)
body += arrow(205, 110, 255, 110, CYAN)
body += box(255, 76, 165, 68, "Azure VMs", "supported sizes + OS", NAVY)
body += arrow(420, 110, 470, 110, CYAN)
body += box(470, 76, 145, 68, "SAP tooling", "extension / Center", GREEN)
body += arrow(615, 110, 665, 110, CYAN)
body += box(665, 76, 105, 68, "SAP", "validated", AMBER, NAVY)
body += text(400, 187, "Alternative automation: SAP Deployment Automation Framework uses Terraform and Ansible", 12, MUTED)
DIAGRAMS["sap-compute-automation"] = ("SAP compute deployment paths", frame("SAP compute and automation paths", body))

body = box(45, 78, 195, 72, "Application tier", "frequent database calls", BLUE)
body += arrow(240, 114, 315, 114, CYAN)
body += box(315, 78, 170, 72, "Low-latency path", "placement + network", NAVY)
body += arrow(485, 114, 560, 114, CYAN)
body += box(560, 78, 195, 72, "Database tier", "measure throughput + delay", GREEN)
body += text(400, 190, "Check actual path performance; proximity placement is one design option", 12, MUTED)
DIAGRAMS["sap-network-latency"] = ("SAP application and database network path", frame("SAP tier-to-tier network path", body))

body = box(50, 70, 190, 62, "SAP application", "shared + transport files", BLUE)
body += arrow(240, 101, 305, 101, CYAN)
body += box(305, 70, 190, 62, "HANA database", "data + log volumes", NAVY)
body += arrow(495, 101, 560, 101, CYAN)
body += box(560, 70, 190, 62, "Protection", "backup + recovery test", GREEN)
body += text(400, 164, "Choose storage per component and supported protocol/performance requirements", 12, MUTED)
body += text(400, 192, "ANF HANA data and log volumes: NFS v4.1 per Learn guidance", 12, AMBER, "700")
DIAGRAMS["sap-storage-map"] = ("SAP storage and data protection", frame("SAP storage by workload role", body))

body = box(55, 75, 180, 68, "SAP service", "healthy endpoint", BLUE)
body += arrow(235, 109, 300, 109, CYAN)
body += box(300, 75, 180, 68, "Cluster", "Pacemaker / supported OS", NAVY)
body += arrow(480, 109, 545, 109, CYAN)
body += box(545, 75, 200, 68, "Fencing", "Azure agent or SBD", AMBER, NAVY)
body += text(400, 188, "Protect all critical tiers; cluster fencing isolates an unhealthy node", 12, MUTED)
DIAGRAMS["sap-ha-cluster"] = ("SAP high availability cluster and fencing", frame("SAP high availability and fencing", body))

body = box(35, 73, 155, 70, "Primary region", "SAP production", BLUE)
body += arrow(190, 108, 255, 108, CYAN)
body += box(255, 73, 155, 70, "Protect", "replicate + backup", NAVY)
body += arrow(410, 108, 475, 108, CYAN)
body += box(475, 73, 155, 70, "Recover", "identity + DNS first", AMBER, NAVY)
body += arrow(630, 108, 685, 108, CYAN)
body += box(685, 73, 90, 70, "Test", "failover", GREEN)
body += text(400, 191, "A rehearsed regional plan includes non-SAP dependencies and recovery order", 12, MUTED)
DIAGRAMS["sap-dr-sequence"] = ("SAP disaster recovery sequence", frame("SAP disaster recovery sequence", body))

body = box(55, 78, 190, 68, "Measure", "SAP + Azure signals", BLUE)
body += arrow(245, 112, 305, 112, CYAN)
body += box(305, 78, 190, 68, "Optimize", "validate recommendation", NAVY)
body += arrow(495, 112, 555, 112, CYAN)
body += box(555, 78, 190, 68, "Recheck", "cost + performance", GREEN)
body += arrow(650, 146, 650, 184, MUTED, True)
body += arrow(650, 184, 150, 184, MUTED, True)
body += arrow(150, 184, 150, 146, MUTED, True)
DIAGRAMS["sap-optimize-loop"] = ("Measure optimize and recheck cycle", frame("SAP performance and cost optimization loop", body))

body = box(42, 75, 170, 72, "Azure Monitor", "metrics + logs + alerts", BLUE)
body += arrow(212, 111, 268, 111, CYAN)
body += box(268, 75, 190, 72, "SAP providers", "VM · HANA · NetWeaver · HA", NAVY)
body += arrow(458, 111, 514, 111, CYAN)
body += box(514, 75, 125, 72, "Workspace", "Log Analytics", GREEN)
body += arrow(639, 111, 690, 111, CYAN)
body += box(690, 75, 75, 72, "Views", "workbooks", AMBER, NAVY)
body += text(400, 190, "Correlate SAP component telemetry with the underlying Azure infrastructure", 12, MUTED)
DIAGRAMS["sap-monitoring"] = ("Azure Monitor for SAP solutions data flow", frame("SAP and Azure monitoring flow", body))


def main():
    os.makedirs(OUT, exist_ok=True)
    catalog = ["# AZ-120 original diagram catalog", ""]
    for diagram_id, (concept, source) in DIAGRAMS.items():
        with open(os.path.join(OUT, diagram_id + ".svg"), "w", encoding="utf-8") as f:
            f.write(source + "\n")
        catalog.append(f"- `{diagram_id}` — {concept}")
    with open(CATALOG, "w", encoding="utf-8") as f:
        f.write("\n".join(catalog) + "\n")
    print(f"Wrote {len(DIAGRAMS)} original SVG diagrams.")


if __name__ == "__main__":
    main()
