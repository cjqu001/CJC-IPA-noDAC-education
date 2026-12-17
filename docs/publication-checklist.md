# Publication checklist

Run before sharing the deck or pushing a new version. Tick each line against the
current build, not against memory.

## Evidence integrity

- [x] Every number in the deck traces to a record in `data/evidence.csv`.
- [x] Every record's bibliographic fields were resolved against PubMed or
      Crossref, not copied from the source lead.
- [x] `verification_status` is set for all 44 records (`verified_abstract`).
- [x] Where an abstract gave no figure, no figure is quoted — the claim is in
      words and `effect_size` says the abstract was silent.
- [x] No value is estimated, interpolated or carried from a secondary source.
- [x] Schematic curves are stamped **SCHEMATIC** and are not presented as data.
      (`figures.py`: `ipacurve`, `timing`.)
- [x] Unverified estimates are not drawn as empirical charts anywhere.
- [x] Corrections to the source leads are published, not quietly fixed:
      8 entries, slide `corrections` and
      [search-methods.md](search-methods.md).
- [x] The DAC distinction is labelled on every slide where the DAC compound
      appears.

## Scope and safety

- [x] No dose, injection timing, reconstitution, cycle or procurement
      information anywhere in the repository.
- [x] No personalised medical advice; education-only disclaimer on the deck and
      in the README.
- [x] Approval and prohibited-list status stated.
- [x] No patient information and no personally identifying content.
- [x] No supplier names or pricing.
- [x] Copyrighted PDFs are **not** committed; the repository links out instead
      (`docs/reading-list.md`).
- [x] Quotations are short excerpts only.

## Build and runtime

- [x] `index.html` is a single self-contained file — CSS and JS inline.
- [x] Zero external network requests at runtime; verified in the browser with
      the network panel: 0 requests beyond the document itself.
- [x] No CDN, no web fonts, no analytics, no trackers.
- [x] Opens from `file:///` as well as over HTTP.
- [x] Console is clean: no errors, no warnings.
- [x] All 26 slides fit the 1920 × 1080 stage with no overflow (measured
      `scrollHeight` ≤ 1080 on every slide).
- [x] Scale-to-fit verified at 1920 × 1080 (scale 1.0) and 375 × 812
      (scale 0.195) with no horizontal overflow.
- [x] Narrow portrait shows the rotate hint; it is hidden in print.
- [x] Keyboard contract works: arrows, Space, PageUp/PageDown, Home, End, `E`,
      `F`, `N`, `?`, Esc.
- [x] Touch swipe navigates.
- [x] Slide manager opens with a row per slide and All / Selection / + Slide /
      Save / Reset / Close.
- [x] Selection persists to `localStorage` and restores after reload; Reset
      clears the keys and returns the deck to 26 slides.
- [x] Reference chips jump to the right bibliography entry and highlight it.
- [x] Deep links work: loading `index.html#12` opens slide 12 on a cold load.
- [x] `@media print` emits one 16:9 slide per page and hides all chrome.
- [x] `prefers-reduced-motion` respected.

## Content

- [x] 26 slides, more than the 18-slide minimum.
- [x] Every slide carries presenter notes.
- [x] 44 bibliography entries, each with a resolvable link.
- [x] 91 reference chips, every one resolving to a known `study_id` — the build
      fails loudly on an unknown id.
- [x] 12 inline SVG figures, each with labelled axes and units where it plots
      data.
- [x] Evidence level is visible on every claim that rests on animal or cellular
      work.

## Done since the first pass

- [x] Screenshots regenerated from the built deck (`scripts/screenshots.mjs`).

## Not yet done

- [x] PDF export runs: `node scripts/export-pdf.mjs` produced a 26-page
      20 in x 11.25 in PDF with no console errors and no external requests.
- [ ] GitHub Pages is not enabled, so
      `https://cjqu001.github.io/CJC-IPA-noDAC-education/` returns 404. The
      repository's About link points there and will work once Pages is on.
- [ ] No second reviewer has checked the extraction.

## Before any push

- [ ] `git log` shows no institutional email address — commits use the GitHub
      no-reply form.
- [ ] `git status` shows nothing unexpected staged; `__pycache__` is ignored.
- [ ] The live URL was actually opened and checked after deployment. Do not
      claim a successful deployment without that.
