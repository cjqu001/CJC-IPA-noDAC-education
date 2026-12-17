# Receptor desensitisation: what the mechanism literature shows

Two different receptors, two different desensitisation stories. Every figure
below is from the cited abstract. Links in [reading-list.md](reading-list.md).

## Vocabulary, used consistently throughout this repository

| Term | Meaning as used here |
|---|---|
| **Tachyphylaxis** | A falling response to repeated doses over minutes to hours |
| **Homologous desensitisation** | Loss of response to the same agonist that caused it |
| **Heterologous desensitisation** | Loss of response to a different agonist |
| **Down-regulation** | A fall in receptor number, by internalisation or reduced synthesis |
| **Depletion** | A fall in releasable hormone, with the receptor intact |
| **Refractoriness** | An observed smaller response, cause not specified |

These are not interchangeable, and most "receptor fatigue" claims do not say
which one is meant. The distinction matters because depletion recovers with
time, down-regulation recovers with receptor synthesis, and the two have
different time courses.

## GHRH receptor (class B GPCR, Gs/cAMP)

**Bilezikjian 1986** (PMID 3009146) is the cleanest quantitative description.
Rat anterior pituitary cells exposed to 0.5 nM GRF:

| Exposure | GRF EC50 for GH release (pM) |
|---|---|
| Control | 9.2 ± 0.6 |
| 2 h | 24.8 ± 6 |
| 4 h | 46.2 ± 2.4 |
| 8 h | 154.7 ± 31 |

48% of binding sites were lost by 2 h, with maximum loss at 8 h. Kd was
unchanged, so this is loss of receptor *number*, not affinity. Both the EC50
shift and the binding loss reversed within 24 h — but cellular GH pools did not
fully recover in that window. Desensitisation and depletion are separable, and
they recover at different rates.

**Aleppo 1997** (PMID 9048609): 4 h of GHRH cut GHRH-receptor mRNA to 49 ± 4%
(0.1 nM) and 54 ± 11% (1 nM) of control (p < 0.05), and cut GHRH-stimulated cAMP
to 46% of control. Forskolin alone did the same to the mRNA (37 ± 6%), so the
transcriptional arm runs through cAMP. GH pretreatment did not.

**Hansen 2001** (PMID 11169166): dose-dependent desensitisation with reduced
efficacy and *unchanged potency*; GH release was more sensitive than the cAMP
response; surface receptor expression fell in whole cells only. The paper is
strictly homologous in the human-receptor cell line but mixed in rat pituitary
cells — species and system change the answer, which is a caution against
quoting any single in vitro result as "the" mechanism.

**Veyrat-Durebex 2005** (PMID 15499571): the human receptor internalises by a
clathrin-dependent route, the rat receptor by a caveolin-dependent route, and
surface receptor is maintained by *de novo synthesis* (plus recycling in
pituitary cells). The species difference in the route is a direct warning
against reading rat trafficking data as human.

**Rittmaster 1987** (PMID 2883595): a 5 h GHRH perifusion attenuated the
subsequent GHRH response to a similar degree whether or not somatostatin had
prevented the initial GH release. **Attenuation does not require the hormone to
have been secreted** — so it is not simply emptying the cell.

### In people

The human GHRH-receptor picture is set out in
[literature-review.md](literature-review.md) §2 and comes down to an exposure-
pattern distinction: continuous infusion blunts the next response markedly
(Gelato 1985, post-infusion bolus ΔGH 2.7 ± 0.9 versus 23 ± 3 ng/mL;
Hulse 1986, post-infusion bolus 4.4 ± 1.8 versus 10.3 ± 3.4), whereas 14 weeks to
16 weeks of intermittent GRF(1-29)-analogue dosing did not abolish the acute
response (Khorram 1997; Corpas 1992).

Vance 1986 (PMID 3080467) is the decisive dissociation: after a 6 h GHRH
infusion the response to a supramaximal GHRH bolus was reduced while the
response to insulin hypoglycaemia was **greater** than on control days. A
pituitary that still responds to a different stimulus is not depleted. That is
receptor-level, not store-level.

## Ghrelin receptor GHSR-1a (class A GPCR, Gq/PLC/Ca²⁺)

**Camiña 2004** (PMID 14576181): after agonist, the receptor leaves the plasma
membrane by 20 min and accumulates perinuclearly by 60 min; recycling is slow,
with surface binding back to control only **within 360 min**. This is a
transfected cell model stimulated with ghrelin, not ipamorelin, and not a
pituitary. The 360 min figure is recovery of surface binding in that model; it
is **not** a human washout time and is labelled as cellular evidence everywhere
it appears in this repository.

**Orkin 2003** (PMID 14669829): marked desensitisation of the calcium response
2–5 min after a first 10⁻⁷ M hexarelin dose in CHO cells expressing human
GHSR-1a. A second-messenger readout in a heterologous line, not GH release.

**Micic 2002** (PMID 12457451) is the human counterpart, n = 6: peak GH to
ghrelin was 39.9 ± 2.8 µg/L after saline, 19.8 ± 2.9 after GHRP-6 pretreatment
120 min earlier (significant), and 26.8 ± 4.7 after GHRH pretreatment (not
significant for the ghrelin response). Cross-desensitisation *within* the
ghrelin-receptor class is measurable at 2 h; across receptor classes it was not.

### Over weeks, in people

Hexarelin is the only ghrelin-receptor agonist with long human dosing data, and
it does attenuate — reversibly.

| Time point | GH AUC (µg/L/h), Rahim 1998, n = 12 |
|---|---|
| Week 0 | 19.1 ± 2.4 |
| Week 1 | 13.1 ± 2.3 |
| Week 4 | 12.3 ± 2.4 (p < 0.05) |
| Week 16 | 10.5 ± 1.8 (p < 0.01) |
| 4 weeks after stopping | 19.4 ± 3.7 (not different from week 0) |

Overall p = 0.0003. Rahim 1998b (PMID 10990150) is the supplement report of the
same 12 subjects and is counted once.

**Klinger 1996** (PMID 8766941) is the result that should govern interpretation.
Over 6–10 months of intranasal hexarelin in 7 children, the provoked GH peak fell
(intranasal bolus 70.6 ± 28.2 → 34.1 ± 15.7 at 7 days, p < 0.002; IV bolus
84.8 ± 52.5 → 19.8 ± 10.9, p < 0.05) while **growth velocity rose from 5.3 ± 0.9
to 7.4 ± 1.6 cm/year (p < 0.005)**. The stimulation-test peak and the clinical
outcome moved in opposite directions.

Against that, Ghigo 1996 found intermittent intranasal or oral hexarelin did not
lose the acute response over 8–15 days, and Jaffe 1993 found a 34 h continuous
GHRP-6 infusion *raised* integrated GH (2908 ± 450 versus 1374 ± 160) with pulse
frequency unchanged and interposed GHRH responses augmented. Bowers 1996
(PMID 8887169) reports that chronic dosing with GHRP-2 or GHRH converted an
additive combined response into a synergistic one, and that whether
desensitisation appeared depended in part on dose and frequency — but that
abstract gives no sample size and no statistics, so it is used as narrative only
and appears in no figure.

## What ipamorelin itself shows

- **Johansen 1999** (PMID 10373343), rats, 15 days three times daily: growth
  rate 42 µm/day on vehicle versus 44, 50 and 52 on treatment (p < 0.0001).
  After 15 days the GH response to an ipamorelin challenge was *marginally*
  reduced (p < 0.03), the response to GHRH was unchanged, pituitary GH content
  was unchanged and total IGF-I was unaffected.
- **Jiménez-Reina 2002** (Eur J Anat 6(1):37–45; companion histology
  PMID 12168778), rats, 21 days: chronic ipamorelin **raised** basal and
  stimulated in vitro GH release, whereas chronic GHRH desensitised it.
  Secretory granule volume density rose after either (p < 0.05) while basal
  intracellular GH content fell in both.
- **In humans: nothing.** No repeated-dose GH time course for ipamorelin exists.

## The synthesis

1. Both receptors desensitise in vitro, by different routes and on different
   time scales.
2. In people, **continuous** GHRH-receptor occupancy blunts the next response;
   **intermittent** dosing over weeks largely does not.
3. Ghrelin-receptor agonists attenuate the provoked GH peak over weeks in the
   one compound studied that long (hexarelin), and that attenuation reverses
   fully within four weeks of stopping.
4. The provoked peak is a poor proxy for the clinical outcome — Klinger 1996
   shows them moving in opposite directions.
5. For the two compounds this review is about, the human desensitisation data
   do not exist. Everything above is either a different molecule, a different
   species, or a cell line.
