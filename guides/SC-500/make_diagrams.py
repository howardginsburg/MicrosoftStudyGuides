"""Create original, self-contained SVGs for the guide."""
from html import escape
from pathlib import Path

ROOT = Path(__file__).parent
FLOWS = {
    "domain1-flow": ("Privileged user", "PIM activation", "Access and review"),
    "domain2-flow": ("Storage client", "Public firewall", "Public endpoint"),
    "domain3-flow": ("Agent identity", "Review permissions", "Assess impact"),
    "domain4-flow": ("Resource", "Assess standards", "Recommendation"),
}


def main():
    target = ROOT / "assets" / "diagrams"
    target.mkdir(parents=True, exist_ok=True)
    catalog = ["# Original diagram catalog", ""]
    for name, labels in FLOWS.items():
        parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 110" role="img" aria-labelledby="{name}-title">',
            f"<title id=\"{name}-title\">{escape(' to '.join(labels))}</title>",
            '<rect width="720" height="110" fill="#f3f8fc"/>',
        ]
        for i, label in enumerate(labels):
            x = 15 + i * 240
            parts.append(f'<rect x="{x}" y="25" width="205" height="60" rx="8" fill="#e1eff9" stroke="#14638b" stroke-width="2"/>')
            parts.append(f'<text x="{x+102}" y="60" text-anchor="middle" font-family="sans-serif" font-size="16" fill="#12364a">{escape(label)}</text>')
            if i < 2:
                parts.append(f'<path d="M {x+210} 55 h 22 m -7 -6 7 6 -7 6" fill="none" stroke="#14638b" stroke-width="2"/>')
        parts.append("</svg>")
        (target / f"{name}.svg").write_text("\n".join(parts) + "\n", encoding="utf-8")
        catalog.append(f"- `{name}` — {' → '.join(labels)}.")
    (ROOT / "content" / "diagram_catalog.md").write_text("\n".join(catalog) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
