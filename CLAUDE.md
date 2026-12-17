# CLAUDE.md — GH Secretagogue Evidence Slides

> Build a **slide-first, evidence-led, static HTML research presentation** modeled on the architecture and visual workflow of https://github.com/robbertvanempel/slides. This project is a literature review on modified GRF(1–29) (often marketed as “CJC-1295 without DAC”) and ipamorelin. The primary output is a beautiful, academically rigorous, browser-viewable presentation, not merely a collection of Markdown pages.

## 0. First action: inspect the reference project

Before making design decisions, inspect the current repository at https://github.com/robbertvanempel/slides, starting with its `README.md` and `SKILL.md`; load `STYLE_PRESETS.md`, `html-template.md`, `viewport-base.css`, `presenter-runtime.md`, `animation-patterns.md`, and `bold-template-pack/` selectively. Reuse its **ideas and workflow**, not its name, branding, or source code wholesale. Check the license for any code actually copied; preserve required attribution. If network access fails, implement the functional equivalent described below. The reference repository is a **Codex/agent skill for generating HTML slide decks** rather than a traditional slideshow website. Our goal is to create a scientific presentation with the same single-file HTML, visual-style exploration, fixed slide ratio, and presenter experience. Maintain compatibility with Claude Code.

## 1. Non-negotiable end product

Deliver an actual working repository containing:

- `index.html`: **fully populated initial literature-review slide deck**, opening in any modern browser without a server, build step, or account; self-contained where feasible (inline CSS/JS; local images only if necessary).
- Fixed **16:9** slides; responsive scale-to-fit on desktop, tablets and iPhone browsers, maintaining readability; no sideways scroll. Design for 1920×1080 and smaller viewports.
- Keyboard controls: Left/Right, Up/Down, Space, Page Up/Down, Home/End; `F` fullscreen; `E` opens slide manager; number/jump navigation. Touch controls/swipe for mobile, accessible buttons and reduced-motion support.
- Presenter control menu inspired by reference project: all/selected slides, title overview, visibility toggles, add simple text slide, delete local slide, localStorage persistence, reset to source. Never silently overwrite Git-tracked files from a browser.
- At least **18 substantive slides** with clearly labeled source references, informative charts, timelines, evidence-level badges, research gaps, and limitations. Each slide should present one clear take-home claim with source references and no invented data.
- A distinct **research dashboard/landing slide** with title, study scope, navigation, number of included verified studies, and last literature-search date. Do not fabricate counts; calculate them from verified bibliography or label 'verification pending'.
- Presenter notes for each slide: key findings, study design, population, limitations, and hyperlinks to PMID/DOI/full text; show them in an optional notes pane. All scientific claims and figures must be sourced.
- Export to printable PDF with browser print stylesheet (`@media print` one 16:9 slide per page) and a documented optional free Playwright command. Preserve citations in PDF.
- Zero subscription services, no remote trackers, no external JS/CDN dependencies at runtime; GitHub Pages deployable.
- Full `README.md`, `CLAUDE.md`, `LICENSE`, `.gitignore`, `references.bib`, `data/evidence.csv`, source Markdown, and CI to check broken internal links/required content where practical.

## 2. Visual direction

Use the reference project’s **show-don't-tell** visual discovery model. Generate 3 local HTML previews in `previews/` before final styling: (A) Swiss Modern/medical-journal minimal, (B) Paper & Ink/editorial academic, (C) dark high-contrast scientific dashboard. Each preview must be runnable locally, with realistic slide content. If user is absent for interactive selection, proceed with A, and make one centralized CSS theme switch easy to change.

Use restrained typography, credible data visualization, whitespace, dark text on light background by default, restrained accent colors, and no generic purple-gradient tech design. Charts should have labeled axes, units and linked sources. Use inline SVG for receptor diagrams, GH curves, timing windows, and study-quality matrices. **Do not turn unverified estimates into charts that look empirical.** For illustrative curves, label prominently *schematic, not measured data*.

Create content visuals for: GHRHR versus GHSR-1a pathways; homologous desensitization vs pituitary refractoriness; receptor internalization versus clinical tolerance; study-design pyramid; glucose→GH response timeline with explicit study-by-study contrasts; glucose versus GI versus glycemic load; literature evidence map.

## 3. Evidence and research scope

Review four questions:

1. **Acute and chronic receptor fatigability:** GHRHR and GHSR-1a desensitization, internalization, recycling, repeated-stimulus response, tachyphylaxis; distinguish cell observations from human longitudinal response.
2. **Compound identity and kinetics:** original DAC-containing CJC-1295 vs modified GRF(1–29) *without DAC*, plus ipamorelin PK/PD; do not generalize DAC data to non-DAC formulations.
3. **Carbohydrate-related GH blunting:** human oral glucose load experiments and GHRH-induced GH responses, somatostatin/ghrelin/insulin hypotheses, early suppression versus later rebound, exact timing and heterogeneity.
4. **Glycemic index:** direct GH studies versus indirect glucose, insulin or ghrelin studies; distinguish GI from carbohydrate dose and glycemic load. **No validated GI-dependent fasting or dosing window can be asserted from indirect evidence.**

### Scientific safeguards

- This is an academic evidence synthesis, **not a dosing guide**. Do not recommend injection timing, dose, reconstitution, personal use, or compound procurement.
- Before publishing any numerical value, confirm from the original abstract or full text. Verify authors, titles, journal, publication year, DOI, PMID, n, dose/challenge, time points, units, peak vs AUC, comparators, statistical significance and limitations. Do not invent values. Track `verification_status` = `verified_fulltext`, `verified_abstract`, `unverified`, `excluded`.
- Separate **direct human compound studies**, **human analog studies**, **animal**, **in vitro**, **review** and **mechanistic hypothesis**. Distinguish GH pulse height from pituitary receptor occupancy, receptor recycling, and chronic tolerance.
- Explicitly flag the absence of controlled human evidence, where applicable. Describe search coverage and its date; don't claim a systematic review absent a prospective protocol and systematic screening.
- Use PubMed, Crossref, journals, and open-access sources. Quote only short excerpts; link out for full texts, do not commit copyrighted PDFs. No patient information or personally identifying content.
- If a study or bibliographic field cannot be verified, keep it in a `pending verification` section and exclude it from quantitative graphics and verified study counts.

## 4. Initial source leads (from prior review; independently reverify)

These are **candidates**, not already-verified citations. Retrieve exact bibliographic metadata and correct erroneous claims before publication.

| Topic | Source lead | Initial point to check |
|---|---|---|
| Continuous GHRH/refractoriness | PMID 3924946; DOI `10.1210/jcem-61-2-223` | 1985 human infusion; GH rise then attenuated challenge response |
| GHRH-specific refractoriness | PMID 3080467; DOI `10.1210/jcem-62-3-591` | Response to GHRH versus insulin hypoglycemia |
| Pulsatile GHRH/diurnal effects | PMID 3091629 | Day/night and serial response differences |
| Cellular GHSR endocytosis | PMID 14576181; DOI `10.1210/en.2003-0974` | Cell-model receptor internalization and recovery; do **not** treat as human ipamorelin washout |
| GHRP/ghrelin cross-desensitization | PMID 12457451; DOI `10.1530/eje.0.1470761` | Human challenge study involving related GHSR agonists |
| Ipamorelin pharmacology | PMID 9849822; DOI `10.1530/eje.0.1390552` | Preclinical selectivity |
| Ipamorelin human PK/PD | PMID 10496658; DOI `10.1023/A:1018955126402` | Single-exposure GH time course; not a repeated-dose study |
| Long-acting CJC (WITH DAC) | PMID 16352683; DOI `10.1210/jc.2005-1536` | Distinguish from non-DAC modified GRF |
| Glucose blunts GHRH response | PMID 6439436; DOI `10.1111/j.1365-2265.1984.tb03235.x` | 75 g oral glucose and subsequent GHRH stimulation |
| Glucose/GHRH response | PMID 3919046 | Human comparison; verify units, challenge and statistics |
| Glucose timing | PMID 7962288; DOI `10.1210/jcem.79.4.1152` | 30/60/120/180-minute challenge contrasts; heterogeneous protocol |
| Late rebound following glucose | PMID 2114240; DOI `10.1111/j.1365-2265.1990.tb00895.x` | GHRH response at 3.5 h, confirm experimental context |
| Dense glucose/GH sampling | PMCID PMC3387415 | Glucose GH nadir and rebound in men |
| GI vs glucose, insulin and ghrelin | PMID 18957972 | Matched high-/low-GI diets; ghrelin not equivalent to GH |
| Macronutrients and ghrelin | PMCID PMC2386677 | Carb/protein/fat challenge; measured ghrelin, not direct GH secretagogue responsiveness |
| Postprandial ghrelin | PMID 16508254 | Meal composition and acyl-ghrelin dynamics |
| Other GHRH desensitization | Rittmaster et al., ~1987 | Identify accurate source |
| Chronic ipamorelin in rats | `https://eurjanat.com/v1/journal/paper.php?id=02010037` | Check original data, species and exposure |
| Contemporary literature | DOI `10.3389/fendo.2026.1822475`; DOI `10.1210/jendso/bvaf195` | Verify existence, dates, scope and conclusions |

Initial search strings to refine and save in `docs/search-methods.md`:

```text
("growth hormone-releasing hormone" OR GHRH OR modified GRF) AND (desensitization OR tachyphylaxis OR refractory OR pulsatile)
(ghrelin receptor OR GHSR-1a OR ipamorelin OR GHRP) AND (internalization OR desensitization OR repeated dosing)
(oral glucose OR carbohydrate OR OGTT) AND (GH OR growth hormone) AND (GHRH OR secretagogue OR rebound)
("glycemic index" OR "glycaemic index" OR "glycemic load") AND ("growth hormone" OR ghrelin)
("CJC-1295" AND "without DAC") OR "modified GRF(1-29)"
```

## 5. Required slide sequence (minimum viable initial deck)

1. Title & scope / last search date.
2. Clinical relevance, limits of evidence and nomenclature.
3. Research questions / methods / inclusion boundaries.
4. GHRHR vs GHSR-1a signaling pathway diagram.
5. DAC vs non-DAC compound identity.
6. Ipamorelin single-dose kinetics and limits.
7. Desensitization definitions: receptor, somatotroph, feedback.
8. Continuous GHRH infusion human evidence.
9. Pulsatile GHRH & diurnal variation.
10. GHSR cellular trafficking (mechanistic evidence).
11. Repeated secretagogue stimulation: human analog vs animal vs cell.
12. Receptor-fatigability verdict + uncertainty matrix.
13. Oral glucose and spontaneous GH suppression.
14. Oral glucose and GHRH challenge studies.
15. Time-response comparison with separate protocol lanes (not an invented universal curve).
16. Late rebound/augmented challenge response and caveats.
17. GI versus glycemic load vs macronutrient effects on glucose/insulin/ghrelin.
18. GI-to-GH direct evidence gap.
19. Clinical interpretation: what **cannot** be inferred about dosing or meal timing.
20. Evidence inventory & research gaps.
21. Future study design (study proposal, not a treatment protocol).
22. Key findings, bibliography and reproducibility.

For each slide, provide 1–3 clickable numbered reference IDs, contextual notes, study design, and a compact claim-strength badge (direct human/indirect human/animal/cellular/hypothesis). Use links to anchored references at the end and to PubMed/DOI where available. Avoid clutter: split any overfull slide.

## 6. Repository specification

```text
gh-secretagogue-evidence-slides/
├── CLAUDE.md                    # this file; source of truth for agent
├── README.md                    # screenshots, browser/phone instructions, deployment
├── index.html                   # fully working slide presentation
├── LICENSE
├── .gitignore
├── references.bib               # verified bibliographic records only
├── data/
│   ├── evidence.csv             # normalized extraction table
│   └── screening.csv            # included/excluded and verification state
├── docs/
│   ├── search-methods.md
│   ├── literature-review.md
│   ├── receptor-desensitization.md
│   ├── glucose-and-gh.md
│   ├── glycemic-index.md
│   ├── limitations.md
│   └── publication-checklist.md
├── previews/
│   ├── swiss-modern.html
│   ├── paper-ink.html
│   └── scientific-dark.html
├── assets/                      # only local/openly licensed assets, if needed
├── scripts/
│   └── export-pdf.mjs           # optional Playwright based PDF helper
└── .github/workflows/
    └── validate.yml             # check required files, links, HTML basics
```

Evidence CSV header:

```csv
study_id,title,authors,year,doi,pmid,pmcid,url,compound,receptor,evidence_level,organism,n,design,intervention,comparator,challenge_timing,outcome,units,effect_size,p_value,limitations,verification_status,full_text_access,extraction_notes
```

Data and slides should be consistent. Prefer a small `data/studies.json` generated from the evidence file when that helps the self-contained HTML build; never require a server or `fetch()` at runtime for local viewing. `index.html` should embed finalized data so `file:///` viewing works.

## 7. Build workflow: execute, don't merely outline

1. Inspect reference repo; summarize which patterns are adopted and any licensing considerations in README.
2. Create 3 design previews. Continue with Swiss Modern if no user selection is available.
3. Verify the source leads and perform an updated literature search; log method and dates. Do not block development on unavailable full texts: mark as pending.
4. Write evidence CSV + BibTeX; keep uncertain numerical values off visual charts.
5. Create actual HTML deck with at least 18 substantive slides and runtime controls. Embed speaker notes, cited references and accessibility features.
6. Confirm opening via `file:///` and/or local HTTP; test keyboard, swipe, resize, menu, PDF print and links. Use Playwright/screenshots if installed. Check iPhone-sized 390×844 CSS viewport and desktop 1920×1080.
7. Create screenshots and include one in README. Validate total slide count and that every empirical claim carries a reference.
8. Commit locally with clear messages. If GitHub CLI `gh` is authenticated and user authorized publishing, create a **new** public repository and enable GitHub Pages for the `main` branch root. Otherwise, write exact `gh repo create ... --public --source . --push` and GitHub Pages steps in README. Do not publish without authorization.
9. Report what works and which studies remain unverified. Do not claim successful deployment without checking the live URL.

### Acceptance criteria

- Opening `index.html` directly is a complete slideshow, not a placeholder.
- Looks like a polished research talk inspired by `robbertvanempel/slides` and readable on desktop and phone.
- All 4 research questions addressed; at least 18 completed slides with links to evidence and limitations.
- Navigation, fullscreen, edit menu, local persistence, mobile touch, print CSS tested.
- No paid services or runtime dependencies; accessible via GitHub Pages once deployed.
- Scientific accuracy prioritized over aesthetics: verify claims, mark uncertainty and do not imply clinical guidance.

## 8. Starter instruction for Claude Code

> Read `CLAUDE.md` fully. Inspect `https://github.com/robbertvanempel/slides` and take inspiration from its skill workflow, visual presets, zero-dependency HTML output, responsive 16:9 canvas, and presenter controls. Build the **actual initial GH secretagogue literature presentation** and its research data repository now, following the source-verification policy. Do not stop after creating a plan or empty scaffold. Use Swiss Modern if no theme is chosen. Run checks and show the working `index.html`. Do not push to GitHub until explicitly authorized.
