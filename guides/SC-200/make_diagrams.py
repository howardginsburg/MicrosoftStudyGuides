"""Generate original SC-200 diagrams."""
from html import escape
from pathlib import Path

root = Path(__file__).resolve().parent
svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 180" role="img" aria-labelledby="title desc">
<title id="title">Syslog and CEF collection</title>
<desc id="desc">Devices send logs to a Linux forwarder and agent; the data collection rule selects the messages, which enter the corresponding tables.</desc>
<rect width="900" height="180" rx="14" fill="#eef5fb"/>
<g fill="#fff" stroke="#146394" stroke-width="2">
<rect x="20" y="52" width="160" height="70" rx="9"/>
<rect x="240" y="52" width="180" height="70" rx="9"/>
<rect x="480" y="52" width="160" height="70" rx="9"/>
<rect x="700" y="20" width="180" height="57" rx="9"/>
<rect x="700" y="103" width="180" height="57" rx="9"/>
</g>
<g stroke="#146394" stroke-width="3" fill="none">
<path d="M180 87h60M420 87h60M640 87h25v-39h35M665 87v44h35"/>
</g>
<g font-family="sans-serif" text-anchor="middle" fill="#102f45" font-size="16">
<text x="100" y="83">Sources</text><text x="100" y="104">Syslog / CEF</text>
<text x="330" y="83">Linux forwarder</text><text x="330" y="104">daemon + AMA</text>
<text x="560" y="83">DCR filters</text><text x="560" y="104">facility / severity</text>
<text x="790" y="53">Syslog table</text><text x="790" y="136">CommonSecurityLog</text>
</g></svg>
'''
(root / "assets/diagrams").mkdir(parents=True, exist_ok=True)
(root / "assets/diagrams/syslog-pipeline.svg").write_text(svg, encoding="utf-8")

flows = {
    "automation": ("Incident automation", ["Incident trigger", "Rule conditions", "Update or playbook", "Review outcome"]),
    "tiers": ("Data tier decisions", ["Source data", "Analytics tier", "Lake retention", "Historical KQL job"]),
    "incident-path": ("Cross-domain incident", ["Suspicious email", "Identity activity", "Endpoint evidence", "Cloud resource"]),
    "hunting-graph": ("Relationship paths", ["Identity", "Device", "Service account", "Critical asset"]),
}
for name, (title, labels) in flows.items():
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 150" role="img" aria-labelledby="{name}-title">',
             f'<title id="{name}-title">{escape(title)}</title>',
             '<rect width="920" height="150" rx="14" fill="#eef5fb"/>']
    for i, label in enumerate(labels):
        x = 20 + i * 225
        parts.append(f'<rect x="{x}" y="45" width="195" height="60" rx="10" fill="#fff" stroke="#146394" stroke-width="2"/>')
        parts.append(f'<text x="{x+97}" y="80" text-anchor="middle" font-family="sans-serif" font-size="16" fill="#102f45">{escape(label)}</text>')
        if i < 3:
            parts.append(f'<path d="M{x+195} 75h25m-7 -6 7 6 -7 6" fill="none" stroke="#146394" stroke-width="3"/>')
    parts.append('</svg>')
    (root / f"assets/diagrams/{name}.svg").write_text("\n".join(parts) + "\n", encoding="utf-8")
catalog = "# Diagram catalog\n\n- `syslog-pipeline` — AMA collection and destination tables.\n"
catalog += "".join(f"- `{name}` — {title}.\n" for name, (title, _) in flows.items())
(root / "content/diagram_catalog.md").write_text(catalog, encoding="utf-8")
