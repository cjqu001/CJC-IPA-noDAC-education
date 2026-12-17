# Receptor fatigue, carbohydrate and the GH secretagogues

## Open the slides

- **[Verified literature review — 26 slides](https://cjqu001.github.io/CJC-IPA-noDAC-education/)** ([HTML source](index.html))
- **[Original literature-review notes — 28 slides](https://cjqu001.github.io/CJC-IPA-noDAC-education/original-notes.html)** ([HTML source](original-notes.html))

The second deck archives the original conversation before the Claude Code handoff. For current findings, consult the verified review and [corrections](docs/search-methods.md).

A verified literature review on **modified GRF(1-29)** (marketed as "CJC-1295
without DAC") and **ipamorelin**, delivered as a single-file, zero-dependency
16:9 HTML slide deck.

26 slides · 44 verified references · 12 inline SVG figures · no network calls at
runtime.

> **Education only.** This is an academic evidence synthesis. It is not medical
> advice and not a dosing guide: it contains no dose, no injection timing, no
> reconstitution instruction and no procurement information. Neither compound is
> approved by the FDA for any indication. See
> [docs/limitations.md](docs/limitations.md) before citing anything here.

![Title slide](assets/screenshot-title.png)

---

## Open it

**Desktop.** Download or clone the repository and double-click `index.html`.
It works straight from `file:///` — nothing to install, nothing to build, no
internet connection needed.

**Phone or tablet.** Open the published page (see *Deploy* below) and **turn the
device sideways**. The deck renders a fixed 1920 × 1080 stage scaled to fit, so
in narrow portrait the type becomes very small; the deck shows a rotate hint
when that happens.

**Presenting.** Press `F` for fullscreen, which hides every control.

### Keyboard

| Key | Does |
|---|---|
| `→` `↓` `Space` `PageDown` | Next slide |
| `←` `↑` `Backspace` `PageUp` | Previous slide |
| `Home` / `End` | First / last slide |
| `E` | Slide manager |
| `N` | Presenter notes |
| `F` | Fullscreen |
| `?` | Keyboard help |
| `Esc` | Close any overlay |

Swipe left and right works on touch screens. Every slide has presenter notes.

Every slide is linkable: `index.html#12` opens slide 12 directly, and the
address bar tracks the current slide as you move.

### Slide manager (`E`)

![Slide manager](assets/screenshot-manager.png)

Tick slides in or out to build a short version for a specific audience, add your
own text slide with **+ Slide**, then **Save** — the selection is stored in the
browser's `localStorage` and comes back on the next visit. **Reset** clears it
and restores all 26 slides. **Selection** replays only what you ticked; **All**
goes back to the full deck.

### Printing to PDF

`Ctrl+P` / `Cmd+P` gives one 16:9 slide per page with the chrome hidden. Set
margins to none and enable background graphics.

For an exact export:

```powershell
npm install --no-save puppeteer; node scripts/export-pdf.mjs
```

That writes `export/slides.pdf` (26 pages, 20 in × 11.25 in). Set
`PUPPETEER_EXECUTABLE_PATH` to an installed Chrome to skip the Chromium
download. The PDF is not committed.

---

## What is in the deck

![Two receptors, two signalling routes](assets/screenshot-pathways.png)

The review answers four questions and is explicit about which of them the
literature can actually answer.

1. **What are these two compounds?** Modified GRF(1-29) acts at the GHRH
   receptor; ipamorelin acts at the ghrelin receptor GHSR-1a. The deck separates
   them from **CJC-1295 *with* DAC**, which is a different molecule — its 5.8 to
   8.1 day half-life comes from a covalent albumin bond that the no-DAC form does
   not have.
2. **Does the GH response fade with repeated dosing?** Continuous GHRH exposure
   blunts the next response sharply; intermittent dosing over 14 to 16 weeks
   largely does not. Ghrelin-receptor agonists do attenuate over weeks — and
   fully recover within four weeks of stopping.
3. **Does carbohydrate change the response?** Oral glucose suppresses a
   GHRH-stimulated peak far more than a ghrelin-receptor-stimulated one
   (19.8 → 5.6 versus 62.6 → 38.4 µg/L in the one study that tested both).
4. **Does glycaemic index matter?** One human study has measured GH across a
   high-GI versus low-GI meal. It found no difference.

![A blunted provocative test is not a lost clinical effect](assets/screenshot-evidence.png)

**The headline finding is a negative one.** There is no published human study of
modified GRF(1-29) without DAC — no pharmacokinetics, no pharmacodynamics, no
repeated dosing. Ipamorelin has two human studies: one single-dose PK/PD study
and one randomised trial whose endpoint was missed (p = 0.15). Almost everything
asserted about these compounds is extrapolated from a different molecule, a
different species, or a cell line.

---

## Evidence and verification

Every record was resolved against PubMed or Crossref and every number was read
from the abstract on **16 December 2026**. Nothing was estimated or carried from
a secondary source.

| | |
|---|---|
| Records | 44, all `verified_abstract` |
| Direct human | 24 |
| Indirect human (ghrelin, not GH) | 3 |
| Animal | 7 |
| Cellular | 7 |
| Forensic / analytical | 2 |
| Review | 1 |
| Free full text available | 3 of 44 |

Checking the source leads turned up **8 corrections**, including a widely
circulated DOI for Valcavi 1994 that is actually the article's first page number,
and a DOI said to be on-topic that resolves to a paper about acromegaly
nutrition. All 8 are published in the deck and in
[docs/search-methods.md](docs/search-methods.md) rather than quietly fixed.

**Copyrighted PDFs are not committed.** [docs/reading-list.md](docs/reading-list.md)
links every paper to its best available source — PMC first, then the author
version, then the publisher's DOI, then PubMed.

---

## Repository layout

```
index.html                 the deck, self-contained, generated
data/evidence.csv          one row per study, 25 fields
data/screening.csv         what was screened and why it was kept or dropped
references.bib             BibTeX for all 44 records
docs/                      search methods, the full review, per-topic detail,
                           limitations, reading list, publication checklist
previews/                  three visual styles on four real slides
assets/                    screenshots used by this README
scripts/studies.py         the single source of truth: verified study data
scripts/build_data.py      -> CSVs, references.bib, reading list, search methods
scripts/figures.py         12 inline SVG figures
scripts/slides_content.py  slide copy and presenter notes
scripts/build_deck.py      -> index.html and the previews
scripts/validate.py        21 checks; CI runs the same ones
scripts/export-pdf.mjs     optional exact PDF export
scripts/screenshots.mjs    regenerates the README images
```

### Rebuilding

```powershell
python scripts/build_data.py; python scripts/build_deck.py; python scripts/validate.py
```

`validate.py` checks that the deck is self-contained, that every reference chip
resolves, that every evidence row carries a verification status, that no dosing
or procurement language crept in, and that a rebuild reproduces `index.html`
byte for byte. The GitHub Actions workflow runs the same checks and fails if the
committed build is stale.

---

## Three visual styles

| Swiss Modern (used) | Paper & Ink | Scientific Dark |
|---|---|---|
| ![](assets/preview-swiss-modern.png) | ![](assets/preview-paper-ink.png) | ![](assets/preview-scientific-dark.png) |

Open `previews/swiss-modern.html`, `previews/paper-ink.html` or
`previews/scientific-dark.html` to see four real slides in each.

---

## Deploy

The deck is static, so GitHub Pages serves it as-is. A repository can have its
own Pages site independently of any other repository you own.

1. Push to `main`.
2. **Settings → Pages → Build and deployment → Source: Deploy from a branch**,
   branch `main`, folder `/ (root)`, then **Save**.
3. Wait for the Pages deployment to finish, then open the URL and check it
   loads before telling anyone it is live.

With Pages on, the deck is served at
`https://cjqu001.github.io/CJC-IPA-noDAC-education/`, which is the link set in
the repository's About section.

---

## Licence and attribution

Code and content in this repository: MIT, see [LICENSE](LICENSE).

The presentation runtime follows the architecture and keyboard contract of
[robbertvanempel/slides](https://github.com/robbertvanempel/slides) by Robbert
van Empel, also MIT licensed. No code was copied verbatim — the deck here is
generated from scratch by the Python scripts in `scripts/`.

Abstracts and bibliographic material quoted here remain the copyright of their
publishers; only short excerpts and individual extracted values appear.

Author: Christian Joel Quinones, MD. Search date 16 December 2026. Version 1.0.
