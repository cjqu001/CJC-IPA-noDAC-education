# -*- coding: utf-8 -*-
"""Inline SVG figures for the deck.

Rules followed here:
  * Every axis carries units and every chart names the study it came from.
  * Any curve whose shape is illustrative rather than measured is stamped
    SCHEMATIC in the plot area.
  * No figure contains a number that is not in scripts/studies.py.
"""

# Swiss-modern palette, duplicated here so a figure can be lifted out whole.
INK = "#111111"
MID = "#6b6b6b"
RULE = "#d8d8d8"
RED = "#ff3300"
PAPER = "#ffffff"
WASH = "#f2f2f0"
GREEN = "#1f7a4d"
AMBER = "#b07500"


def _txt(x, y, s, size=18, weight=400, fill=INK, anchor="start", ls="0",
         style=""):
    return ('<text x="%g" y="%g" font-size="%g" font-weight="%s" fill="%s" '
            'text-anchor="%s" letter-spacing="%s" style="%s">%s</text>'
            % (x, y, size, weight, fill, anchor, ls, style, s))


def _frame(w, h, label=""):
    out = []
    if label:
        out.append(_txt(0, -14, label, 17, 700, MID, ls="0.1em"))
    return out


def pathways():
    """GHRHR versus GHSR-1a signalling, plus the somatostatin input."""
    p = ['<svg viewBox="0 0 1696 520" role="img" aria-label="Signalling '
         'pathways of the GHRH receptor and the ghrelin receptor converging on '
         'the somatotroph">']
    p.append('<rect width="1696" height="520" fill="%s"/>' % PAPER)

    def col(x, title, sub, chain, colr):
        o = ['<g>']
        o.append('<rect x="%g" y="18" width="430" height="72" fill="%s" '
                 'stroke="%s" stroke-width="2"/>' % (x, WASH, INK))
        o.append(_txt(x + 20, 50, title, 23, 800))
        o.append(_txt(x + 20, 76, sub, 16, 400, MID))
        y = 128
        for i, step in enumerate(chain):
            o.append('<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="%s" '
                     'stroke-width="2.5" marker-end="url(#ar)"/>'
                     % (x + 215, y - 36, x + 215, y - 8, colr))
            o.append('<rect x="%g" y="%g" width="430" height="54" fill="%s" '
                     'stroke="%s" stroke-width="1.5"/>' % (x, y, PAPER, RULE))
            o.append(_txt(x + 20, y + 34, step, 19, 500))
            y += 90
        o.append('</g>')
        return o

    # Arrow markers live in one hidden <svg> in the document (see
    # build_deck.py); marker references resolve document-wide for inline SVG.

    p += col(40, "GHRHR", "modified GRF(1-29), sermorelin, CJC-1295",
             ["Gαs → adenylate cyclase", "cAMP → PKA",
              "GH transcription and release"], INK)
    p += col(620, "GHSR-1a", "ipamorelin, hexarelin, GHRP-2/6, ghrelin",
             ["Gαq → phospholipase C",
              "IP₃ → intracellular Ca²⁺",
              "GH release"], INK)

    # somatostatin column
    p.append('<rect x="1200" y="18" width="456" height="72" fill="%s" '
             'stroke="%s" stroke-width="2"/>' % ("#fff4f1", RED))
    p.append(_txt(1220, 50, "Somatostatin tone", 23, 800, RED))
    p.append(_txt(1220, 76, "raised by glucose and free fatty acids", 16, 400, MID))
    p.append('<line x1="1428" y1="92" x2="1428" y2="380" stroke="%s" '
             'stroke-width="2.5" stroke-dasharray="7 5" marker-end="url(#bar)"/>'
             % RED)
    p.append(_txt(1446, 240, "inhibits", 17, 600, RED))

    # converge
    p.append('<rect x="40" y="398" width="1616" height="92" fill="%s" '
             'stroke="%s" stroke-width="2.5"/>' % (WASH, INK))
    p.append(_txt(64, 438, "Pituitary somatotroph", 24, 800))
    p.append(_txt(64, 468, "one releasable GH pool, two input routes, one "
                           "inhibitory brake", 17, 400, MID))
    for x in (255, 835):
        p.append('<line x1="%g" y1="382" x2="%g" y2="396" stroke="%s" '
                 'stroke-width="2.5" marker-end="url(#ar)"/>' % (x, x, INK))
    p.append(_txt(1636, 468, "GH → IGF-1", 20, 700, RED, anchor="end"))
    p.append('</svg>')
    return "".join(p)


def dac():
    """What the DAC is and what removing it removes."""
    p = ['<svg viewBox="0 0 1696 470" role="img" aria-label="Comparison of '
         'CJC-1295 with and without the drug affinity complex">']
    p.append('<rect width="1696" height="470" fill="%s"/>' % PAPER)
    # shared backbone
    p.append('<rect x="40" y="24" width="1616" height="86" fill="%s" '
             'stroke="%s" stroke-width="2"/>' % (WASH, INK))
    p.append(_txt(64, 58, "Shared backbone: tetrasubstituted hGRF(1-29)", 23, 800))
    p.append(_txt(64, 90, "substitutions resist exopeptidase and DPP-IV "
                          "cleavage — they buy minutes [Rivier 1988; "
                          "Jetté 2005]", 17, 400, MID))

    def branch(x, w, head, headc, bg, rows, verdict, vc):
        o = []
        o.append('<line x1="%g" y1="112" x2="%g" y2="150" stroke="%s" '
                 'stroke-width="2.5" marker-end="url(#ar)"/>'
                 % (x + w / 2, x + w / 2, INK))
        o.append('<rect x="%g" y="152" width="%g" height="256" fill="%s" '
                 'stroke="%s" stroke-width="2.5"/>' % (x, w, bg, headc))
        o.append(_txt(x + 24, 190, head, 23, 800, headc))
        y = 226
        for r in rows:
            o.append(_txt(x + 24, y, r, 18, 400))
            y += 32
        o.append('<rect x="%g" y="%g" width="%g" height="52" fill="%s"/>'
                 % (x + 24, 334, w - 48, vc))
        o.append(_txt(x + 40, 367, verdict, 20, 800, PAPER))
        return o

    p += branch(40, 800, "WITH DAC", INK, WASH,
                ["+ Nε-3-maleimidopropionamide lysine at the C terminus",
                 "binds covalently to Cys34 of serum albumin",
                 "rat: 4× the 2 h GH AUC of hGRF(1-29); in plasma > 72 h",
                 "human: half-life 5.8–8.1 days; GH up 2–10× for ≥ 6 days"],
                "Two randomised placebo-controlled human trials", INK)
    p += branch(896, 760, "WITHOUT DAC", RED, "#fff4f1",
                ["no maleimide group",
                 "cannot bind albumin",
                 "sold as “modified GRF(1-29)” / “CJC-1295 no DAC”",
                 "human half-life and GH time course: never published"],
                "No human study of any kind", RED)
    p.append(_txt(40, 448, "The multi-day kinetics belong to the albumin bond, "
                           "not to the peptide. Remove the bond and the "
                           "published evidence does not follow.", 19, 600, RED))
    p.append('</svg>')
    return "".join(p)


def ipacurve():
    """Schematic GH response after a single ipamorelin exposure."""
    W, H = 800, 430
    x0, y0, x1, y1 = 92, 40, 756, 334
    p = ['<svg viewBox="0 0 %d %d" role="img" aria-label="Schematic growth '
         'hormone response after a single ipamorelin exposure">' % (W, H)]
    p.append('<rect width="%d" height="%d" fill="%s"/>' % (W, H, PAPER))
    # grid
    for i in range(5):
        y = y0 + (y1 - y0) * i / 4
        p.append('<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="%s" '
                 'stroke-width="1"/>' % (x0, y, x1, y, RULE))
    p.append('<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="%s" '
             'stroke-width="2"/>' % (x0, y1, x1, y1, INK))
    p.append('<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="%s" '
             'stroke-width="2"/>' % (x0, y0, x0, y1, INK))
    # hours 0..6
    for h in range(7):
        x = x0 + (x1 - x0) * h / 6
        p.append('<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="%s" '
                 'stroke-width="2"/>' % (x, y1, x, y1 + 7, INK))
        p.append(_txt(x, y1 + 30, str(h), 17, 500, MID, anchor="middle"))
    p.append(_txt((x0 + x1) / 2, y1 + 60, "hours after dosing", 18, 600, INK,
                  anchor="middle"))
    p.append(_txt(x0 - 14, y0 + 6, "GH", 18, 600, INK, anchor="end"))
    p.append(_txt(x0 - 14, y1, "0", 17, 500, MID, anchor="end"))
    # curve: rise to 0.67 h then exponential decline
    import math
    pts = []
    for i in range(0, 241):
        t = i / 40.0
        if t <= 0.67:
            v = (t / 0.67) ** 1.6
        else:
            v = math.exp(-(t - 0.67) / 0.78)
        x = x0 + (x1 - x0) * t / 6
        y = y1 - (y1 - y0) * v * 0.93
        pts.append("%.1f,%.1f" % (x, y))
    p.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="3.5"/>'
             % (" ".join(pts), RED))
    xp = x0 + (x1 - x0) * 0.67 / 6
    p.append('<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="%s" '
             'stroke-width="1.5" stroke-dasharray="5 4"/>' % (xp, y0 + 12, xp, y1, INK))
    p.append(_txt(xp + 10, y0 + 28, "peak at 0.67 h [measured]", 17, 700, INK))
    xh = x0 + (x1 - x0) * 2.0 / 6
    p.append(_txt(xh + 8, y0 + 120, "terminal half-life 2 h [measured]", 17, 700, INK))
    p.append(_txt(x1 - 8, y0 + 200, "SCHEMATIC", 34, 800, "#e6e6e4", anchor="end",
                  ls="0.12em"))
    p.append(_txt(x0, H - 16, "Shape illustrative. Measured values: peak 0.67 h, "
                              "exponential decline at every dose, terminal "
                              "half-life 2 h [Gobburu 1999, n = 40, IV].",
                  16, 400, MID))
    p.append('</svg>')
    return "".join(p)


def levels():
    """Four levels at which 'receptor fatigue' gets measured."""
    p = ['<svg viewBox="0 0 1696 240" role="img" aria-label="Four levels at '
         'which desensitisation is measured">']
    p.append('<rect width="1696" height="240" fill="%s"/>' % PAPER)
    items = [("Receptor signalling", "seconds to minutes", "#111111"),
             ("Receptor number", "hours", "#3d3d3d"),
             ("Somatotroph output", "hours to weeks", "#6b6b6b"),
             ("Systemic feedback", "hours to months", RED)]
    x = 40
    w = 390
    for i, (name, scale, c) in enumerate(items):
        p.append('<rect x="%g" y="48" width="%g" height="118" fill="%s"/>'
                 % (x, w, c))
        p.append(_txt(x + 22, 92, name, 22, 800, PAPER))
        p.append(_txt(x + 22, 124, scale, 18, 400, "#ffffffcc"))
        p.append(_txt(x + 22, 152, "level %d" % (i + 1), 15, 600, "#ffffff99",
                      ls="0.1em"))
        if i < 3:
            p.append('<path d="M%g,107 l24,0" stroke="%s" stroke-width="2.5" '
                     'marker-end="url(#ar)"/>' % (x + w + 2, INK))
        x += w + 28
    p.append(_txt(40, 206, "A study at level 1 and a study at level 4 can "
                           "disagree completely and both be right.", 19, 600, RED))
    p.append('</svg>')
    return "".join(p)


def ec50():
    """Bilezikjian 1986 EC50 shift during continuous GRF exposure."""
    W, H = 800, 430
    x0, y0, x1, y1 = 104, 48, 760, 330
    vals = [("0", 9.2, "control"), ("2 h", 24.8, ""), ("4 h", 46.2, ""),
            ("8 h", 154.7, "")]
    mx = 170.0
    p = ['<svg viewBox="0 0 %d %d" role="img" aria-label="GRF EC50 for GH '
         'release rising during continuous exposure">' % (W, H)]
    p.append('<rect width="%d" height="%d" fill="%s"/>' % (W, H, PAPER))
    for v in (0, 50, 100, 150):
        y = y1 - (y1 - y0) * v / mx
        p.append('<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="%s" '
                 'stroke-width="1"/>' % (x0, y, x1, y, RULE))
        p.append(_txt(x0 - 12, y + 6, str(v), 17, 500, MID, anchor="end"))
    p.append('<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="%s" '
             'stroke-width="2"/>' % (x0, y1, x1, y1, INK))
    bw = 104
    gap = (x1 - x0 - bw * 4) / 5
    for i, (lab, v, note) in enumerate(vals):
        x = x0 + gap + i * (bw + gap)
        h = (y1 - y0) * v / mx
        p.append('<rect x="%g" y="%g" width="%g" height="%g" fill="%s"/>'
                 % (x, y1 - h, bw, h, RED if i == 3 else INK))
        p.append(_txt(x + bw / 2, y1 - h - 12, "%.1f" % v, 19, 800,
                      RED if i == 3 else INK, anchor="middle"))
        p.append(_txt(x + bw / 2, y1 + 28, lab, 18, 600, INK, anchor="middle"))
        if note:
            p.append(_txt(x + bw / 2, y1 + 50, note, 15, 400, MID, anchor="middle"))
    p.append(_txt(x0 - 12, y0 - 14, "EC₅₀, pM", 18, 700, INK, anchor="end"))
    p.append(_txt((x0 + x1) / 2, y1 + 78, "duration of continuous 0.5 nM GRF "
                                          "exposure", 18, 600, INK, anchor="middle"))
    p.append(_txt(x0, H - 14, "Rat anterior pituitary cells. A 17-fold loss of "
                              "sensitivity by 8 h, reversible within 24 h "
                              "[Bilezikjian 1986]. Cells, not people.",
                  16, 400, MID))
    p.append('</svg>')
    return "".join(p)


def rahim():
    """Rahim 1998: GH AUC over 16 weeks of twice-daily hexarelin, and recovery."""
    W, H = 800, 430
    x0, y0, x1, y1 = 104, 48, 744, 320
    pts = [(0, 19.1, 2.4, "wk 0"), (1, 13.1, 2.3, "wk 1"), (4, 12.3, 2.4, "wk 4"),
           (16, 10.5, 1.8, "wk 16"), (20, 19.4, 3.7, "4 wk off")]
    mx = 26.0

    def px(w):
        return x0 + (x1 - x0) * w / 20.0

    def py(v):
        return y1 - (y1 - y0) * v / mx
    p = ['<svg viewBox="0 0 %d %d" role="img" aria-label="Growth hormone area '
         'under the curve falling over 16 weeks of twice-daily hexarelin and '
         'recovering after stopping">' % (W, H)]
    p.append('<rect width="%d" height="%d" fill="%s"/>' % (W, H, PAPER))
    for v in (0, 5, 10, 15, 20, 25):
        p.append('<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="%s" '
                 'stroke-width="1"/>' % (x0, py(v), x1, py(v), RULE))
        p.append(_txt(x0 - 12, py(v) + 6, str(v), 17, 500, MID, anchor="end"))
    # on-treatment shading
    p.append('<rect x="%g" y="%g" width="%g" height="%g" fill="%s"/>'
             % (px(0), y0, px(16) - px(0), y1 - y0, "#fafaf8"))
    p.append('<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="%s" '
             'stroke-width="2"/>' % (x0, y1, x1, y1, INK))
    p.append(_txt(px(8), y0 + 20, "on treatment, twice daily", 17, 700, MID,
                  anchor="middle"))
    # error bars + line
    poly = " ".join("%.1f,%.1f" % (px(w), py(v)) for w, v, _, _ in pts[:4])
    p.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="3.5"/>'
             % (poly, INK))
    p.append('<polyline points="%.1f,%.1f %.1f,%.1f" fill="none" stroke="%s" '
             'stroke-width="3.5" stroke-dasharray="8 6"/>'
             % (px(16), py(10.5), px(20), py(19.4), GREEN))
    for w, v, e, lab in pts:
        c = GREEN if w == 20 else INK
        p.append('<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="%s" '
                 'stroke-width="2"/>' % (px(w), py(v - e), px(w), py(v + e), c))
        p.append('<circle cx="%g" cy="%g" r="7" fill="%s"/>' % (px(w), py(v), c))
        p.append(_txt(px(w), py(v) - 20 - e * 2, "%.1f" % v, 18, 800, c,
                      anchor="middle"))
        p.append(_txt(px(w), y1 + 28, lab, 17, 600, c, anchor="middle"))
    p.append(_txt(x0 - 12, y0 - 14, "GH AUC, µg/L/h", 18, 700, INK, anchor="end"))
    p.append(_txt(x0, H - 36, "Mean ± SEM, 12 healthy elderly subjects. Change "
                              "over the study P = 0.0003; week 4 P < 0.05; "
                              "week 16 P < 0.01.", 16, 400, MID))
    p.append(_txt(x0, H - 14, "Four weeks after stopping, 19.4 ± 3.7 — not "
                              "different from week 0 [Rahim 1998]. Hexarelin, "
                              "not ipamorelin.", 16, 400, MID))
    p.append('</svg>')
    return "".join(p)


def lanes():
    """Repeated-stimulation studies sorted by schedule."""
    rows = [
        ("Continuous infusion", [
            ("GHRH 4 h IV, 15 men", "next bolus ΔGH 2.7 vs 23", "down",
             "Gelato 1985"),
            ("GHRH 6 h IV, 10 men", "GHRH response down, insulin response up",
             "down", "Vance 1986"),
            ("GHRH 10 h IV, 8 men", "next bolus 4.4 vs 10.3", "down", "Hulse 1986"),
            ("GHRP-6 34 h IV, 9 men", "pituitary stayed sensitive; IGF-1 up",
             "flat", "Jaffe 1993"),
        ]),
        ("Intermittent, 1–2 weeks", [
            ("Hexarelin intranasal 8 d, 7", "229 → 343 µg/L/h", "flat",
             "Ghigo 1996"),
            ("Hexarelin oral 15 d, 7", "258 → 238 µg/L/h", "flat",
             "Ghigo 1996"),
            ("GHRH(1-29) SC BID 14 d, 10", "IV GHRH test unchanged", "flat",
             "Corpas 1992"),
        ]),
        ("Sustained, months", [
            ("Hexarelin SC BID 16 wk, 12", "AUC 19.1 → 10.5, recovers off drug",
             "down", "Rahim 1998"),
            ("Hexarelin nasal 6–10 mo, 7 children",
             "peak GH halved, growth velocity up", "split", "Klinger 1996"),
            ("[Nle27]GHRH(1-29) nightly 16 wk, 19",
             "acute GH release sustained; IGF-1 drifts back", "split",
             "Khorram 1997"),
        ]),
        ("Animal, repeated dose", [
            ("Ipamorelin SC TID 15 d, rats",
             "ipamorelin re-challenge down slightly; GHRH unchanged", "down",
             "Johansen 1999"),
            ("Ipamorelin daily 21 d, rats",
             "in vitro GH release enhanced, not reduced", "up",
             "Jiménez-Reina 2002"),
        ]),
    ]
    H = 36 + sum(36 + len(r[1]) * 33 for r in rows)
    p = ['<svg viewBox="0 0 1696 %d" role="img" aria-label="Repeated '
         'stimulation studies grouped by dosing schedule">' % H]
    p.append('<rect width="1696" height="%d" fill="%s"/>' % (H, PAPER))
    mark = {"down": (RED, "▼  response fell"),
            "flat": (GREEN, "●  no fall"),
            "up": (GREEN, "▲  response rose"),
            "split": (AMBER, "◆  test and outcome diverged")}
    y = 8
    for title, items in rows:
        p.append('<rect x="40" y="%g" width="1616" height="27" fill="%s"/>'
                 % (y, INK))
        p.append(_txt(56, y + 19, title.upper(), 15, 800, PAPER, ls="0.12em"))
        y += 36
        for lab, result, kind, src in items:
            c, glyph = mark[kind]
            p.append('<line x1="40" y1="%g" x2="1656" y2="%g" stroke="%s" '
                     'stroke-width="1"/>' % (y + 26, y + 26, RULE))
            p.append(_txt(56, y + 19, lab, 17.5, 600))
            p.append(_txt(610, y + 19, result, 17.5, 400))
            p.append(_txt(1300, y + 19, glyph, 16.5, 700, c))
            p.append(_txt(1656, y + 19, src, 15.5, 400, MID, anchor="end"))
            y += 33
        y += 4
    p.append('</svg>')
    return "".join(p)


def matrix():
    """Confidence matrix: what is known, for which agent, at which level."""
    cols = ["GHRH / GHRH\nanalogues", "Hexarelin,\nGHRP-6, ghrelin",
            "Ipamorelin", "Modified GRF(1-29)\nwithout DAC"]
    rows = [
        ("Cellular desensitisation", ["high", "high", "none", "none"]),
        ("Receptor number / recycling", ["high", "mod", "none", "none"]),
        ("Acute human GH response", ["high", "high", "mod", "none"]),
        ("Repeated-dose human response", ["mod", "high", "none", "none"]),
        ("Effect of a glucose load", ["high", "mod", "none", "none"]),
        ("Glycaemic index effect", ["none", "none", "none", "none"]),
    ]
    key = {"high": (GREEN, "well evidenced"), "mod": (AMBER, "limited"),
           "none": (RED, "no evidence")}
    W = 1696
    lw, cw, rh = 430, 300, 62
    H = 128 + len(rows) * rh + 70
    p = ['<svg viewBox="0 0 %d %d" role="img" aria-label="Matrix of evidence '
         'confidence by agent and by level of measurement">' % (W, H)]
    p.append('<rect width="%d" height="%d" fill="%s"/>' % (W, H, PAPER))
    x0 = 40
    for j, c in enumerate(cols):
        x = x0 + lw + j * cw
        for k, line in enumerate(c.split("\n")):
            p.append(_txt(x + cw / 2, 56 + k * 24, line, 18, 800, INK,
                          anchor="middle"))
    p.append('<line x1="%g" y1="110" x2="%g" y2="110" stroke="%s" '
             'stroke-width="2.5"/>' % (x0, x0 + lw + 4 * cw, INK))
    y = 118
    for name, cells in rows:
        p.append(_txt(x0 + 8, y + rh / 2 + 7, name, 20, 600))
        for j, v in enumerate(cells):
            c, _ = key[v]
            x = x0 + lw + j * cw
            p.append('<rect x="%g" y="%g" width="%g" height="%g" fill="%s" '
                     'stroke="%s" stroke-width="2"/>'
                     % (x + 8, y + 7, cw - 16, rh - 14, c, PAPER))
            p.append(_txt(x + cw / 2, y + rh / 2 + 7, key[v][1], 17, 700, PAPER,
                          anchor="middle"))
        y += rh
        p.append('<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="%s" '
                 'stroke-width="1"/>' % (x0, y, x0 + lw + 4 * cw, y, RULE))
    p.append(_txt(x0, y + 40, "Two of the four columns are the compounds this "
                              "review is about. Neither has a single filled "
                              "cell above “limited”.", 19, 600, RED))
    p.append('</svg>')
    return "".join(p)


def timing():
    """Glucose-to-GHRH interval: separate protocol lanes, never one curve."""
    lanes_ = [
        ("30 min", "Masuda 1985", "n = 6", "75 g glucose → GHRH 100 µg IV",
         "23.70 ± 8.46 → 8.12 ± 1.12 ng/mL", "P < 0.01", "down"),
        ("60 min", "Davies 1984", "n = 6", "75 g glucose → hpGRF 10 µg IV",
         "16.5 ± 1.7 → 6.7 ± 1.4 mU/L", "P < 0.05", "down"),
        ("30 / 60 / 120 min", "Valcavi 1994", "n = 10 adults, 10 children",
         "glucose → GHRH 1 µg/kg IV",
         "inhibited / unchanged / augmented", "narrative", "mixed"),
        ("180 min", "Valcavi 1994", "n = 8 adults, 8 children",
         "glucose → GHRH 1 µg/kg IV",
         "adults greatly enhanced; children unchanged", "narrative", "up"),
        ("3.5 h", "Valcavi 1990", "n = 8",
         "100 g glucose → GHRH 50 µg + 100 µg/h",
         "55.2 ± 20.4 → 133.4 ± 29.6 mU/L", "P < 0.02", "up"),
    ]
    rh = 72
    H = 92 + len(lanes_) * rh + 56
    p = ['<svg viewBox="0 0 1696 %d" role="img" aria-label="Glucose to GHRH '
         'challenge interval studies shown as separate protocol lanes">' % H]
    p.append('<rect width="1696" height="%d" fill="%s"/>' % (H, PAPER))
    heads = [(56, "interval"), (300, "study"), (520, "subjects"), (790, "protocol"),
             (1190, "result"), (1600, "")]
    for x, h in heads:
        if h:
            p.append(_txt(x, 30, h.upper(), 16, 800, MID, ls="0.12em"))
    p.append('<line x1="40" y1="46" x2="1656" y2="46" stroke="%s" '
             'stroke-width="2.5"/>' % INK)
    y = 58
    for iv, study, n, proto, result, stat, kind in lanes_:
        c = {"down": RED, "up": GREEN, "mixed": AMBER}[kind]
        p.append('<rect x="40" y="%g" width="8" height="%g" fill="%s"/>'
                 % (y + 8, rh - 20, c))
        p.append(_txt(64, y + 34, iv, 22, 800, c))
        p.append(_txt(64, y + 58, stat, 16, 400, MID))
        p.append(_txt(300, y + 42, study, 19, 600))
        p.append(_txt(520, y + 42, n, 18, 400, MID))
        p.append(_txt(790, y + 42, proto, 18, 400))
        p.append(_txt(1190, y + 42, result, 19, 600, c))
        y += rh
        p.append('<line x1="40" y1="%g" x2="1656" y2="%g" stroke="%s" '
                 'stroke-width="1"/>' % (y, y, RULE))
    p.append(_txt(40, y + 38, "Different subjects, glucose loads, GHRH doses and "
                              "assay units in every lane. These points cannot be "
                              "joined into one curve, and no fasting window can "
                              "be read off them.", 19, 600, RED))
    p.append('</svg>')
    return "".join(p)


def maccario():
    """Maccario 1995: glucose blunts GHRH far more than a GHS."""
    W, H = 800, 430
    x0, y0, y1 = 110, 56, 320
    x1 = 756
    mx = 72.0
    groups = [("GHRH 2 µg/kg", 19.8, 2.4, 5.6, 0.9, "−72%"),
              ("Hexarelin 2 µg/kg", 62.6, 8.0, 38.4, 7.9, "−39%")]
    p = ['<svg viewBox="0 0 %d %d" role="img" aria-label="Peak growth hormone '
         'after GHRH and after hexarelin, with and without an oral glucose '
         'load">' % (W, H)]
    p.append('<rect width="%d" height="%d" fill="%s"/>' % (W, H, PAPER))

    def py(v):
        return y1 - (y1 - y0) * v / mx
    for v in (0, 20, 40, 60):
        p.append('<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="%s" '
                 'stroke-width="1"/>' % (x0, py(v), x1, py(v), RULE))
        p.append(_txt(x0 - 12, py(v) + 6, str(v), 17, 500, MID, anchor="end"))
    p.append('<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="%s" '
             'stroke-width="2"/>' % (x0, y1, x1, y1, INK))
    p.append(_txt(x0 - 12, y0 - 16, "peak GH, µg/L", 18, 700, INK, anchor="end"))
    gw = 300
    for i, (name, a, ae, b, be, drop) in enumerate(groups):
        gx = x0 + 30 + i * (gw + 48)
        for j, (v, e, fill, lab) in enumerate(((a, ae, INK, "alone"),
                                               (b, be, RED, "after 100 g glucose"))):
            x = gx + j * 130
            p.append('<rect x="%g" y="%g" width="104" height="%g" fill="%s"/>'
                     % (x, py(v), y1 - py(v), fill))
            p.append('<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="%s" '
                     'stroke-width="2"/>' % (x + 52, py(v - e), x + 52, py(v + e), INK))
            p.append(_txt(x + 52, py(v + e) - 12, "%.1f" % v, 19, 800, fill,
                          anchor="middle"))
            p.append(_txt(x + 52, y1 + 26, lab, 15, 500, MID, anchor="middle"))
        p.append(_txt(gx + 117, y1 + 54, name, 19, 800, INK, anchor="middle"))
        p.append(_txt(gx + 117, y1 + 78, drop, 20, 800, RED, anchor="middle"))
    p.append(_txt(x0, H - 14, "Mean ± SEM, same 6 men, IV challenges "
                              "[Maccario 1995]. GHRH P < 0.01; hexarelin "
                              "P < 0.05.", 16, 400, MID))
    p.append('</svg>')
    return "".join(p)


def gichain():
    """The inferential chain from glycaemic index to GH, and where it breaks."""
    p = ['<svg viewBox="0 0 1696 300" role="img" aria-label="The chain of '
         'inference from glycaemic index to growth hormone, broken at the '
         'final link">']
    p.append('<rect width="1696" height="300" fill="%s"/>' % PAPER)
    steps = [("Glycaemic index\nof the meal", "established", GREEN,
              "matched meals differ"),
             ("Glucose and\ninsulin curves", "established", GREEN,
              "P = 0.027 and P = 0.001"),
             ("Circulating\nghrelin", "not established", RED,
              "did NOT differ by GI"),
             ("GH output after\na secretagogue", "never tested", RED,
              "no human study")]
    x = 40
    w = 356
    for i, (name, status, c, note) in enumerate(steps):
        p.append('<rect x="%g" y="44" width="%g" height="150" fill="%s" '
                 'stroke="%s" stroke-width="3"/>'
                 % (x, w, PAPER if c == RED else WASH, c))
        for k, line in enumerate(name.split("\n")):
            p.append(_txt(x + 22, 86 + k * 28, line, 22, 800))
        p.append(_txt(x + 22, 158, status.upper(), 16, 800, c, ls="0.1em"))
        p.append(_txt(x + 22, 182, note, 17, 400, MID))
        if i < 3:
            ax = x + w + 6
            if i == 1:
                # broken link
                p.append('<line x1="%g" y1="119" x2="%g" y2="119" stroke="%s" '
                         'stroke-width="3"/>' % (ax, ax + 14, RED))
                p.append('<line x1="%g" y1="92" x2="%g" y2="146" stroke="%s" '
                         'stroke-width="4"/>' % (ax + 20, ax + 6, RED))
                p.append('<line x1="%g" y1="119" x2="%g" y2="119" stroke="%s" '
                         'stroke-width="3" marker-end="url(#arr)"/>'
                         % (ax + 24, ax + 38, RED))
            elif i == 2:
                p.append('<line x1="%g" y1="92" x2="%g" y2="146" stroke="%s" '
                         'stroke-width="4"/>' % (ax + 26, ax + 12, RED))
                p.append('<line x1="%g" y1="119" x2="%g" y2="119" stroke="%s" '
                         'stroke-width="3" stroke-dasharray="6 5" '
                         'marker-end="url(#arr)"/>' % (ax, ax + 38, RED))
            else:
                p.append('<line x1="%g" y1="119" x2="%g" y2="119" stroke="%s" '
                         'stroke-width="3" marker-end="url(#ar)"/>'
                         % (ax, ax + 38, INK))
        x += w + 50
    p.append(_txt(40, 244, "Two broken links. Glycaemic index moves glucose and "
                           "insulin but not ghrelin [Reynolds 2009], and the one "
                           "human study to measure GH after GI-matched meals "
                           "found no difference in 8 men [Li 2004].",
                  19, 600, RED))
    p.append(_txt(40, 276, "The only study in any species tying meal glycaemic "
                           "response to GH secretory timing is in weanling horses "
                           "[Gray 2013].", 18, 400, MID))
    p.append('</svg>')
    return "".join(p)


def inventory(level_counts):
    """Evidence inventory: records by level, and coverage by compound."""
    order = ["direct_human", "indirect_human", "animal", "cellular", "review",
             "other"]
    pretty = {"direct_human": "Direct human", "indirect_human": "Indirect human",
              "animal": "Animal", "cellular": "Cellular",
              "review": "Review", "other": "Analytical chemistry"}
    total = sum(level_counts.get(k, 0) for k in order)
    p = ['<svg viewBox="0 0 1696 470" role="img" aria-label="Evidence inventory '
         'by level and coverage by compound">']
    p.append('<rect width="1696" height="470" fill="%s"/>' % PAPER)
    p.append(_txt(40, 26, "RECORDS BY EVIDENCE LEVEL  (n = %d)" % total, 17, 800,
                  MID, ls="0.12em"))
    x = 40
    full = 1616
    for k in order:
        v = level_counts.get(k, 0)
        if not v:
            continue
        w = full * v / total
        c = {"direct_human": INK, "indirect_human": "#4a4a4a", "animal": "#8a8a8a",
             "cellular": "#b4b4b4", "review": "#d4d4d2", "other": "#e6e6e4"}[k]
        p.append('<rect x="%g" y="42" width="%g" height="64" fill="%s"/>'
                 % (x, w, c))
        if w > 108:
            p.append(_txt(x + 16, 82, "%d" % v, 26, 800,
                          PAPER if k in ("direct_human", "indirect_human", "animal")
                          else INK))
        x += w
    x = 40
    for k in order:
        v = level_counts.get(k, 0)
        if not v:
            continue
        w = full * v / total
        p.append(_txt(x + 2, 128, pretty[k], 16, 600, INK))
        x += w
    # coverage grid
    p.append(_txt(40, 194, "HUMAN PHARMACOLOGICAL COVERAGE BY COMPOUND", 17, 800,
                  MID, ls="0.12em"))
    comp = [("CJC-1295 WITH DAC", 2, "2 randomised trials; PK, GH, IGF-1, pulsatility"),
            ("Hexarelin / GHRP-6 / ghrelin", 2,
             "acute, repeated-dose and glucose-interaction studies in humans"),
            ("Ipamorelin", 1, "1 single-dose PK/PD study; 1 negative phase 2 trial"),
            ("Modified GRF(1-29) without DAC", 0,
             "none — only analytical identification of seized product")]
    y = 214
    for name, score, note in comp:
        c = [RED, AMBER, GREEN][score]
        p.append('<rect x="40" y="%g" width="8" height="52" fill="%s"/>' % (y, c))
        p.append(_txt(64, y + 34, name, 22, 800))
        p.append(_txt(700, y + 34, note, 19, 400, MID))
        y += 62
    p.append(_txt(40, y + 34, "Three of the 44 records have free full text. "
                              "Everything else is paywalled; every route to a "
                              "copy is listed in docs/reading-list.md.",
                  18, 400, MID))
    p.append('</svg>')
    return "".join(p)


def build(level_counts):
    return {
        "pathways": pathways(),
        "dac": dac(),
        "ipacurve": ipacurve(),
        "levels": levels(),
        "ec50": ec50(),
        "lanes": lanes(),
        "rahim": rahim(),
        "matrix": matrix(),
        "timing": timing(),
        "maccario": maccario(),
        "gichain": gichain(),
        "inventory": inventory(level_counts),
    }
