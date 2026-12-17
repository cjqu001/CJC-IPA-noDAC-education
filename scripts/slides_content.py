# -*- coding: utf-8 -*-
"""Slide content for the GH-secretagogue evidence deck.

Every number on a slide is quoted from `scripts/studies.py`, which in turn was
checked against the published abstract. Where a figure is drawn rather than
tabulated, the drawing carries the units and the study it came from, or it is
stamped SCHEMATIC.

`refs` holds study_id values; build_deck.py turns them into the numbers shown
on the slide and into the links in the bibliography.
"""

SCOPE = dict(
    title="Receptor fatigue, carbohydrate and the GH secretagogues",
    subtitle="Modified GRF(1-29) (sold as “CJC-1295 without DAC”) and ipamorelin: what the human literature does and does not establish",
    author="Christian Joel Quinones, MD",
    search_date="16 December 2026",
    version="1.0",
)

SLIDES = [

# 1 ---------------------------------------------------------------------
dict(
    id="title", kicker="Evidence review", title="TITLE",
    layout="title", badge=None,
    claim="",
    body="",
    refs=[],
    notes="Opening slide. State the two compounds by their pharmacological names, not their market names, and say up front that this is an evidence synthesis and not a dosing guide. The last literature search date is on the slide because every count in this deck is only true as of that date.",
),

# 2 ---------------------------------------------------------------------
dict(
    id="relevance", kicker="01 / Why this review", title="Patients ask about these two compounds. The literature barely covers them.",
    badge="direct human",
    claim="Both compounds are widely self-administered, and the entire human evidence base for either molecule is two studies.",
    body="""
<div class="cols-2">
  <div>
    <h3>What exists in humans</h3>
    <ul class="tight">
      <li><b>Ipamorelin:</b> one single-exposure PK/PD study in 40 healthy men <span class="r">{r:gobburu1999}</span>, and one phase 2 trial in 114 post-operative patients that missed its endpoint <span class="r">{r:beck2014}</span>.</li>
      <li><b>Modified GRF(1-29) without DAC:</b> <b>no human study at all.</b> Not one pharmacokinetic study, not one GH time course, not one trial.</li>
    </ul>
    <h3>What gets cited instead</h3>
    <ul class="tight">
      <li>CJC-1295 <b>with</b> DAC, a different molecule with a 5.8&ndash;8.1 day half-life <span class="r">{r:teichman2006}</span>.</li>
      <li>Older GHRH-infusion physiology from the 1980s <span class="r">{r:gelato1985} {r:vance1986}</span>.</li>
      <li>Hexarelin and GHRP-6, which are different secretagogues <span class="r">{r:maccario1995} {r:rahim1998}</span>.</li>
    </ul>
  </div>
  <div>
    <div class="callout">
      <div class="callout-k">The substitution problem</div>
      <p>Every practical claim made for these two compounds &mdash; how often to inject, how long the receptor needs to recover, whether to fast first &mdash; is built from data on a <b>different molecule</b>, in a <b>different species</b>, or at a <b>different receptor</b>.</p>
      <p>This review keeps those categories apart and reports what is left.</p>
    </div>
    <p class="fine">A 2026 narrative review in Frontiers in Endocrinology reaches the same conclusion and names both compounds among those most often self-administered <span class="r">{r:dominikowski2026}</span>.</p>
  </div>
</div>
""",
    notes="The point of this slide is the asymmetry. Ipamorelin has two human studies and modified GRF(1-29) without DAC has none. Everything downstream follows from that. If a listener takes one thing from the talk, it is that the confident numbers circulating about these compounds are borrowed from other molecules.",
),

# 3 ---------------------------------------------------------------------
dict(
    id="nomenclature", dense=True, kicker="02 / Nomenclature", title="Four names, three molecules, one source of confusion",
    badge="definitions",
    claim="“CJC-1295” names two different molecules in the literature and in the market. Mixing them up is the single commonest error in this field.",
    body="""
<table class="grid">
<thead><tr><th>What people say</th><th>What the molecule is</th><th>Human evidence</th></tr></thead>
<tbody>
<tr><td><b>CJC-1295 with DAC</b><br><span class="fine">CJC-1295, DAC:GRF</span></td>
    <td>Tetrasubstituted hGRF(1-29) carrying an N&epsilon;-3-maleimidopropionamide lysine at the C terminus, which binds covalently to Cys34 of serum albumin <span class="r">{r:jette2005}</span></td>
    <td>Two randomised placebo-controlled trials; half-life 5.8&ndash;8.1 days <span class="r">{r:teichman2006}</span>, pulsatility preserved at one week <span class="r">{r:ionescu2006}</span></td></tr>
<tr class="hot"><td><b>CJC-1295 without DAC</b><br><span class="fine">modified GRF(1-29), mod GRF, sermorelin-like</span></td>
    <td>The same substituted GRF(1-29) backbone <b>without</b> the maleimide group, so it cannot bind albumin</td>
    <td><b>None.</b> No PK study, no GH time course, no trial</td></tr>
<tr><td><b>Sermorelin</b></td>
    <td>Unmodified human GRF(1-29)NH<sub>2</sub></td>
    <td>Trials exist in children and older adults with related analogues <span class="r">{r:corpas1992} {r:khorram1997}</span></td></tr>
<tr><td><b>Ipamorelin</b></td>
    <td>Pentapeptide Aib-His-D-2-Nal-D-Phe-Lys-NH<sub>2</sub>, a GHSR agonist, not a GHRH analogue at all <span class="r">{r:raun1998}</span></td>
    <td>One PK/PD study <span class="r">{r:gobburu1999}</span> and one phase 2 trial <span class="r">{r:beck2014}</span></td></tr>
</tbody></table>
<p class="fine">Analytical chemistry on seized product found an extra N-terminal glycine on modified GRF(1-29) and on ipamorelin <span class="r">{r:gajda2019}</span>; a preparation sold as CJC-1295 was confirmed as a 29-residue peptide, that is, the no-DAC form <span class="r">{r:henninge2010}</span>. The name on the vial is not a chemical assay.</p>
""",
    notes="Spend time here. The whole deck depends on the audience holding the DAC versus no-DAC distinction. The DAC is not a brand suffix; it is the maleimide group that makes the albumin bond, and that bond is the only reason the compound lasts days. Remove it and you have a peptide whose human kinetics nobody has published.",
),

# 4 ---------------------------------------------------------------------
dict(
    id="questions", kicker="03 / Questions and boundaries", title="Four questions, and the lines this review will not cross",
    badge="methods",
    claim="",
    body="""
<div class="cols-2">
  <div>
    <h3>Review questions</h3>
    <ol class="qlist">
      <li><b>Receptor fatigability.</b> Do GHRHR and GHSR-1a desensitise, over what timescale, and does it reverse?</li>
      <li><b>Compound identity and kinetics.</b> What is actually known about modified GRF(1-29) without DAC and about ipamorelin, as opposed to their relatives?</li>
      <li><b>Carbohydrate and GH blunting.</b> What does an oral glucose load do to a stimulated GH response, and when?</li>
      <li><b>Glycaemic index.</b> Is there any direct evidence linking GI to GH?</li>
    </ol>
  </div>
  <div>
    <h3>Boundaries</h3>
    <ul class="tight">
      <li>This is an <b>evidence synthesis, not a dosing guide</b>. No dose, interval, injection timing, reconstitution method or sourcing appears anywhere in this deck.</li>
      <li>Searches were run on PubMed on <b>16 December 2026</b>, with DOI resolution through Crossref and access status through Unpaywall. Seventeen search strings are logged in <code>data/screening.csv</code>.</li>
      <li>This is <b>not a systematic review</b>: there was no prospective protocol and no duplicate screening. It is a targeted search with its method and date recorded.</li>
      <li>Every record is classified by evidence level and by organism, and nothing is charted unless its numbers were confirmed against the published abstract.</li>
    </ul>
  </div>
</div>
""",
    notes="Say the words not a systematic review out loud. The searches are reproducible and logged, but there was no prospective protocol and no second screener, and calling it systematic would be a claim the work does not support.",
),

# 5 ---------------------------------------------------------------------
dict(
    id="pathways", kicker="04 / Mechanism", title="Two receptors, two signalling routes, one hormone",
    badge="cellular",
    claim="Ipamorelin and modified GRF(1-29) hit different receptors with different second messengers, which is why they are stacked and why they desensitise differently.",
    body="""
<div class="figwrap">
{svg:pathways}
</div>
<p class="fine">GHRH at GHRHR drives cAMP and PKA; the ghrelin receptor GHSR-1a drives phospholipase C, IP<sub>3</sub> and a rise in intracellular calcium <span class="r">{r:camina2004} {r:orkin2003}</span>. A GHS also behaves functionally as if it opposes somatostatin tone <span class="r">{r:jaffe1993}</span>, which is the usual explanation for why the two classes are more than additive together <span class="r">{r:bowers1996}</span>.</p>
""",
    notes="The diagram earns its place because the rest of the deck treats the two receptors separately. Note that the somatostatin arm is drawn as a third input: much of what looks like receptor fatigue in the glucose experiments is somatostatin tone, not the receptor at all.",
),

# 6 ---------------------------------------------------------------------
dict(
    id="dac", kicker="05 / Compound identity", title="The DAC is a maleimide group, and it is the whole story",
    badge="animal",
    claim="Remove the albumin-binding group and you remove every published reason to expect multi-day activity.",
    body="""
<div class="figwrap">
{svg:dac}
</div>
<p class="fine">CJC-1295 gave a 4-fold greater 2-hour GH area under the curve than unmodified hGRF(1-29) in rats and remained detectable in plasma beyond 72 hours, with immunoreactivity on the albumin band from 15 minutes <span class="r">{r:jette2005}</span>. In healthy adults the same compound had an estimated half-life of 5.8&ndash;8.1 days <span class="r">{r:teichman2006}</span>. The substitutions on the GRF(1-29) backbone, which both forms share, were designed to resist exopeptidase and DPP-IV cleavage <span class="r">{r:rivier1988}</span>; they extend minutes, not days.</p>
""",
    notes="This is the slide to point at when someone cites the Teichman half-life for a no-DAC product. The 5.8 to 8.1 days is a property of a covalent bond to albumin. The no-DAC molecule has no such bond, and no published half-life of its own.",
),

# 7 ---------------------------------------------------------------------
dict(
    id="ipakinetics", dense=True, kicker="06 / Compound identity", title="Ipamorelin in humans: one dose, one pulse, two hours",
    badge="direct human",
    claim="The only human ipamorelin pharmacology study gave a single intravenous exposure and measured a single episode of GH release.",
    body="""
<div class="cols-2">
  <div>
    <h3>What was measured <span class="r">{r:gobburu1999}</span></h3>
    <table class="grid small">
      <tr><td>Design</td><td>Dose escalation, 5 IV infusion rates over 15 min</td></tr>
      <tr><td>Subjects</td><td>8 healthy men at each of 5 dose levels (n = 40)</td></tr>
      <tr><td>Terminal half-life</td><td>2 hours</td></tr>
      <tr><td>Clearance</td><td>0.078 L/h/kg</td></tr>
      <tr><td>Volume at steady state</td><td>0.22 L/kg</td></tr>
      <tr><td>GH peak</td><td>0.67 hours after dosing</td></tr>
      <tr><td>GH decline</td><td>Exponential to negligible, at every dose</td></tr>
      <tr><td>SC<sub>50</sub></td><td>214 nmol/L</td></tr>
      <tr><td>Maximal GH production rate</td><td>694 mIU/L/h</td></tr>
    </table>
  </div>
  <div>
    <div class="figwrap small-fig">
{svg:ipacurve}
    </div>
    <div class="callout warn">
      <div class="callout-k">What this study cannot tell you</div>
      <p>Single exposure. Intravenous, 15-minute infusion. Healthy young men. No second dose, so <b>no information about tolerance, recovery interval or dosing frequency</b>. The authors note that variability between individuals was larger for the pharmacodynamic parameters than for the pharmacokinetic ones.</p>
    </div>
  </div>
</div>
""",
    notes="The curve is drawn as a schematic and labelled as one. The published values are the peak at 0.67 hours, the exponential decline at every dose, and the 2 hour terminal half-life; the shape between those points is illustrative. The variability point matters: PK was consistent, GH response was not.",
),

# 8 ---------------------------------------------------------------------
dict(
    id="definitions", kicker="07 / Definitions", title="Four different things get called “receptor fatigue”",
    badge="definitions",
    claim="Most disagreement about tolerance is a disagreement about which of these four is being measured.",
    body="""
<div class="figwrap">
{svg:levels}
</div>
<table class="grid small">
<thead><tr><th>Level</th><th>What is measured</th><th>Timescale in the evidence</th><th>Where from</th></tr></thead>
<tbody>
<tr><td>Receptor signalling</td><td>Calcium or cAMP response to a second dose</td><td>2&ndash;5 minutes</td><td>Cells <span class="r">{r:orkin2003} {r:hansen2001}</span></td></tr>
<tr><td>Receptor number</td><td>Surface binding sites, receptor mRNA</td><td>48% of sites lost by 2 h; reversed by 24 h</td><td>Cells <span class="r">{r:bilezikjian1986} {r:aleppo1997} {r:camina2004}</span></td></tr>
<tr><td>Somatotroph output</td><td>GH released on re-challenge</td><td>Minutes to hours within a day; weeks with sustained dosing</td><td>Humans <span class="r">{r:gelato1985} {r:hulse1986} {r:rahim1998}</span></td></tr>
<tr><td>Systemic feedback</td><td>Somatostatin tone, IGF-1, free fatty acids, glucose</td><td>Hours to months</td><td>Humans <span class="r">{r:vance1986} {r:valcavi1990} {r:khorram1997}</span></td></tr>
</tbody></table>
""",
    notes="This is the organising slide for the whole desensitisation section. A paper reporting a two-minute calcium desensitisation and a paper reporting an unchanged GH response at four months are not in conflict; they are measuring different levels. Pool depletion is the fifth candidate and the Rittmaster perifusion experiment is what rules it out as the main driver in vitro.",
),

# 9 ---------------------------------------------------------------------
dict(
    id="infusion", kicker="08 / Question 1", title="Continuous GHRH: the response is not sustained, and the next dose works less well",
    badge="direct human",
    claim="In healthy men, a continuous GHRH infusion produces an early peak, a progressive fall, and a markedly attenuated response to a subsequent bolus.",
    body="""
<div class="cols-2">
  <div>
    <h3>Gelato 1985, 15 men <span class="r">{r:gelato1985}</span></h3>
    <ul class="tight">
      <li>GHRH(1-44) 1 &micro;g/kg/h IV for 4 h. GH rose within 20 min to a peak of <b>43 &plusmn; 11 ng/mL</b> at 60&ndash;90 min, comparable to a maximally effective bolus (34 &plusmn; 8).</li>
      <li>GH then fell progressively but never returned to baseline during the infusion.</li>
      <li>A 1 &micro;g/kg bolus immediately afterwards gave <b>&Delta;GH 2.7 &plusmn; 0.9</b> versus <b>23 &plusmn; 3</b> after saline.</li>
      <li>The same pattern appeared in perifused rat pituicytes, so a counter-regulatory somatostatin rise is not required to produce it.</li>
    </ul>
    <h3>Vance 1986, 10 men <span class="r">{r:vance1986}</span></h3>
    <ul class="tight">
      <li>6 h GHRH infusion at 10 ng/kg/min, then either a supramaximal GHRH bolus or insulin.</li>
      <li>GHRH bolus response was <b>reduced</b>. Insulin hypoglycaemia response was <b>greater</b> than on any other day.</li>
    </ul>
  </div>
  <div>
    <div class="callout">
      <div class="callout-k">The dissociation that matters</div>
      <p>After hours of GHRH, the somatotroph is partly refractory <b>to GHRH</b> while its releasable GH pool is intact and still releasable <b>by a different stimulus</b>.</p>
      <p>That is receptor-level, not an empty cell. The Rittmaster perifusion experiment makes the same point directly: blocking the initial GH release with somatostatin did not prevent the subsequent attenuation <span class="r">{r:rittmaster1987}</span>.</p>
    </div>
    <div class="callout warn">
      <div class="callout-k">Read the route before you generalise</div>
      <p>These are <b>continuous intravenous infusions of GHRH(1-44)</b> in small groups of men. They are not subcutaneous injections of a substituted GRF(1-29) analogue, and a 4-hour infusion is not a daily injection.</p>
    </div>
  </div>
</div>
""",
    notes="Both studies are small and both are men only. The reason they still carry weight is the insulin arm in Vance: it separates a receptor problem from an empty pituitary, and it does so in people rather than in a dish.",
),

# 10 --------------------------------------------------------------------
dict(
    id="pulsatile", kicker="09 / Question 1", title="Pulsed GHRH: responsiveness falls, then comes back, within the same day",
    badge="direct human",
    claim="Successive GHRH pulses two hours apart gave a blunted response by the second pulse and a restored response by the fourth, and night behaved differently from day.",
    body="""
<div class="cols-2">
  <div>
    <h3>Hulse 1986 <span class="r">{r:hulse1986}</span></h3>
    <ul class="tight">
      <li>Seven men, six GHRH pulses of 1 &micro;g/kg IV at 2-hour intervals, by day (0900&ndash;2100) and by night (2100&ndash;0900).</li>
      <li>GH was blunted after the <b>first</b> daytime pulse (P = 0.02). Only <b>2 of 7</b> men responded to the second daytime pulse. Responsiveness was <b>restored by the fourth</b>.</li>
      <li><b>All</b> subjects responded to the second nighttime pulse.</li>
      <li>Total GH area did <b>not</b> differ between day and night: 6095 &plusmn; 1192 versus 6506 &plusmn; 1483 ng/min/mL (not significant).</li>
      <li>A separate 10-hour continuous infusion produced unsustained, still-pulsatile GH, and a post-infusion bolus gave 4.4 &plusmn; 1.8 versus 10.3 &plusmn; 3.4 after placebo (P &lt; 0.05).</li>
    </ul>
  </div>
  <div>
    <div class="callout">
      <div class="callout-k">Two findings, not one</div>
      <p>The <b>per-pulse</b> response fell and recovered inside a single day. The <b>total</b> GH output over 12 hours was the same by day as by night.</p>
      <p>Quoting the first without the second turns a physiological observation into a dosing claim it cannot support.</p>
    </div>
    <p class="fine">One week after a single injection of the DAC-bearing analogue, GH pulse frequency and amplitude were unchanged while trough GH rose 7.5-fold and mean GH rose 46% <span class="r">{r:ionescu2006}</span>. Sustained receptor occupancy in people did not abolish pulsatility.</p>
  </div>
</div>
""",
    notes="Hulse is the one human study that looks like repeated dosing, and even it uses two hour intravenous pulses. The recovery by the fourth pulse is the part usually left out of online summaries, as is the null day versus night area result.",
),

# 11 --------------------------------------------------------------------
dict(
    id="trafficking", dense=True, kicker="10 / Question 1", title="GHSR-1a trafficking: minutes to desensitise, hours to recycle, in a dish",
    badge="cellular",
    claim="The ghrelin receptor desensitises within minutes and recovers surface binding only over about six hours in a transfected cell model. That number is not a human washout interval.",
    body="""
<div class="cols-2">
  <div>
    <h3>What the cell work shows</h3>
    <ul class="tight">
      <li>Calcium response to hexarelin desensitises <b>2&ndash;5 minutes</b> after a first 10<sup>-7</sup> M dose, in CHO cells transfected with the human receptor <span class="r">{r:orkin2003}</span>.</li>
      <li>Ghrelin-bound GHSR-1a leaves the membrane after <b>20 minutes</b>, accumulates perinuclearly by <b>60 minutes</b>, and recycles slowly, with surface binding back to control <b>within 360 minutes</b> <span class="r">{r:camina2004}</span>.</li>
      <li>Internalisation is clathrin-dependent; blocking vacuolar H<sup>+</sup>-ATPases prevents recycling because the ligand does not dissociate <span class="r">{r:camina2004}</span>.</li>
      <li>On the GHRH side, agonist exposure cuts receptor mRNA to about half through cAMP <span class="r">{r:aleppo1997}</span>, costs 48% of binding sites by 2 hours with full recovery by 24 hours <span class="r">{r:bilezikjian1986}</span>, and lowers efficacy without changing potency <span class="r">{r:hansen2001}</span>. Surface receptor is replaced by de novo synthesis <span class="r">{r:veyratdurebex2005}</span>.</li>
    </ul>
  </div>
  <div>
    <div class="figwrap small-fig">
{svg:ec50}
    </div>
    <div class="callout warn">
      <div class="callout-k">Do not convert this into an injection schedule</div>
      <p>These are transfected cell lines and rat pituitary cultures, stimulated continuously at concentrations chosen for the assay. The 360-minute figure is <b>recovery of surface binding to ghrelin in that model</b>. It is not an ipamorelin washout time, and it has never been measured in a person.</p>
    </div>
  </div>
</div>
""",
    notes="The EC50 chart is real data from Bilezikjian: 9.2, 24.8, 46.2 and 154.7 picomolar at zero, two, four and eight hours of continuous exposure, with recovery by 24 hours. It is the cleanest quantitative picture of receptor-level desensitisation in the whole literature, and it is in rat cells.",
),

# 12 --------------------------------------------------------------------
dict(
    id="repeated", dense=True, kicker="11 / Question 1", title="Repeated dosing: three literatures that are usually quoted as one",
    badge="mixed",
    claim="Sort the repeated-stimulation studies by what was actually given and for how long, and the apparent contradiction disappears.",
    body="""
<div class="figwrap">
{svg:lanes}
</div>
<p class="fine">Nothing in this figure is modified GRF(1-29) without DAC, and nothing in it is repeated-dose ipamorelin in a human being. The closest approach to the second is 15 days of ipamorelin three times daily in rats, where the GH response to an ipamorelin re-challenge was marginally reduced (P &lt; 0.03) while the response to GHRH was unchanged <span class="r">{r:johansen1999}</span>.</p>
""",
    notes="Walk the lanes left to right. Continuous infusion attenuates. Intermittent dosing for one to two weeks does not. Sustained twice-daily dosing for months attenuates by roughly half and then recovers. These are compatible findings about different schedules, not a controversy.",
),

# 13 --------------------------------------------------------------------
dict(
    id="hexarelin16", dense=True, kicker="12 / Question 1", title="Sixteen weeks of twice-daily GHS: a 45% fall, fully reversible",
    badge="direct human",
    claim="The best human evidence on sustained GHS dosing shows a progressive fall in the acute GH response and complete recovery four weeks after stopping.",
    body="""
<div class="cols-2">
  <div>
    <div class="figwrap small-fig">
{svg:rahim}
    </div>
  </div>
  <div>
    <h3>Rahim 1998, 12 healthy elderly subjects <span class="r">{r:rahim1998} {r:rahim1998b}</span></h3>
    <ul class="tight">
      <li>Subcutaneous hexarelin twice daily for 16 weeks. GH area under the curve fell from <b>19.1 &plusmn; 2.4</b> to <b>10.5 &plusmn; 1.8</b> &micro;g/L/h (change over the study P = 0.0003; week 4 P &lt; 0.05, week 16 P &lt; 0.01).</li>
      <li>Four weeks after stopping it was <b>19.4 &plusmn; 3.7</b>, not different from week 0.</li>
      <li>The authors' own summary: the attenuation is <b>partial and reversible</b>.</li>
    </ul>
    <h3>The contrast that defines the boundary</h3>
    <ul class="tight">
      <li><b>8&ndash;15 days</b> of intermittent intranasal or oral hexarelin in elderly subjects: <b>no</b> desensitisation (229.4 &plusmn; 35.9 &rarr; 342.5 &plusmn; 199.3 intranasal; 257.6 &plusmn; 72.0 &rarr; 237.8 &plusmn; 42.8 oral) <span class="r">{r:ghigo1996}</span>.</li>
      <li><b>34 h</b> of continuous GHRP-6 infusion: pituitary stayed sensitive, IGF-1 rose from 252 &plusmn; 23 to 312 &plusmn; 23 &micro;g/L <span class="r">{r:jaffe1993}</span>.</li>
      <li>Whether desensitisation appears "depends in part on the dosage and frequency of administration" <span class="r">{r:bowers1996}</span>.</li>
    </ul>
    <p class="fine">Twelve subjects, no placebo arm, hexarelin rather than ipamorelin, and a provocative-test endpoint rather than a clinical one.</p>
  </div>
</div>
""",
    notes="If anyone wants a single number for GHS tolerance in humans, this is the closest thing: about a 45 percent fall in the acute GH response over 16 weeks of twice-daily dosing, back to baseline within four weeks off. It is hexarelin, not ipamorelin, and it is twelve people without a control group.",
),

# 14 --------------------------------------------------------------------
dict(
    id="dissociation", kicker="13 / Question 1", title="A blunted provocative test is not a lost clinical effect",
    badge="direct human",
    claim="In short children, the acute GH response to hexarelin fell by half within a week and stayed down for six months, while growth velocity rose.",
    body="""
<div class="cols-2">
  <div>
    <h3>Klinger 1996, 7 prepubertal children <span class="r">{r:klinger1996}</span></h3>
    <table class="grid small">
      <tr><th></th><th>Before</th><th>On treatment</th><th>After stopping</th></tr>
      <tr><td>Peak GH, intranasal bolus</td><td>70.6 &plusmn; 28.2</td><td>34.1 &plusmn; 15.7 at day 7 (P &lt; 0.002); 37.5 &plusmn; 10.3 at 6 months (P &lt; 0.03)</td><td>&mdash;</td></tr>
      <tr><td>Peak GH, IV bolus</td><td>84.8 &plusmn; 52.5</td><td>19.8 &plusmn; 10.9 at end (P &lt; 0.05)</td><td>42.1 &plusmn; 4.7 at 3 months (P &lt; 0.005)</td></tr>
      <tr><td>Growth velocity, cm/year</td><td>5.3 &plusmn; 0.9</td><td colspan="2"><b>7.4 &plusmn; 1.6</b> at 6&ndash;10 months (P &lt; 0.005)</td></tr>
    </table>
    <p class="fine">Peak GH in mU/L. Seven children, no control group, constitutionally short rather than GH deficient.</p>
  </div>
  <div>
    <div class="callout">
      <div class="callout-k">Why this slide exists</div>
      <p>The provocative GH response and the clinical outcome moved in <b>opposite directions</b> in the same children at the same time.</p>
      <p>So "the receptor is desensitised" and "the drug stopped working" are different claims, and the first does not establish the second. Equally, a preserved GH spike does not establish benefit. In this literature the GH response is a <b>surrogate</b>, and surrogates have failed before in this exact drug class.</p>
    </div>
    <p class="fine">The same caution runs the other way for IGF-1: four months of nightly GRF(1-29) analogue raised IGF-1 within 2 weeks, held it up for 12 weeks, and saw it drift back toward baseline by week 16, while the acute GH release stayed intact throughout <span class="r">{r:khorram1997}</span>.</p>
  </div>
</div>
""",
    notes="This is the intellectual centre of the desensitisation half of the talk. Everyone argues about whether the receptor fatigues. Almost nobody asks whether that question predicts anything a patient would notice, and the one dataset that addresses it found the two came apart.",
),

# 15 --------------------------------------------------------------------
dict(
    id="verdict1", kicker="14 / Question 1", title="Receptor fatigability: verdict and uncertainty",
    badge="synthesis",
    claim="",
    body="""
<div class="figwrap">
{svg:matrix}
</div>
<p class="fine">Confidence reflects study design, species, and whether the compound tested is the compound in question. No cell marked "no evidence" should be filled in by analogy from a neighbouring cell.</p>
""",
    notes="The red cells are the honest answer to the question that prompted this review. For the two compounds people actually inject, there is no human repeated-dose receptor data at all. The green cells are real but they are about GHRH, hexarelin and GHRP-6.",
),

# 16 --------------------------------------------------------------------
dict(
    id="glucose-spont", kicker="15 / Question 3", title="Oral glucose suppresses spontaneous GH, then lets it rebound",
    badge="direct human",
    claim="A glucose load drops GH to the floor for roughly two hours and is followed by a rebound, and the rebound differs by age and by body composition.",
    body="""
<div class="cols-2">
  <div>
    <h3>What is established</h3>
    <ul class="tight">
      <li><b>Children:</b> GH suppressed below 1 &micro;g/L for <b>135 minutes</b> after glucose, then rising <span class="r">{r:valcavi1994}</span>.</li>
      <li><b>Adults:</b> suppression persisted through the whole <b>210-minute</b> study with <b>no rebound</b> in that protocol <span class="r">{r:valcavi1994}</span>.</li>
      <li>In a 69-man crossover, the nadir and the rebound were predicted by different markers: sex hormone binding globulin for the nadir and basal secretion, adiponectin and visceral fat for the rebound peak and pulsatile escape <span class="r">{r:iranmanesh2012}</span>.</li>
    </ul>
    <div class="callout warn">
      <div class="callout-k">Read the effect sizes</div>
      <p>Every R&sup2; in that 69-man study is <b>below 0.21</b>: 0.088 for the nadir, 0.182 for the rebound peak, 0.206 for pulsatile escape. These markers explain a small minority of the variance. They describe a population, and they do not predict an individual.</p>
    </div>
  </div>
  <div>
    <h3>The mechanistic candidates</h3>
    <ul class="tight">
      <li><b>Somatostatin.</b> The late GH rise after glucose survives a supramaximal GHRH stimulus, which is why the authors call it non-GHRH-dependent and attribute it to withdrawal of hypothalamic somatostatin <span class="r">{r:valcavi1990}</span>.</li>
      <li><b>Ghrelin.</b> Carbohydrate suppresses acyl ghrelin fastest of the three macronutrients and is the only one followed by a rebound above pre-meal values in the next three hours <span class="r">{r:fosterschubert2008} {r:tannous2006}</span>.</li>
      <li><b>Insulin.</b> Ghrelin correlates inversely with insulin across meals <span class="r">{r:reynolds2009} {r:tannous2006}</span>.</li>
      <li><b>Free fatty acids.</b> A lipid-heparin infusion blunts a stimulated GH response about as much as glucose does <span class="r">{r:maccario1995}</span>, so carbohydrate is not the only macronutrient that matters.</li>
    </ul>
  </div>
</div>
""",
    notes="Note the free fatty acid finding. Discussion of meal timing with these compounds is almost always about carbohydrate, but in the one study that tested both, a lipid infusion blunted the GHRH response just as effectively.",
),

# 17 --------------------------------------------------------------------
dict(
    id="glucose-ghrh", kicker="16 / Question 3", title="Glucose before a GHRH challenge: the direction of the effect depends on the interval",
    badge="direct human",
    claim="Glucose given 30 minutes before GHRH inhibits the response; given 3 to 3.5 hours before, it augments it. These are separate experiments, not one curve.",
    body="""
<div class="figwrap">
{svg:timing}
</div>
<p class="fine">Each lane is a separate experiment with its own subjects, glucose load, GHRH dose and assay units. They cannot be joined into a single dose-response curve, and the 60 and 120 minute points come from sub-studies of 8&ndash;10 subjects each within Valcavi 1994 <span class="r">{r:valcavi1994}</span>.</p>
""",
    notes="This figure is deliberately drawn as separate lanes rather than one line. The temptation to join these points into a smooth curve and read a fasting window off it is exactly the error the next slides are about. Also flag the correction: the DOI circulating for Valcavi 1994 is wrong, and the real one is in the bibliography.",
),

# 18 --------------------------------------------------------------------
dict(
    id="rebound", kicker="17 / Question 3", title="The late augmentation is real, and it is not about the receptor",
    badge="direct human",
    claim="Glucose 3.5 hours before a supramaximal GHRH stimulus more than doubled the GH peak, and the authors attribute it to somatostatin withdrawal.",
    body="""
<div class="cols-2">
  <div>
    <h3>Valcavi 1990, 8 subjects <span class="r">{r:valcavi1990}</span></h3>
    <ul class="tight">
      <li>100 g oral glucose, then GHRH as a 50 &micro;g bolus followed by 100 &micro;g/h for 3 h, starting 3.5 h after the glucose.</li>
      <li>GH peak rose from <b>55.2 &plusmn; 20.4</b> to <b>133.4 &plusmn; 29.6</b> mU/L (P &lt; 0.02).</li>
      <li>Conclusion in the paper: the late GH rise after glucose "occurs via a non-GHRH-dependent mechanism", consistent with reduced hypothalamic somatostatin release.</li>
    </ul>
    <h3>And in adults at 180 minutes <span class="r">{r:valcavi1994}</span></h3>
    <ul class="tight">
      <li>Glucose given 180 min before GHRH <b>greatly enhanced</b> the response in adults.</li>
      <li>In children the same manoeuvre left the response <b>unchanged</b>.</li>
    </ul>
  </div>
  <div>
    <div class="callout">
      <div class="callout-k">What this does and does not license</div>
      <p><b>Does:</b> there is a window, several hours after a carbohydrate load, in which a GHRH stimulus produces more GH than it does in the fasted state.</p>
      <p><b>Does not:</b> the stimulus here was a supramaximal bolus-plus-infusion in eight people, the effect is attributed to a hypothalamic mechanism rather than to the GHRH receptor, the direction reverses with interval and with age, and <b>no such experiment has been done with modified GRF(1-29) or ipamorelin at all</b>.</p>
    </div>
    <p class="fine">A GHS may not even be subject to the same constraint: an oral glucose load almost abolished a GHRH response while only blunting a hexarelin response in the same six men. That contrast is the next slide.</p>
  </div>
</div>
""",
    notes="The augmentation at 3.5 hours is the single finding most often cited to justify a fasting protocol. The paper itself says the mechanism is not the GHRH receptor, and the stimulus used bears no resemblance to a subcutaneous injection.",
),

# 19 --------------------------------------------------------------------
dict(
    id="ghs-glucose", kicker="18 / Question 3", title="A GHS is only partly subject to the glucose effect",
    badge="direct human",
    claim="In the same six men, an oral glucose load almost abolished the GH response to GHRH but only blunted the response to a GHS.",
    body="""
<div class="cols-2">
  <div>
    <div class="figwrap small-fig">
{svg:maccario}
    </div>
  </div>
  <div>
    <h3>Maccario 1995, 6 men <span class="r">{r:maccario1995}</span></h3>
    <ul class="tight">
      <li>Hexarelin 2 &micro;g/kg IV gave a peak of <b>62.6 &plusmn; 8.0</b> &micro;g/L versus <b>19.8 &plusmn; 2.4</b> for GHRH 2 &micro;g/kg (P &lt; 0.01).</li>
      <li>100 g oral glucose cut the GHRH peak to <b>5.6 &plusmn; 0.9</b> (P &lt; 0.01) &mdash; a 72% fall &mdash; but cut hexarelin only to <b>38.4 &plusmn; 7.9</b> (P &lt; 0.05), a 39% fall.</li>
      <li>A lipid-heparin infusion did the same: GHRH to <b>4.9 &plusmn; 1.0</b>, hexarelin to <b>34.2 &plusmn; 4.5</b>.</li>
      <li>In obesity, glucose failed to blunt the hexarelin response at all (20.0 &plusmn; 2.9 &rarr; 19.4 &plusmn; 2.7), although that response was already far lower than in lean men <span class="r">{r:grottoli1996}</span>.</li>
    </ul>
    <div class="callout warn">
      <div class="callout-k">The honest extension</div>
      <p>Hexarelin is a GHSR agonist and so is ipamorelin, so this is the most relevant human evidence available. It is still a <b>different molecule</b>, given <b>intravenously</b>, in <b>six men</b>, at <b>one interval</b>. No equivalent experiment exists for ipamorelin.</p>
    </div>
  </div>
</div>
""",
    notes="This is the practically most useful finding in the carbohydrate half of the review, and it cuts against the strict-fasting advice that circulates. If the GHS arm of a stack is relatively glucose-resistant, the rationale for fasting rests mainly on the GHRH-analogue arm. Note that the absolute numbers also show the GHS releasing roughly three times more GH than GHRH in these men.",
),

# 20 --------------------------------------------------------------------
dict(
    id="gi", kicker="19 / Question 4", title="Glycaemic index: the chain of evidence breaks before it reaches GH",
    badge="indirect human",
    claim="Matched meals differing only in glycaemic index move glucose and insulin, do not move ghrelin, and in the only human study that measured it, did not move GH.",
    body="""
<div class="figwrap">
{svg:gichain}
</div>
<p class="fine">In 12 subjects on four meals matched for macronutrients and fibre, high GI raised glucose (P = 0.027) and insulin (P = 0.001) incremental AUC, while ghrelin <b>did not differ between diets</b> despite correlating inversely with insulin (r = &minus;0.48, P = 0.007) <span class="r">{r:reynolds2009}</span>. In 8 men given isocaloric meals of GI 77 versus GI 37 three hours before exercise, leukocytes and glucose differed but <b>growth hormone did not</b> <span class="r">{r:li2004}</span>. The only study in any species linking meal glycaemic response to GH secretory timing is in Quarter Horse weanlings <span class="r">{r:gray2013}</span>.</p>
""",
    notes="Be precise about the negative result. Li 2004 had eight men, GH was a secondary measure, and the study was not powered for it. A null in eight people is weak evidence of no effect. That is the point: the evidence is not strong enough in either direction to support a glycaemic-index-based protocol, and the strongest single data point is a horse study.",
),

# 21 --------------------------------------------------------------------
dict(
    id="cannot", dense=True, kicker="20 / Interpretation", title="What cannot be inferred",
    badge="synthesis",
    claim="",
    body="""
<table class="grid">
<thead><tr><th style="width:38%">Commonly asserted</th><th>What the evidence actually supports</th></tr></thead>
<tbody>
<tr><td>"Modified GRF(1-29) raises GH for X hours"</td><td>No human pharmacokinetic or GH time-course study of this molecule exists. The figures in circulation come from CJC-1295 <b>with</b> DAC, whose multi-day action depends on a covalent albumin bond this molecule does not have <span class="r">{r:jette2005} {r:teichman2006}</span>.</td></tr>
<tr><td>"The receptor needs N hours to recover, so space doses N hours apart"</td><td>Recovery intervals of 2&ndash;5 minutes, 6 hours and 24 hours all exist in the literature, and every one of them is from a cell model <span class="r">{r:orkin2003} {r:camina2004} {r:bilezikjian1986}</span>. No human recovery interval has been measured for either compound.</td></tr>
<tr><td>"Fast for N hours before injecting, because glucose blunts GH"</td><td>Glucose blunts a <b>GHRH</b> challenge strongly and a <b>GHS</b> challenge only partly <span class="r">{r:maccario1995}</span>; the direction reverses between 30 minutes and 3 hours <span class="r">{r:valcavi1994}</span>; a lipid load does much the same as glucose <span class="r">{r:maccario1995}</span>; and none of it was tested with these compounds.</td></tr>
<tr><td>"Use low-GI carbohydrate to protect the GH response"</td><td>No human study links glycaemic index to GH output after a secretagogue. The one human study measuring GH after GI-matched meals found no difference, in eight men <span class="r">{r:li2004} {r:reynolds2009}</span>.</td></tr>
<tr><td>"Ipamorelin doesn't desensitise"</td><td>This rests on 21 days in young female rats, read out as in vitro pituitary release <span class="r">{r:jimenezreina2002a}</span>, and on a 15-day rat study where the homologous re-challenge response did fall slightly (P &lt; 0.03) <span class="r">{r:johansen1999}</span>. There is no repeated-dose human measurement.</td></tr>
<tr><td>"A blunted GH test means the drug stopped working"</td><td>In the one dataset with both, the provocative response halved while growth velocity rose <span class="r">{r:klinger1996}</span>.</td></tr>
</tbody></table>
""",
    notes="This is the slide people photograph. Each row pairs a claim they will have heard with the specific reason the evidence does not reach it. Note that two rows cut against caution as well as for it: the GHS glucose resistance and the Klinger dissociation both argue that some common worries are overstated.",
),

# 22 --------------------------------------------------------------------
dict(
    id="inventory", kicker="21 / Inventory", title="What the 44 records actually cover",
    badge="synthesis",
    claim="",
    body="""
<div class="figwrap">
{svg:inventory}
</div>
<p class="fine">Forty-four records, all verified against their published abstracts on 16 December 2026. Rahim 1998 appears as two records (the main paper and its supplement report of the same 12 subjects) and is counted once in any statement about study numbers. Full text is freely available for only three.</p>
""",
    notes="The columns to dwell on are the two compounds the review is named after. Modified GRF(1-29) without DAC has only analytical-chemistry records, nothing pharmacological. Ipamorelin has two human studies, neither of which measured repeated-dose GH response.",
),

# 23 --------------------------------------------------------------------
dict(
    id="gaps", kicker="22 / Gaps", title="The five questions nobody has answered",
    badge="synthesis",
    claim="",
    body="""
<div class="cols-2">
  <div>
    <ol class="qlist">
      <li><b>Human pharmacokinetics of modified GRF(1-29) without DAC.</b> Plasma concentration, half-life and GH time course after a single subcutaneous dose. Nothing published.</li>
      <li><b>Repeated-dose GH response to ipamorelin in people.</b> The acute response re-measured after weeks of dosing. The phase 2 trial dosed twice daily for up to 7 days but did not report a GH time course <span class="r">{r:beck2014}</span>.</li>
      <li><b>Does a GHS response fatigue the way hexarelin's does?</b> Hexarelin fell about 45% over 16 weeks <span class="r">{r:rahim1998}</span>. Ipamorelin is a different pentapeptide with a cleaner selectivity profile <span class="r">{r:raun1998}</span>; whether it behaves the same is unknown.</li>
      <li><b>Carbohydrate interval for a subcutaneous GHS.</b> All of the glucose work used intravenous challenges at one or two intervals.</li>
      <li><b>Anything connecting glycaemic index to GH in humans.</b> One null secondary outcome in eight men <span class="r">{r:li2004}</span> is the entire direct evidence base.</li>
    </ol>
  </div>
  <div>
    <div class="callout">
      <div class="callout-k">A study that would settle question 3</div>
      <p>Randomised crossover in healthy adults. Fixed subcutaneous dose of a GHSR agonist. Frequent GH sampling, acute response measured at baseline, then weekly for 12 weeks of daily dosing, then four weeks after stopping. Co-primary outcomes: peak GH and GH AUC. IGF-1 and body composition as secondary outcomes, because the surrogate has failed before in this class.</p>
      <p class="fine">That is a study design, not a treatment protocol, and it would need an IND, an IRB and a sponsor. It is written here because naming the missing experiment is more useful than restating the gap.</p>
    </div>
  </div>
</div>
""",
    notes="The study proposal is deliberately specific about measuring both the surrogate and the clinical outcome, because the Klinger and MK-677 experience shows those can diverge. Note that the design answers the tolerance question, not an efficacy question.",
),

# 24 --------------------------------------------------------------------
dict(
    id="corrections", dense=True, kicker="23 / Verification", title="What checking the source leads changed",
    badge="methods",
    claim="Seven of the leads this review started from needed correction before anything could be cited.",
    body="""
<table class="grid small">
<thead><tr><th style="width:26%">Lead as received</th><th style="width:48%">What checking found</th><th>Action</th></tr></thead>
<tbody>
{corrections}
</tbody></table>
""",
    notes="Showing the corrections is part of the method. Two matter most: the Valcavi DOI was wrong, and the second contemporary DOI turned out to be an acromegaly nutrition review with nothing to do with secretagogues. If this had been written without checking, both errors would have shipped.",
),

# 25 --------------------------------------------------------------------
dict(
    id="takehome", kicker="24 / Conclusions", title="Five things to leave with",
    badge="synthesis",
    claim="",
    body="""
<ol class="takehome">
  <li><b>Modified GRF(1-29) without DAC has no human data.</b> Every number attached to it in practice comes from CJC-1295 with DAC, a molecule defined by an albumin bond this one does not have.</li>
  <li><b>Ipamorelin's human evidence is one single-dose PK study and one negative phase 2 trial.</b> Neither measured whether the GH response changes with repeated dosing.</li>
  <li><b>Receptor desensitisation is real, measured, and almost entirely in cells and in other drugs.</b> Minutes at the second messenger, hours for receptor number, about 45% over 16 weeks for twice-daily hexarelin in people &mdash; fully reversible within four weeks off.</li>
  <li><b>A blunted provocative GH response is not a lost clinical effect.</b> In the one dataset containing both, they moved in opposite directions.</li>
  <li><b>No carbohydrate or glycaemic-index dosing window can be asserted.</b> Glucose blunts a GHRH challenge far more than a GHS challenge, the direction reverses with interval and with age, free fatty acids do much the same as glucose, and nothing in this literature was tested with either compound.</li>
</ol>
<p class="fine">This deck is an academic evidence synthesis. It contains no dose, no interval, no injection timing, no reconstitution instruction and no sourcing information, and it is not medical advice. Neither compound is an approved drug for any performance or body-composition indication.</p>
""",
    notes="Close on the asymmetry between how confident the practical advice sounds and how thin the evidence under it is. The right conclusion is not that these compounds do nothing; it is that the specific quantitative claims made for them are not supported by studies of them.",
),

# 26 --------------------------------------------------------------------
dict(
    id="biblio", kicker="25 / References", title="Bibliography",
    layout="biblio", badge=None,
    claim="",
    body="",
    refs=[],
    notes="Every entry links to its DOI and its PubMed record, and to a free full text where one exists. Only three of the 44 are freely available: Iranmanesh 2012 and Foster-Schubert 2008 in PubMed Central, and Dominikowski 2026 under CC BY. The reading list in docs/reading-list.md has the same links in a table.",
),

]
