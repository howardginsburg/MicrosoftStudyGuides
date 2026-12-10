import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "assets" / "diagrams"
CATALOG = ROOT / "content" / "diagram_catalog.md"

NAVY = "#123c5a"
BLUE = "#1769aa"
TEAL = "#087e8b"
GREEN = "#227a52"
PURPLE = "#6941a5"
AMBER = "#a85d00"
INK = "#263746"
MUTED = "#617485"
PALE = "#edf4fa"
WHITE = "#ffffff"
LINE = "#b9cad8"
FONT = "font-family='Segoe UI,Arial,sans-serif'"


def esc(value):
    return html.escape(str(value), quote=True)


def text(x, y, value, size=14, color=INK, weight=500, anchor="middle"):
    return (
        f"<text x='{x}' y='{y}' text-anchor='{anchor}' fill='{color}' "
        f"font-size='{size}' font-weight='{weight}'>{esc(value)}</text>"
    )


def box(x, y, w, h, label, fill=BLUE, sub=None):
    body = (
        f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='10' "
        f"fill='{fill}' stroke='{LINE}' stroke-width='1.2'/>"
    )
    if sub:
        body += text(x + w / 2, y + h / 2 - 3, label, 14, WHITE, 700)
        body += text(x + w / 2, y + h / 2 + 17, sub, 11, WHITE, 500)
    else:
        body += text(x + w / 2, y + h / 2 + 5, label, 13, WHITE, 700)
    return body


def arrow(x1, y1, x2, y2, color=MUTED):
    return (
        f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{color}' "
        "stroke-width='2' marker-end='url(#arrow)'/>"
    )


def svg(title, width, height, body):
    return (
        f"<svg viewBox='0 0 {width} {height}' xmlns='http://www.w3.org/2000/svg' "
        f"role='img' aria-label='{esc(title)}' {FONT}>"
        f"<title>{esc(title)}</title>"
        "<defs><marker id='arrow' markerWidth='9' markerHeight='9' refX='7' "
        "refY='3' orient='auto'><path d='M0,0 L7,3 L0,6 Z' fill='#617485'/>"
        "</marker></defs>"
        f"<rect width='{width}' height='{height}' fill='{WHITE}'/>"
        f"{text(width / 2, 27, title, 18, NAVY, 700)}{body}</svg>"
    )


DIAGRAMS = {
    "rai-principles": (
        "Responsible AI: connected principles",
        800,
        250,
        "".join(
            box(24 + (i % 3) * 258, 55 + (i // 3) * 78, 230, 48, label, color)
            for i, (label, color) in enumerate(
                [
                    ("Fairness", BLUE),
                    ("Reliability & safety", GREEN),
                    ("Privacy & security", PURPLE),
                    ("Inclusiveness", TEAL),
                    ("Transparency", NAVY),
                    ("Accountability", AMBER),
                ]
            )
        )
        + text(400, 226, "Assess, mitigate, review, and improve across the solution lifecycle.", 12, MUTED),
    ),
    "model-fit": (
        "Match AI model capability to the task",
        800,
        300,
        "".join(
            arrow(387, 70 + i * 42, 430, 70 + i * 42)
            + box(25, 50 + i * 42, 360, 34, need, PALE)
            + box(432, 50 + i * 42, 340, 34, choice, color)
            for i, (need, choice, color) in enumerate(
                [
                    ("Generate or transform text", "Generative language model", BLUE),
                    ("Understand text and image input", "Multimodal model", PURPLE),
                    ("Extract labeled fields from media", "Information-extraction analyzer", TEAL),
                    ("Convert speech and text", "Speech recognition / synthesis", GREEN),
                    ("Create a new visual", "Image-generation model", AMBER),
                ]
            )
        ),
    ),
    "deployment-options": (
        "Deployment and request configuration are different choices",
        800,
        235,
        box(62, 70, 300, 58, "Deployment type", NAVY, "capacity and availability")
        + box(438, 70, 300, 58, "Request parameters", BLUE, "generation behavior and limits")
        + arrow(362, 99, 438, 99)
        + text(212, 165, "Shared or reserved capacity", 12, MUTED)
        + text(588, 165, "For example: temperature, output limit", 12, MUTED)
        + text(400, 206, "Check current model support and regional availability.", 12, MUTED),
    ),
    "prompt-roles": (
        "Separate stable instructions from the current user task",
        800,
        220,
        box(58, 65, 285, 68, "System message", NAVY, "role, rules, response expectations")
        + box(457, 65, 285, 68, "User message", BLUE, "task, question, supplied context")
        + arrow(343, 99, 457, 99)
        + box(275, 158, 250, 42, "Model response", GREEN)
        + arrow(600, 133, 500, 158)
        + arrow(200, 133, 300, 158),
    ),
    "agent-cycle": (
        "A simple model-and-tool agent cycle",
        800,
        255,
        box(50, 85, 180, 62, "User request", TEAL)
        + box(310, 55, 190, 62, "Agent model", NAVY, "instructions + context")
        + box(570, 85, 180, 62, "Configured tool", PURPLE, "optional action")
        + box(310, 175, 190, 48, "Response", GREEN)
        + arrow(230, 104, 310, 92)
        + arrow(500, 92, 570, 104)
        + arrow(570, 132, 500, 190)
        + arrow(310, 190, 230, 132),
    ),
    "text-speech": (
        "Text and speech workload paths",
        800,
        245,
        box(50, 64, 190, 58, "Text input", BLUE)
        + box(305, 64, 190, 58, "Language analysis", PURPLE, "sentiment / entities / phrases")
        + box(560, 64, 190, 58, "Structured result", GREEN)
        + arrow(240, 93, 305, 93)
        + arrow(495, 93, 560, 93)
        + box(50, 158, 190, 52, "Spoken audio", TEAL)
        + box(305, 158, 190, 52, "Speech recognition", NAVY)
        + box(560, 158, 190, 52, "Text transcript", AMBER)
        + arrow(240, 184, 305, 184)
        + arrow(495, 184, 560, 184),
    ),
    "vision-prompt": (
        "Visual input and generated visual output",
        800,
        230,
        box(46, 70, 205, 62, "Image + question", TEAL)
        + box(300, 70, 205, 62, "Vision-capable model", BLUE)
        + box(554, 70, 205, 62, "Text response", GREEN)
        + arrow(251, 101, 300, 101)
        + arrow(505, 101, 554, 101)
        + box(212, 160, 170, 42, "Image prompt", PALE)
        + box(420, 160, 170, 42, "Image model", PURPLE)
        + arrow(382, 181, 420, 181)
        + text(628, 187, "new image", 12, MUTED),
    ),
    "content-understanding": (
        "Content Understanding turns supported media into structured output",
        800,
        255,
        box(38, 72, 196, 74, "Document / image", BLUE, "text, layout, fields")
        + box(302, 72, 196, 74, "Audio / video", PURPLE, "speech, events, timeline")
        + box(565, 84, 196, 62, "Analyzer", NAVY, "schema-guided extraction")
        + arrow(234, 107, 565, 107)
        + arrow(498, 120, 565, 120)
        + arrow(665, 146, 665, 183)
        + box(530, 183, 270, 46, "Structured fields and content", GREEN)
        + text(400, 237, "Match the analyzer and schema to the media and extraction task.", 12, MUTED),
    ),
}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    CATALOG.parent.mkdir(parents=True, exist_ok=True)
    lines = ["# AI-901 original diagram catalog", ""]
    for diagram_id, (title, width, height, body) in DIAGRAMS.items():
        (OUT / f"{diagram_id}.svg").write_text(
            svg(title, width, height, body), encoding="utf-8"
        )
        lines.append(f"- `{diagram_id}` — {title}")
    CATALOG.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Generated {len(DIAGRAMS)} original SVG diagrams.")


if __name__ == "__main__":
    main()
