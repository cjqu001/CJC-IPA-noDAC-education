#!/usr/bin/env python3
"""Validate the built deck and the evidence files.

Run locally with:  python scripts/validate.py
CI runs the same checks (.github/workflows/validate.yml).

Exits non-zero on the first category of failure, printing every failure found.
"""

import csv
import io
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FAILURES = []
CHECKS = 0


def check(label, ok, detail=""):
    global CHECKS
    CHECKS += 1
    if ok:
        print("  ok    %s" % label)
    else:
        print("  FAIL  %s%s" % (label, (" - " + detail) if detail else ""))
        FAILURES.append(label)


def read(path):
    with io.open(os.path.join(ROOT, path), encoding="utf8") as fh:
        return fh.read()


def main():
    from studies import STUDIES  # noqa: E402

    print("Deck")
    html = read("index.html")
    slides = re.findall(r'<section class="slide[^"]*" data-slide-id="([^"]+)"', html)
    check("at least 18 slides", len(slides) >= 18, "%d found" % len(slides))
    check("slide ids unique", len(slides) == len(set(slides)))
    notes = re.findall(r'data-notes="([^"]*)"', html)
    check("every slide has presenter notes",
          len(notes) == len(slides) and all(n.strip() for n in notes),
          "%d non-empty of %d slides"
          % (len([n for n in notes if n.strip()]), len(slides)))
    check("self-contained: no <script src>", "<script src" not in html)
    check("self-contained: no <link rel=stylesheet>",
          not re.search(r'<link[^>]+stylesheet', html))
    external = sorted(set(re.findall(r'(?:src|href)="(https?://[^"]+)"', html)))
    offenders = [u for u in external
                 if not re.match(r"https?://(doi\.org|www\.ncbi\.nlm\.nih\.gov|pubmed\.ncbi\.nlm\.nih\.gov|pmc\.ncbi\.nlm\.nih\.gov|link\.springer\.com|www\.eurjanat\.com|academic\.oup\.com|www\.frontiersin\.org|onlinelibrary\.wiley\.com|www\.karger\.com|journals\.physiology\.org|www\.sciencedirect\.com|eje\.bioscientifica\.com|ar\.iiarjournals\.org|eurjanat\.com|zenodo\.org|www\.cjqu001\.github\.io)/", u)]
    check("outbound links are citation links only", not offenders,
          "; ".join(offenders[:3]))
    check("@media print present", "@media print" in html)
    check("prefers-reduced-motion respected", "prefers-reduced-motion" in html)
    check("no CDN or web font", not re.search(
        r"cdn\.|fonts\.googleapis|unpkg|jsdelivr|googletagmanager|analytics", html))

    print("Reference chips")
    ids = set(s["study_id"] for s in STUDIES)
    chips = re.findall(r'<a class="refchip" href="#ref-(\d+)"', html)
    anchors = set(re.findall(r'id="ref-(\d+)"', html))
    check("every chip resolves to a bibliography entry",
          set(chips) <= anchors,
          "dangling: %s" % sorted(set(chips) - anchors)[:5])
    check("bibliography has one entry per study",
          len(anchors) == len(STUDIES),
          "%d anchors, %d studies" % (len(anchors), len(STUDIES)))
    check("no unresolved build placeholders",
          not re.search(r"\{r:[a-z0-9]+\}|\{svg:[a-z0-9]+\}|\{corrections\}", html))

    print("Evidence table")
    rows = list(csv.DictReader(io.StringIO(read("data/evidence.csv"))))
    check("one row per study", len(rows) == len(STUDIES),
          "%d rows, %d studies" % (len(rows), len(STUDIES)))
    check("every row has a study_id in the data module",
          all(r["study_id"] in ids for r in rows))
    check("every row has verification_status",
          all(r["verification_status"] in
              ("verified_abstract", "verified_fulltext", "unverified")
              for r in rows))
    check("every row has evidence_level",
          all(r["evidence_level"] in
              ("direct_human", "indirect_human", "animal", "cellular",
               "review", "other") for r in rows))
    check("every row has a resolvable identifier",
          all(r["doi"] or r["pmid"] or r["url"] for r in rows))

    print("Scope")
    banned = [r"\breconstitut", r"\bmcg per (day|week)\b",
              r"\bbacteriostatic\b", r"\bvial price\b", r"\bbuy from\b",
              r"\bsupplier\b", r"\binject (before|after|on an empty)\b"]
    negation = re.compile(r"\b(no|not|never|without|avoid|excluded|contains no)\b")
    sources = [("index.html", html)]
    for f in sorted(os.listdir(os.path.join(ROOT, "docs"))):
        if f.endswith(".md"):
            sources.append((os.path.join("docs", f), read(os.path.join("docs", f))))
    hits = []
    for name, body in sources:
        for ln, line in enumerate(body.splitlines(), 1):
            low = line.lower()
            if negation.search(low):
                continue
            for b in banned:
                if re.search(b, low):
                    hits.append("%s:%d %s" % (name, ln, b))
    check("no dosing or procurement language", not hits, "; ".join(hits[:4]))

    print("Reproducible build")
    env = dict(os.environ, PYTHONIOENCODING="utf8")
    before = read("index.html")
    r1 = subprocess.run([sys.executable, "scripts/build_data.py"],
                        cwd=ROOT, capture_output=True, env=env)
    r2 = subprocess.run([sys.executable, "scripts/build_deck.py"],
                        cwd=ROOT, capture_output=True, env=env)
    check("build_data.py runs clean", r1.returncode == 0,
          r1.stderr.decode("utf8", "replace")[-300:])
    check("build_deck.py runs clean", r2.returncode == 0,
          r2.stderr.decode("utf8", "replace")[-300:])
    check("rebuild reproduces index.html byte for byte",
          read("index.html") == before)

    print("\n%d checks, %d failures" % (CHECKS, len(FAILURES)))
    if FAILURES:
        for f in FAILURES:
            print("  failed: %s" % f)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
