# -*- coding: utf-8 -*-
"""Generate data/evidence.csv, data/screening.csv, references.bib and the
reading list from scripts/studies.py. Run from the repository root:

    python scripts/build_data.py
"""
import csv
import os
import sys
import re

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from studies import STUDIES, CORRECTIONS, SEARCHES  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

HEADER = ["study_id", "title", "authors", "year", "doi", "pmid", "pmcid", "url",
          "compound", "receptor", "evidence_level", "organism", "n", "design",
          "intervention", "comparator", "challenge_timing", "outcome", "units",
          "effect_size", "p_value", "limitations", "verification_status",
          "full_text_access", "extraction_notes"]

ACCESS_LABEL = {
    "closed": "Paywalled",
    "free_pmc": "Free full text in PMC",
    "open_access_cc_by": "Open access (CC BY)",
    "green_oa_submitted": "Author version in a repository",
    "free_html": "Free HTML on the journal site",
}


def links(s):
    """Every way to reach this paper, best first."""
    out = []
    if s.get("pmcid"):
        out.append(("Free PDF (PMC)", "https://pmc.ncbi.nlm.nih.gov/articles/%s/" % s["pmcid"]))
    if s["full_text_access"] == "green_oa_submitted" and s.get("url"):
        out.append(("Author version", s["url"]))
    if s["full_text_access"] == "free_html" and s.get("url"):
        out.append(("Free HTML", s["url"]))
    if s.get("doi"):
        out.append(("DOI", "https://doi.org/%s" % s["doi"]))
    if s.get("pmid"):
        out.append(("PubMed", "https://pubmed.ncbi.nlm.nih.gov/%s/" % s["pmid"]))
    if not out and s.get("url"):
        out.append(("Journal page", s["url"]))
    return out


def citation(s):
    au = s["authors"]
    short = au.split(",")[0].strip()
    if "," in au or ";" in au:
        short += " et al"
    bits = "%s. %s. %s. %d" % (short, s["title"], s["journal"], s["year"])
    if s.get("volume"):
        bits += ";%s" % s["volume"]
        if s.get("issue"):
            bits += "(%s)" % s["issue"]
        if s.get("pages"):
            bits += ":%s" % s["pages"]
    return bits + "."


def bibtex():
    out = ["% Verified bibliography for the GH-secretagogue evidence review.",
           "% Every entry checked against its PubMed record on 2026-12-16.",
           "% Unverified leads are NOT in this file; see docs/search-methods.md.",
           ""]
    for s in sorted(STUDIES, key=lambda x: (x["year"], x["study_id"])):
        fields = [
            ("author", " and ".join(a.strip() for a in s["authors"].replace(";", ",").split(","))),
            ("title", "{%s}" % s["title"]),
            ("journal", s["journal"]),
            ("year", str(s["year"])),
        ]
        for k in ("volume", "number", "pages", "doi"):
            v = s.get("issue" if k == "number" else k)
            if v:
                fields.append((k, v))
        if s.get("pmid"):
            fields.append(("pmid", s["pmid"]))
        if s.get("pmcid"):
            fields.append(("pmcid", s["pmcid"]))
        if s.get("url"):
            fields.append(("url", s["url"]))
        fields.append(("note", "verification: %s; access: %s" %
                       (s["verification_status"], s["full_text_access"])))
        out.append("@article{%s," % s["key"])
        out += ["  %s = {%s}," % (k, v) for k, v in fields]
        out.append("}")
        out.append("")
    return "\n".join(out)


def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print("wrote", path)



SEARCH_METHODS_HEAD = """# Search methods

All searching, screening and verification was done on 16 December 2026.

## Databases and tools

| Source | Used for |
|---|---|
| PubMed (NCBI E-utilities esearch/efetch/esummary) | Primary bibliographic search and abstract retrieval |
| Crossref REST API | DOI resolution and metadata confirmation |
| Unpaywall API | Open-access status and best free full-text location |
| NCBI PMC ID converter | PMID to PMCID mapping |

No subscription databases, no interlibrary loan and no manual journal browsing
were used, so any record indexed only outside PubMed can be missing.

## Inclusion and exclusion

Included: studies of GHRH, GHRH analogues, GRF(1-29) analogues, ghrelin,
ipamorelin or other GH secretagogues reporting GH output, receptor behaviour,
or the effect of glucose or carbohydrate on GH; any species; any date; English
abstract available.

Excluded: records whose abstract could not be retrieved; records about GH
replacement therapy rather than secretagogues; records whose only relevance was
to acromegaly nutrition; conference material without extractable numbers was
kept as narrative evidence but excluded from every graphic.

## Search log

| ID | Database | Query | Hits | Screened | Kept |
|---|---|---|---|---|---|
"""

SEARCH_METHODS_TAIL = """
Hit counts are the counts returned on 16 December 2026 and will drift as the
databases grow. "Kept" counts records carried into the evidence table, so the
column sums to more than the final record count where the same paper was
returned by more than one query.

## Verification protocol

Every record in `data/evidence.csv` was handled this way.

1. The DOI or PMID from the lead was resolved against Crossref or PubMed.
2. The returned title, author list, journal, year, volume and pages replaced
   whatever the lead claimed.
3. The abstract was read in full, and every number quoted anywhere in this
   repository was copied from it directly, with its units and its direction.
4. Where the abstract gave no number for a claim, the claim is written in words
   and the record's `effect_size` field says the abstract gave no figure.
5. Open-access status came from Unpaywall. Three records have a free full text;
   the rest are abstract-only here, and `full_text_access` records which.
6. `verification_status` is `verified_abstract` for all 44 records. Nothing in
   this repository is marked `verified_fulltext`, because no paywalled full text
   was read.

No value anywhere in the deck, the CSVs or the docs was estimated, interpolated
or carried over from a secondary source.

## Corrections to the source leads

| Lead as given | What checking found | Action |
|---|---|---|
"""


def search_methods():
    rows = []
    for s in SEARCHES:
        rows.append("| %s | %s | `%s` | %s | %s | %s |" % (
            s["sid"], s["db"], s["query"].replace("|", "/"),
            s["hits"], s["screened"], s["kept"]))
    corr = []
    for c in CORRECTIONS:
        corr.append("| %s | %s | %s |" % (
            c["lead"].replace("|", "/"),
            c["finding"].replace("|", "/"),
            c["action"].replace("|", "/")))
    text = (SEARCH_METHODS_HEAD + "\n".join(rows) + "\n"
            + SEARCH_METHODS_TAIL + "\n".join(corr) + "\n")
    write("docs/search-methods.md", text)


def main():
    rows = []
    for s in STUDIES:
        rows.append({k: s.get(k, "") for k in HEADER})
    import io
    sio = io.StringIO()
    w = csv.DictWriter(sio, fieldnames=HEADER, lineterminator="\n")
    w.writeheader()
    for r in rows:
        w.writerow(r)
    write("data/evidence.csv", sio.getvalue())

    sio = io.StringIO()
    w = csv.writer(sio, lineterminator="\n")
    w.writerow(["search_id", "date", "database", "query", "hits",
                "screened", "records_kept"])
    for q in SEARCHES:
        w.writerow([q["sid"], q["date"], q["db"], q["query"], q["hits"],
                    q["screened"], q["kept"]])
    w.writerow([])
    w.writerow(["lead_from_brief", "what_checking_found", "action_taken"])
    for c in CORRECTIONS:
        w.writerow([c["lead"], c["finding"], c["action"]])
    write("data/screening.csv", sio.getvalue())

    write("references.bib", bibtex())

    # Reading list with every route to a PDF.
    lines = ["# Reading list: how to get each paper",
             "",
             "Every record in this review, with each route to the full text. Checked",
             "against Unpaywall and PubMed Central on 2026-12-16. No PDF is stored in",
             "this repository; these are links to the publishers and to PubMed Central.",
             "",
             "If a paper is paywalled, try your institution's proxy, an interlibrary",
             "loan request, or write to the corresponding author. Do not use pirate",
             "mirrors.",
             "",
             "**Free full text right now: 3 of %d.** Everything else is paywalled." % len(STUDIES),
             "",
             "| # | Citation | Evidence | Access | Links |",
             "|---|---|---|---|---|"]
    for i, s in enumerate(sorted(STUDIES, key=lambda x: (x["year"], x["study_id"])), 1):
        lk = " · ".join("[%s](%s)" % (t, u) for t, u in links(s))
        lines.append("| %d | %s | %s | %s | %s |" % (
            i, citation(s).replace("|", "/"), s["evidence_level"],
            ACCESS_LABEL.get(s["full_text_access"], s["full_text_access"]), lk))
    lines += ["", "## Counts by evidence level", "",
              "| Evidence level | Records |", "|---|---|"]
    counts = {}
    for s in STUDIES:
        counts[s["evidence_level"]] = counts.get(s["evidence_level"], 0) + 1
    for k in sorted(counts, key=lambda x: -counts[x]):
        lines.append("| %s | %d |" % (k, counts[k]))
    lines += ["", "Rahim 1998 appears twice (the JCEM paper and its Growth Horm IGF Res",
              "supplement report) because both are cited; they describe the same 12",
              "subjects and are counted once in any statement about study numbers.", ""]
    write("docs/reading-list.md", "\n".join(lines))

    search_methods()

    print("\n%d records. By level:" % len(STUDIES))
    for k in sorted(counts, key=lambda x: -counts[x]):
        print("  %-16s %d" % (k, counts[k]))
    vs = {}
    for s in STUDIES:
        vs[s["verification_status"]] = vs.get(s["verification_status"], 0) + 1
    print("By verification:", vs)


if __name__ == "__main__":
    main()
