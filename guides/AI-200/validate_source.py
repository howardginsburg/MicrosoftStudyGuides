"""Check AI-200 source completeness without writing to the published site."""
import ast
import html
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent
CONTENT = ROOT / "content"
config = json.loads((ROOT / "config.json").read_text(encoding="utf-8"))
outline = (CONTENT / "TEMPLATE_PUBLIC.md").read_text(encoding="utf-8")
expected = set(re.findall(r"obj-\d+-\d+-\d+", outline))
expected_titles = dict(re.findall(
    r"^- o-(\d+-\d+-\d+) / obj-\d+-\d+-\d+: (.*)$", outline, re.M))
actual = set()
errors = []
research_urls = {}
for d in range(1, 5):
    research_file = CONTENT / f"learn_src_d{d}.md"
    if not research_file.exists():
        errors.append(f"missing research pack: {research_file.name}")
        continue
    text = research_file.read_text(encoding="utf-8")
    for match in re.finditer(r"^## (\d+\.\d+\.\d+)\b[^\n]*\n(.*?)(?=^## |\Z)", text, re.M | re.S):
        research_urls[match.group(1)] = set(re.findall(r"https://learn\.microsoft\.com/[^\s)]+", match.group(2)))

for fragment in config["fragments"]:
    path = CONTENT / fragment
    if not path.is_file():
        errors.append(f"missing fragment: {fragment}")
        continue
    text = path.read_text(encoding="utf-8")
    ids = re.findall(r'id="(obj-\d+-\d+-\d+)"', text)
    duplicates = actual.intersection(ids)
    if duplicates or len(ids) != len(set(ids)):
        errors.append(f"duplicate objective IDs in {fragment}: {sorted(duplicates)}")
    actual.update(ids)
    objectives = re.findall(
        r'<section class="objective" id="(obj-(\d+)-(\d+)-(\d+))"[^>]*>(.*?)</section>',
        text, re.S)
    for anchor, d, g, n, body in objectives:
        key = f"{d}.{g}.{n}"
        if f'id="o-{d}-{g}-{n}"' not in body:
            errors.append(f"{anchor}: missing objective heading")
        else:
            heading = re.search(rf'<h3 id="o-{d}-{g}-{n}">(.*?)</h3>', body, re.S)
            title = html.unescape(re.sub(r"<[^>]*>", "", heading.group(1)))
            title = re.sub(r"^\d+\.\d+\.\d+\s+", "", title).strip()
            if title != expected_titles.get(f"{d}-{g}-{n}"):
                errors.append(f"{anchor}: objective title differs from blueprint")
        for required in ('class="concept"', 'class="facts"', 'class="tips"', 'class="practice"', 'class="learn-more"'):
            if required not in body:
                errors.append(f"{anchor}: missing {required}")
        if body.count('<details class="q">') < 2:
            errors.append(f"{anchor}: fewer than two practice questions")
        refs = {html.unescape(url) for url in re.findall(r'href="(https://[^"]+)"', body)}
        if not refs:
            errors.append(f"{anchor}: no Learn citations")
        for ref in refs:
            if urlparse(ref).hostname != "learn.microsoft.com":
                errors.append(f"{anchor}: non-Learn citation: {ref}")
            if ref not in research_urls.get(key, set()):
                errors.append(f"{anchor}: citation not in its research pack: {ref}")
    for diagram in re.findall(r'data-svg="([^"]+)"', text):
        if not (ROOT / "assets" / "diagrams" / f"{diagram}.svg").is_file():
            errors.append(f"missing diagram: {diagram}")
    for code in re.findall(r'<code class="lang-python">(.*?)</code>', text, re.S):
        try:
            ast.parse(html.unescape(code))
        except SyntaxError as exc:
            errors.append(f"invalid Python in {fragment}: {exc}")

for item in sorted(expected - actual):
    errors.append(f"missing objective: {item}")
for item in sorted(actual - expected):
    errors.append(f"unexpected objective: {item}")

covered = set()
question_count = 0
seen = set()
for path in sorted((ROOT / "questions").glob("domain*.json")):
    data = json.loads(path.read_text(encoding="utf-8"))
    for question in data["questions"]:
        question_count += 1
        qid = question["id"]
        if qid in seen:
            errors.append(f"duplicate question ID: {qid}")
        seen.add(qid)
        objective = "obj-" + question["objective"].replace(".", "-")
        covered.add(objective)
        if objective not in actual:
            errors.append(f"{qid}: objective not authored: {objective}")
        if not question.get("refs"):
            errors.append(f"{qid}: missing references")
        for ref in question.get("refs", []):
            if urlparse(ref).hostname != "learn.microsoft.com":
                errors.append(f"{qid}: non-Learn reference: {ref}")
            if ref not in research_urls.get(question["objective"], set()):
                errors.append(f"{qid}: reference not in its research pack: {ref}")
for item in sorted(expected - covered):
    errors.append(f"no question-bank coverage: {item}")

print(f"Blueprint: {len(expected)} objectives; authored: {len(actual)}; "
      f"bank: {question_count} questions covering {len(covered)} objectives")
if errors:
    print("\n".join(errors))
    sys.exit(1)
print("Source coverage: PASS")
