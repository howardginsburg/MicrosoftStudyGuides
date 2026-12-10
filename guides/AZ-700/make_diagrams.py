"""Generate original inline SVG diagrams for the AZ-700 public study guide."""
import html
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "assets", "diagrams")
os.makedirs(OUT, exist_ok=True)

NAVY = "#12324a"
BLUE = "#1672b8"
CYAN = "#35a6c8"
PALE = "#eaf4fb"
INK = "#20313f"
MUTE = "#596d7c"
GREEN = "#18794e"
AMBER = "#ad5b00"
LINE = "#c8d7e3"
WHITE = "#ffffff"
FONT = "font-family='Segoe UI,Arial,sans-serif'"


def esc(value):
    return html.escape(str(value), quote=True)


def text(x, y, value, color=INK, size=14, weight=400, anchor="middle"):
    return (
        f"<text x='{x}' y='{y}' text-anchor='{anchor}' fill='{color}' "
        f"font-size='{size}' font-weight='{weight}'>{esc(value)}</text>"
    )


def box(x, y, w, h, label, fill=BLUE, sub="", color=WHITE, stroke="none"):
    result = (
        f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='10' "
        f"fill='{fill}' stroke='{stroke}' stroke-width='2'/>"
    )
    result += text(x + w / 2, y + (h / 2 - 2 if sub else h / 2 + 5), label, color, 15, 650)
    if sub:
        result += text(x + w / 2, y + h / 2 + 19, sub, color, 11)
    return result


def arrow(x1, y1, x2, y2, color=MUTE, dashed=False):
    dash = " stroke-dasharray='6 5'" if dashed else ""
    return (
        f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{color}' "
        f"stroke-width='2.5'{dash} marker-end='url(#arrow)'/>"
    )


def canvas(width, height, body, title):
    return (
        f"<svg viewBox='0 0 {width} {height}' xmlns='http://www.w3.org/2000/svg' "
        f"role='img' aria-label='{esc(title)}' {FONT}>"
        "<defs><marker id='arrow' markerWidth='10' markerHeight='10' refX='8' "
        "refY='3' orient='auto'><path d='M0,0 L8,3 L0,6 Z' fill='#596d7c'/>"
        "</marker></defs>"
        f"<rect width='{width}' height='{height}' fill='{WHITE}'/>"
        f"{text(width / 2, 28, title, NAVY, 19, 700)}{body}</svg>"
    )


DIAGRAMS = {
    "segmented-vnet": canvas(
        800,
        310,
        "<rect x='35' y='55' width='730' height='220' rx='18' fill='#f5f9fc' "
        "stroke='#1672b8' stroke-width='2'/>"
        + text(65, 80, "Virtual network address space", NAVY, 13, 650, "start")
        + box(65, 110, 190, 105, "Web subnet", BLUE, "ingress / app tier")
        + box(305, 110, 190, 105, "Application subnet", CYAN, "delegated service")
        + box(545, 110, 190, 105, "Data subnet", NAVY, "private workloads")
        + arrow(255, 162, 300, 162)
        + arrow(495, 162, 540, 162)
        + text(400, 246, "Non-overlapping CIDRs · service-specific subnet constraints", MUTE, 12),
        "VNet segmentation and subnet planning",
    ),
    "hub-spoke-routing": canvas(
        800,
        340,
        box(305, 92, 190, 95, "Hub VNet", NAVY, "gateway · firewall · DNS")
        + box(45, 220, 180, 75, "Spoke A", BLUE, "workload subnet")
        + box(310, 220, 180, 75, "Spoke B", CYAN, "workload subnet")
        + box(575, 220, 180, 75, "Spoke C", BLUE, "workload subnet")
        + arrow(240, 220, 340, 187)
        + arrow(400, 220, 400, 190)
        + arrow(560, 220, 460, 187)
        + text(400, 318, "Peerings provide direct VNet connectivity; UDRs steer selected prefixes", MUTE, 12),
        "Hub-and-spoke connectivity and routing",
    ),
    "hybrid-connectivity": canvas(
        800,
        330,
        box(35, 115, 190, 88, "Branch / datacenter", NAVY, "customer edge")
        + box(305, 70, 190, 78, "ExpressRoute", GREEN, "private provider path")
        + box(305, 190, 190, 78, "VPN gateway", BLUE, "IPsec over internet")
        + box(575, 115, 190, 88, "Azure VNet", CYAN, "gateway transit as designed")
        + arrow(225, 145, 300, 115, GREEN)
        + arrow(225, 175, 300, 225, BLUE)
        + arrow(500, 110, 570, 145, GREEN)
        + arrow(500, 230, 570, 175, BLUE)
        + text(400, 305, "Choose topology, redundancy, routes, and failover to meet the workload", MUTE, 12),
        "Hybrid connectivity choices",
    ),
    "dns-resolution": canvas(
        800,
        320,
        box(35, 120, 160, 82, "Client VNet", BLUE, "DNS query")
        + box(260, 62, 210, 82, "Private DNS zone", NAVY, "linked VNet records")
        + box(260, 194, 210, 82, "Private Resolver", CYAN, "inbound / outbound")
        + box(575, 120, 190, 82, "On-prem DNS", GREEN, "conditional forwarding")
        + arrow(195, 140, 255, 112)
        + arrow(195, 175, 255, 225)
        + arrow(475, 230, 570, 170)
        + arrow(570, 150, 475, 105, MUTE, True)
        + text(400, 300, "Zone links resolve Azure-private names; forwarding rules bridge DNS environments", MUTE, 12),
        "Hybrid DNS resolution",
    ),
    "private-service-access": canvas(
        800,
        320,
        box(35, 105, 190, 95, "Workload VNet", BLUE, "private client")
        + box(300, 55, 205, 95, "Private endpoint", CYAN, "NIC with private IP")
        + box(300, 190, 205, 78, "Service endpoint", AMBER, "subnet identity / route")
        + box(575, 105, 190, 95, "PaaS service", NAVY, "approved access")
        + arrow(225, 135, 295, 105)
        + arrow(225, 170, 295, 228)
        + arrow(505, 105, 570, 135)
        + arrow(505, 228, 570, 175, AMBER)
        + text(400, 296, "Private Link uses a private IP; service endpoints extend subnet identity to a service", MUTE, 12),
        "Private endpoint and service endpoint comparison",
    ),
    "application-delivery": canvas(
        800,
        335,
        box(35, 123, 150, 82, "Client", NAVY, "global / regional")
        + box(240, 63, 225, 82, "Front Door", CYAN, "global HTTP(S) edge")
        + box(240, 198, 225, 82, "Load Balancer", BLUE, "regional L4")
        + box(560, 63, 205, 82, "App Gateway", GREEN, "regional L7 / WAF")
        + box(560, 198, 205, 82, "Backends", NAVY, "healthy pool members")
        + arrow(185, 140, 235, 105)
        + arrow(185, 185, 235, 235)
        + arrow(465, 105, 555, 105)
        + arrow(465, 238, 555, 238)
        + text(400, 315, "Select by layer, geography, protocol, health, and security needs", MUTE, 12),
        "Azure traffic delivery layers",
    ),
    "security-evaluation": canvas(
        800,
        335,
        box(55, 72, 205, 76, "NSG rules", BLUE, "NIC / subnet filtering")
        + box(300, 72, 205, 76, "Firewall policy", NAVY, "central traffic control")
        + box(545, 72, 205, 76, "WAF policy", CYAN, "HTTP request inspection")
        + box(55, 200, 205, 76, "Flow evidence", GREEN, "observed IP traffic")
        + box(300, 200, 205, 76, "IP flow verify", AMBER, "rule allow / deny")
        + box(545, 200, 205, 76, "Monitor & alerts", NAVY, "health / mitigation")
        + text(400, 315, "Layer preventative controls with diagnostics and continuous monitoring", MUTE, 12),
        "Network security controls and diagnostics",
    ),
    "private-origin": canvas(
        800,
        320,
        box(40, 110, 185, 88, "Internet client", NAVY, "HTTPS request")
        + box(300, 55, 200, 88, "Front Door", CYAN, "edge routing / TLS")
        + box(300, 190, 200, 78, "Private Link", GREEN, "approved private path")
        + box(575, 110, 185, 88, "Private origin", BLUE, "no public ingress path")
        + arrow(225, 145, 295, 100)
        + arrow(500, 100, 570, 145)
        + arrow(400, 145, 400, 185, GREEN)
        + arrow(500, 228, 570, 180, GREEN)
        + text(400, 296, "Front Door Premium can privately connect to supported origins through Private Link", MUTE, 12),
        "Private origin access through Front Door",
    ),
    "vpn-availability": canvas(
        800,
        315,
        box(45, 115, 180, 82, "On-premises", NAVY, "VPN / BGP edge")
        + box(310, 65, 190, 82, "Gateway instance A", BLUE, "active path")
        + box(310, 190, 190, 82, "Gateway instance B", CYAN, "redundant path")
        + box(575, 115, 180, 82, "Azure VNet", GREEN, "gateway subnet")
        + arrow(225, 140, 305, 105, BLUE)
        + arrow(225, 175, 305, 230, CYAN)
        + arrow(505, 105, 570, 140, BLUE)
        + arrow(505, 230, 570, 175, CYAN)
        + text(400, 298, "Availability depends on gateway design, peer devices, connections, and routing", MUTE, 12),
        "Redundant VPN paths",
    ),
}

catalog = ["# AZ-700 Diagram Catalog", "", "Original schematic SVGs generated by `make_diagrams.py`.", ""]
for diagram_id, markup in DIAGRAMS.items():
    with open(os.path.join(OUT, diagram_id + ".svg"), "w", encoding="utf-8") as file:
        file.write(markup + "\n")
    title = markup.split("aria-label='", 1)[1].split("'", 1)[0]
    catalog.append(f"- `{diagram_id}` — {html.unescape(title)}")

with open(os.path.join(HERE, "content", "diagram_catalog.md"), "w", encoding="utf-8") as file:
    file.write("\n".join(catalog) + "\n")
