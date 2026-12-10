"""Generate original diagrams for the authored AZ-802 draft sections."""
from html import escape
from pathlib import Path

root = Path(__file__).resolve().parent
diagrams = {
    "domain1": ("Operations master scope", ["AD DS forest", "FSMO role scope", "Forest or domain"]),
    "domain2": ("Arc extensions", ["Arc-enabled server", "VM extension", "Management task"]),
    "domain3": ("GPU partitioning", ["Physical GPU", "GPU partitions", "Multiple VMs"]),
    "domain4": ("Conditional forwarding", ["DNS query", "Namespace match", "Target DNS server"]),
    "domain5": ("Cloud tiering", ["Server namespace", "Tiered file", "Azure file share"]),
    "domain6": ("Windows LAPS", ["Managed device", "Password rotation", "Directory backup"]),
    "domain7": ("DCR association", ["Monitored server", "Association", "Collection policy"]),
}
catalog = ["# Original diagrams", ""]
for name, (title, labels) in diagrams.items():
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" role="img" '
        f'aria-label="{escape(title, quote=True)}" viewBox="0 0 760 150">',
        '<rect width="760" height="150" rx="14" fill="#eef5fb"/>',
        f'<text x="380" y="30" text-anchor="middle" font-family="sans-serif" font-size="18" fill="#17345a">{escape(title)}</text>',
    ]
    for i, label in enumerate(labels):
        x = 25 + i * 250
        parts += [
            f'<rect x="{x}" y="57" width="210" height="58" rx="10" fill="#fff" stroke="#286fa5" stroke-width="2"/>',
            f'<text x="{x+105}" y="92" text-anchor="middle" font-family="sans-serif" font-size="15" fill="#17345a">{escape(label)}</text>',
        ]
        if i < 2:
            parts.append(f'<path d="M{x+216} 86h26m-8-7 8 7-8 7" fill="none" stroke="#286fa5" stroke-width="2"/>')
    parts.append('</svg>')
    (root / "assets" / "diagrams" / f"{name}.svg").write_text("\n".join(parts) + "\n")
    catalog.append(f"- `{name}` — {title}")
(root / "content" / "diagram_catalog.md").write_text("\n".join(catalog) + "\n")
