# Limitations

Read this before citing anything in this repository.

## 1. Verification depth

All 44 records carry `verification_status = verified_abstract`. Every
bibliographic field and every number quoted anywhere in this repository was
read from the PubMed abstract on 16 December 2026. **No paywalled full text was
read.** Only 3 of the 44 records have a free full text (PMC3387415, PMC2386677,
PMC13322892); 39 are closed and one is a green open-access submitted version.

Consequences:

- Sample sizes, exact statistics and subgroup results that appear only in a
  paper's tables are **absent** here. Where an abstract gave no figure, the
  evidence table says so in `effect_size` and the claim is written in words.
- Methodological details that would change interpretation — randomisation
  quality, blinding, assay used, washout length — are mostly unassessed.
- No risk-of-bias instrument was applied. This is a structured narrative
  synthesis, not a systematic review, and it should not be cited as one.

## 2. Search limitations

- PubMed only for discovery, plus Crossref and Unpaywall for resolution. No
  Embase, no Web of Science, no Scopus, no CENTRAL, no trial registries beyond
  what PubMed indexes, no grey literature, no hand-searching of reference lists,
  no contact with authors.
- Three of the broad searches were screened only to the top 25 by relevance
  (S1, 574 hits; S3, 748 hits; S4, 73 hits; S14, 38 hits). **Relevant papers
  below that cut-off were not seen.**
- Records without a retrievable English abstract were excluded, which biases
  against older and non-English work in a field whose key GHRH papers date from
  the 1980s.
- Search hit counts are a snapshot and will drift.

## 3. Evidence-level limitations

Of 44 records: 24 direct human, 3 indirect human (ghrelin rather than GH), 7
animal, 7 cellular, 2 forensic/analytical, 1 narrative review.

The direct-human count is misleading if read as evidence about the two compounds
in question:

- **Modified GRF(1-29) without DAC: zero human studies.** Not one. The human
  GRF-pathway data come from GHRH(1-44) infusions, GHRH(1-29),
  [Nle27]GHRH(1-29)NH2, or CJC-1295 **with** DAC — four different molecules with
  four different kinetics.
- **Ipamorelin: two human studies.** One single-dose IV PK/PD study in 40 healthy
  men (Gobburu 1999) and one randomised trial with a gastrointestinal endpoint
  that was not met (Beck 2014, p = 0.15). No repeated-dose GH time course exists.
- **The combination: zero studies.** No record in this evidence base administered
  both compounds.

Most of the desensitisation evidence is hexarelin, GHRP-6 or GHRP-2 — ghrelin-
receptor agonists, but not ipamorelin, and ipamorelin's defining property is its
selectivity relative to exactly those peptides (Raun 1998).

## 4. Species and system limitations

- Veyrat-Durebex 2005 found the human GHRH receptor internalises by a
  clathrin-dependent route and the rat receptor by a caveolin-dependent route.
  Rat trafficking data cannot be read as human.
- Hansen 2001 found its own result differed between a human-receptor cell line
  and rat pituitary cells.
- Camiña 2004's 360-minute surface-binding recovery is ghrelin at a transfected
  GHSR-1a in a non-pituitary cell line. It is **not** an ipamorelin washout time,
  and it is labelled as cellular evidence wherever it appears.
- Gray 2013 is horses. Johansen 1999 and Jiménez-Reina 2002 are rats, and the two
  rat studies point in **opposite** directions on whether chronic ipamorelin
  blunts or enhances subsequent pituitary GH release.

## 5. Endpoint limitations

The provoked GH peak from a stimulation test is the endpoint in most of the
desensitisation literature, and it is a poor proxy for anything clinical.
Klinger 1996 is the clearest demonstration: the provoked peak halved while growth
velocity rose from 5.3 to 7.4 cm/year. A falling stimulation-test response and a
worsening clinical outcome are not the same finding.

No study in this evidence base measured body composition, strength, injury
recovery, sleep, or any performance outcome for either compound.

## 6. Product-identity limitations

Gajda 2019 (PMID 30136411) found an extra N-terminal glycine on **every**
preparation examined, modified GRF(1-29) and ipamorelin included. Henninge 2010
(PMID 21204297) identified the marketed CJC-1295 peptide in a seized
preparation. Even where the pharmacology were known, the material in circulation
is not reliably the peptide named on the label, so pharmacological inference
about "what the compound does" does not necessarily describe what is in a vial.

## 7. Scope limitations of this repository

- **This is an academic evidence synthesis, not a dosing guide.** It contains no
  dose, no injection timing, no reconstitution instruction, no cycle structure
  and no procurement information, by design.
- Neither compound is approved by the FDA for any indication. Both fall under
  section S2 of the WADA Prohibited List (growth hormone releasing factors and
  GH secretagogues) — a regulatory document, not a record in this evidence base;
  check the current list directly rather than relying on this sentence.
- Nothing here is medical advice, and nothing here should be read as implying
  that use is safe, effective or lawful in any jurisdiction.
- One author, one verification pass. No second reviewer checked the extraction,
  which is the standard safeguard against single-reader error in a review of this
  kind.

## 8. What would raise the evidence grade

1. Full-text retrieval for the 39 closed records, and re-extraction of every
   number from the tables rather than the abstracts.
2. A second independent extractor and a reconciliation pass.
3. Embase and CENTRAL searches, plus reference-list hand-searching.
4. A formal risk-of-bias assessment (Cochrane RoB 2 for the trials, SYRCLE for
   the animal work).
5. The study that does not exist: a randomised, repeated-dose human trial of
   modified GRF(1-29) without DAC, with and without ipamorelin, with serial GH
   sampling and a clinical endpoint.
