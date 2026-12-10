"""Validate SC-200 sources and run the existing builders with guide-local outputs."""
from contextlib import redirect_stdout
from html import escape
from pathlib import Path
from urllib.parse import urlparse
import io
import json
import re
import shutil
import sys
import xml.etree.ElementTree as ET

GUIDE = Path(__file__).resolve().parent
REPO = GUIDE.parent.parent
CHECK = GUIDE / ".validation"


def main():
    blueprint = json.loads((GUIDE / "content/blueprint.json").read_text(encoding="utf-8"))
    scenarios = json.loads((GUIDE / "questions/scenarios.json").read_text(encoding="utf-8"))["scenarios"]
    scenario_ids = {s["id"] for s in scenarios}
    assert len(scenario_ids) == len(scenarios)
    all_ids, all_urls = set(), set()
    counts = []
    for domain, spec in enumerate(blueprint["domains"], 1):
        body = (GUIDE / f"content/domain{domain}.html").read_text(encoding="utf-8")
        source = (GUIDE / f"content/learn_src_d{domain}.md").read_text(encoding="utf-8")
        bank = json.loads((GUIDE / f"questions/domain{domain}.json").read_text(encoding="utf-8"))
        assert bank["domain"] == domain and bank["domain_title"] == spec["title"]
        expected = set()
        for group, group_spec in enumerate(spec["groups"], 1):
            assert f'id="sg-{domain}-{group}"' in body
            for number, title in enumerate(group_spec["objectives"], 1):
                code = f"{domain}.{group}.{number}"
                expected.add(code)
                marker = f'id="obj-{domain}-{group}-{number}"'
                assert body.count(marker) == 1, code
                block = body.split(marker, 1)[1].split("</section>", 1)[0]
                assert escape(title) in block and block.count('<details class="q">') >= 2, code
                assert 'class="concept"' in block and 'class="facts"' in block and 'class="tips"' in block
                assert 'class="learn-more"' in block and f"## {code} " in source
        covered = set()
        for q in bank["questions"]:
            assert q["id"] not in all_ids
            all_ids.add(q["id"])
            assert q["objective"] in expected
            covered.add(q["objective"])
            assert q.get("stem") and q.get("explanation") and q.get("refs")
            assert not q.get("scenario_id") or q["scenario_id"] in scenario_ids
            options = q.get("options", [])
            if q["type"] == "tf":
                option_ids = {"true", "false"}
            else:
                option_ids = {o["id"] for o in options}
                assert len(option_ids) == len(options) >= 2
                assert len({o["text"] for o in options}) == len(options)
            answer = q["answer"]
            if q["type"] == "multi":
                assert isinstance(answer, list) and answer and set(answer) <= option_ids
            else:
                assert q["type"] in ("single", "tf") and answer in option_ids
            for url in q["refs"]:
                assert urlparse(url).hostname == "learn.microsoft.com" and url in source, (q["id"], url)
                all_urls.add(url)
        assert covered == expected, (domain, expected - covered)
        counts.append(len(bank["questions"]))
        print(f"D{domain}: {len(expected)} objectives, {len(bank['questions'])} questions")
    total = sum(counts)
    for actual, (low, high) in zip(counts, [(40, 45), (35, 40), (20, 25)]):
        assert low <= 100 * actual / total <= high, (counts, total)
    for svg in (GUIDE / "assets/diagrams").glob("*.svg"):
        ET.parse(svg)
    print(f"Objectives=54, questions={total}, scenarios={len(scenarios)}, unique question reference URLs={len(all_urls)}")
    print("Question weights:", ", ".join(f"D{i}={100*n/total:.1f}%" for i, n in enumerate(counts, 1)))

    assert not CHECK.exists(), f"Remove pre-existing validation output manually: {CHECK}"
    try:
        for name in ("build_public.py", "build_quiz.py"):
            path = REPO / "engine" / name
            script = path.read_text(encoding="utf-8")
            original_docs = 'DOCS   = os.path.join(REPO, "docs")'
            assert original_docs in script
            script = script.replace(original_docs, "DOCS   = " + repr(str(CHECK / "docs")))
            if name == "build_public.py":
                original_dist = 'DIST     = os.path.join(GUIDE, "dist")'
                assert original_dist in script
                script = script.replace(original_dist, "DIST     = " + repr(str(CHECK / "dist")))
            old_argv = sys.argv
            sys.argv = [str(path), str(GUIDE)]
            out = io.StringIO()
            try:
                with redirect_stdout(out):
                    exec(compile(script, str(path), "exec"), {"__file__": str(path), "__name__": "__main__"})
            finally:
                sys.argv = old_argv
            report = out.getvalue()
            print(report, end="")
            assert "CLEAN-ROOM: PASS" in report
            if name == "build_public.py":
                assert "objectives=54" in report and "missing=[]" in report
            else:
                assert "unmatched=0" in report
    finally:
        shutil.rmtree(CHECK, ignore_errors=True)


if __name__ == "__main__":
    main()
