"""Generate original AI-200 diagrams in this guide's assets directory."""
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent
DIAGRAMS = ROOT / "assets" / "diagrams"
DIAGRAMS.mkdir(parents=True, exist_ok=True)

nodes = [
    ("Source records", "text + metadata"),
    ("Embedding model", "consistent dimensions"),
    ("Cosmos container", "vectors + policy"),
    ("Similarity query", "metadata + distance"),
]
parts = [
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 150" role="img" '
    'aria-labelledby="title desc">',
    '<title id="title">Cosmos DB semantic retrieval</title>',
    '<desc id="desc">Records are embedded, stored in a vector-enabled container, '
    'and searched using a query vector and metadata.</desc>',
    '<rect width="960" height="150" rx="14" fill="#f3f7fc"/>',
]
for i, (title, subtitle) in enumerate(nodes):
    x = 20 + i * 235
    parts.append(f'<rect x="{x}" y="35" width="205" height="80" rx="10" '
                 'fill="#ffffff" stroke="#22648d" stroke-width="2"/>')
    parts.append(f'<text x="{x + 102}" y="66" text-anchor="middle" '
                 f'font-family="sans-serif" font-size="16" fill="#163a54">{escape(title)}</text>')
    parts.append(f'<text x="{x + 102}" y="90" text-anchor="middle" '
                 f'font-family="sans-serif" font-size="13" fill="#36586e">{escape(subtitle)}</text>')
    if i < len(nodes) - 1:
        parts.append(f'<path d="M {x + 208} 75 h 18 m -6 -5 6 5 -6 5" '
                     'fill="none" stroke="#22648d" stroke-width="2"/>')
parts.append("</svg>")
(DIAGRAMS / "cosmos-retrieval.svg").write_text("\n".join(parts) + "\n", encoding="utf-8")

flows = {
    "container-release": [
        ("Build image", "ACR"),
        ("Deploy revision", "immutable snapshot"),
        ("Check readiness", "probes + logs"),
        ("Route traffic", "single or multiple"),
    ],
    "retrieval-flow": [
        ("Document chunks", "text + metadata"),
        ("Embed", "consistent model"),
        ("Filter + rank", "PostgreSQL vectors"),
        ("Ground response", "retrieved context"),
    ],
    "message-delivery": [
        ("Producer", "send message"),
        ("Topic", "publish"),
        ("Subscriptions", "independent copies"),
        ("Workers + DLQ", "settle or inspect"),
    ],
}
for name, steps in flows.items():
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 150" role="img" '
        f'aria-label="{escape(name)}">',
        '<rect width="960" height="150" rx="14" fill="#f3f7fc"/>',
    ]
    for i, (heading, detail) in enumerate(steps):
        x = 20 + i * 235
        parts.append(f'<rect x="{x}" y="35" width="205" height="80" rx="10" '
                     'fill="#ffffff" stroke="#22648d" stroke-width="2"/>')
        parts.append(f'<text x="{x + 102}" y="66" text-anchor="middle" '
                     f'font-family="sans-serif" font-size="16" fill="#163a54">{escape(heading)}</text>')
        parts.append(f'<text x="{x + 102}" y="90" text-anchor="middle" '
                     f'font-family="sans-serif" font-size="13" fill="#36586e">{escape(detail)}</text>')
        if i < len(steps) - 1:
            parts.append(f'<path d="M {x + 208} 75 h 18 m -6 -5 6 5 -6 5" '
                         'fill="none" stroke="#22648d" stroke-width="2"/>')
    (DIAGRAMS / f"{name}.svg").write_text("\n".join(parts + ["</svg>"]) + "\n", encoding="utf-8")

(ROOT / "content" / "diagram_catalog.md").write_text(
    "# Diagram catalog\n\n"
    "- `cosmos-retrieval` — source records, embeddings, vector storage and retrieval.\n"
    "- `container-release` — image, revision, readiness and traffic.\n"
    "- `retrieval-flow` — chunk, embed, filter, rank and ground.\n"
    "- `message-delivery` — topic, subscriptions, workers and dead letters.\n",
    encoding="utf-8",
)
