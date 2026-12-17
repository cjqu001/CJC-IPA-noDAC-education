# Search methods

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
| S1 | PubMed | `("growth hormone-releasing hormone" OR GHRH OR "modified GRF") AND (desensitization OR tachyphylaxis OR refractory OR pulsatile)` | 574 | top 25 by relevance | 8 |
| S2 | PubMed | `("ghrelin receptor" OR "GHSR-1a" OR ipamorelin OR GHRP) AND (internalization OR desensitization OR "repeated dosing")` | 49 | all 49 titles, top 25 in detail | 6 |
| S3 | PubMed | `("oral glucose" OR carbohydrate OR OGTT) AND (GH OR "growth hormone") AND (GHRH OR secretagogue OR rebound)` | 748 | top 25 by relevance | 0 |
| S4 | PubMed | `("glycemic index" OR "glycaemic index" OR "glycemic load") AND ("growth hormone" OR ghrelin)` | 73 | top 25 by relevance | 1 |
| S5 | PubMed | `("CJC-1295" AND "without DAC") OR "modified GRF(1-29)"` | 3 | all 3 | 2 |
| S6 | PubMed | `ipamorelin` | 55 | all 55 titles | 7 |
| S7 | PubMed | `"CJC-1295"` | 35 | all 35 titles | 4 |
| S8 | PubMed | `ipamorelin AND humans[MeSH]` | 30 | all 30 titles | 2 |
| S9 | PubMed | `(hexarelin OR "GHRP-6" OR "GH-releasing peptide" OR ghrelin) AND "oral glucose" AND "growth hormone" AND (response OR inhibit*)` | 27 | all 27 titles | 2 |
| S10 | PubMed | `hexarelin AND (long-term OR chronic) AND humans[MeSH]` | 19 | all 19 titles | 4 |
| S11 | PubMed | `"growth hormone-releasing hormone receptor" AND (internalization OR down-regulation OR desensitization)` | 12 | all 12 titles | 3 |
| S12 | PubMed | `("glycemic index"[Title/Abstract]) AND "growth hormone"[Title/Abstract]` | 3 | all 3 | 1 |
| S13 | PubMed | `"glycemic index" AND ("growth hormone response" OR "GH response" OR "GH secretion")` | 2 | all 2 | 1 |
| S14 | PubMed | `("GHRH(1-29)" OR sermorelin OR "GRF 1-29") AND (twice daily OR "14 days" OR months) AND humans[MeSH]` | 38 | top 25 by relevance | 2 |
| S15 | PubMed | `Rittmaster RS[Author] AND "growth hormone-releasing hormone"` | 3 | all 3 | 1 |
| S16 | PubMed | `GRF(1-29) AND (albumin OR "dipeptidylpeptidase" OR analog) AND (half-life OR stability)` | 14 | all 14 titles | 1 |
| S17 | Crossref and Unpaywall | `DOI resolution and open-access status for every record kept` | 38 | 38 DOIs | 38 |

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
| PMID 7962288 cited with DOI 10.1210/jcem.79.4.1152 | Wrong DOI. The paper is real (Valcavi 1994) but its registered DOI is 10.1210/jcem.79.4.7962288. The 1152 form is the first page number, not a DOI. | Corrected in references.bib and on the slides. |
| DOI 10.1210/jendso/bvaf195 listed as contemporary literature on this topic | The DOI resolves, but to Milioto et al, 'Impact of Nutrition on Somatotroph Axis: A Potential Role in Acromegaly and Its Cardiovascular Risk?', J Endocr Soc, published 2025-11-28. It is a narrative review about diet and the GH/IGF-1 axis in acromegaly. It is not about GH secretagogues, desensitisation or dosing. | Excluded as off-topic. Not cited on any slide. |
| PMID 3091629 described as showing 'day/night and serial response differences' | Confirmed, with an important qualifier the lead omitted: the day-versus-night GH area response did not differ (6095 vs 6506 ng/min/mL, NS). What differed was the response to individual successive pulses. | Slide states both results. |
| PMID 14576181 as evidence about ipamorelin washout | The paper studies ghrelin at a transfected GHSR-1a in a cell line. The 360 min figure is recovery of surface binding in that model. It is not an ipamorelin washout time and not a human measurement. | Charted as cellular evidence only, with the restriction printed on the slide. |
| PMID 16352683 as CJC-1295 evidence | Confirmed, and it is the DAC-bearing compound. The 5.8-8.1 day half-life comes from covalent albumin binding, which modified GRF(1-29) without DAC does not have. | Labelled 'WITH DAC' everywhere it appears. |
| 'Rittmaster et al, ~1987' listed as an unidentified GHRH desensitisation source | Identified as Rittmaster RS, Loriaux DL, Merriam GR, Neuroendocrinology 1987;45(2):118-122, PMID 2883595, DOI 10.1159/000124713. | Added as a verified record. |
| eurjanat.com paper on chronic ipamorelin in rats | Real: Jimenez-Reina et al, Eur J Anat 2002;6(1):37-45. Young female rats, 21 days. It has no DOI and no PubMed record. A companion paper in Histol Histopathol (PMID 12168778) reports the somatotroph histology from the same model. | Both added, marked as animal evidence; the species and in vitro readout are stated. |
| DOI 10.3389/fendo.2026.1822475 | Confirmed. Dominikowski et al, Front Endocrinol 2026;17:1822475, published 2026-06-18, CC BY, PMC13322892. | Cited as a review and linked to its free PDF. |
