# -*- coding: utf-8 -*-
"""Build index.html, the self-contained slide deck, plus the three style
previews. Run from the repository root:

    python scripts/build_deck.py

The output has no build step, no server requirement, no network dependency and
no external font or script. Open index.html in any modern browser.
"""
import os
import re
import sys
import html

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from studies import STUDIES, CORRECTIONS                       # noqa: E402
from slides_content import SLIDES, SCOPE                        # noqa: E402
import figures                                                  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ---------------------------------------------------------------- references
BIB = sorted(STUDIES, key=lambda x: (x["year"], x["study_id"]))
REFNO = {s["study_id"]: i + 1 for i, s in enumerate(BIB)}
BYID = {s["study_id"]: s for s in STUDIES}


def links(s):
    out = []
    if s.get("pmcid"):
        out.append(("free PDF", "https://pmc.ncbi.nlm.nih.gov/articles/%s/" % s["pmcid"]))
    if s["full_text_access"] == "green_oa_submitted" and s.get("url"):
        out.append(("author version", s["url"]))
    if s["full_text_access"] == "free_html" and s.get("url"):
        out.append(("free HTML", s["url"]))
    if s.get("doi"):
        out.append(("DOI", "https://doi.org/%s" % s["doi"]))
    if s.get("pmid"):
        out.append(("PubMed", "https://pubmed.ncbi.nlm.nih.gov/%s/" % s["pmid"]))
    if not out and s.get("url"):
        out.append(("journal", s["url"]))
    return out


def short_cite(s):
    first = s["authors"].split(",")[0].strip()
    return "%s %d" % (first, s["year"])


def full_cite(s):
    au = s["authors"]
    name = au.split(",")[0].strip()
    if "," in au or ";" in au:
        name += " et al"
    out = "%s. %s. <i>%s</i>. %d" % (html.escape(name), html.escape(s["title"]),
                                     html.escape(s["journal"]), s["year"])
    if s.get("volume"):
        out += ";%s" % html.escape(s["volume"])
        if s.get("issue"):
            out += "(%s)" % html.escape(s["issue"])
        if s.get("pages"):
            out += ":%s" % html.escape(s["pages"])
    return out + "."


def expand_refs(text):
    """Turn {r:study_id} into a numbered, linked reference chip."""
    def sub(m):
        sid = m.group(1)
        if sid not in REFNO:
            raise SystemExit("unknown study_id in slide text: %s" % sid)
        n = REFNO[sid]
        s = BYID[sid]
        return ('<a class="refchip" href="#ref-%d" data-ref="%d" '
                'title="%s">%d</a>' % (n, n, html.escape(short_cite(s)), n))
    return re.sub(r"\{r:([a-z0-9]+)\}", sub, text)


def refs_in(text):
    return [REFNO[m] for m in re.findall(r"\{r:([a-z0-9]+)\}", text)]


# ------------------------------------------------------------------ figures
LEVEL_COUNTS = {}
for s in STUDIES:
    LEVEL_COUNTS[s["evidence_level"]] = LEVEL_COUNTS.get(s["evidence_level"], 0) + 1
FIGS = figures.build(LEVEL_COUNTS)

BADGE = {
    "direct human": ("Direct human evidence", "b-dh"),
    "indirect human": ("Indirect human evidence", "b-ih"),
    "animal": ("Animal evidence", "b-an"),
    "cellular": ("Cellular evidence", "b-ce"),
    "mixed": ("Mixed evidence levels", "b-mx"),
    "synthesis": ("Synthesis", "b-sy"),
    "definitions": ("Definitions", "b-df"),
    "methods": ("Method", "b-df"),
}

CSS = r"""
/* ===========================================================
   FIXED 16:9 STAGE — slides are authored at 1920x1080 and the
   whole stage is scaled to fit. Adapted from the approach in
   robbertvanempel/slides (MIT); no code copied verbatim.
   =========================================================== */
:root{
  --ink:#111111; --mid:#6b6b6b; --rule:#d8d8d8; --red:#ff3300;
  --paper:#ffffff; --wash:#f2f2f0; --green:#1f7a4d; --amber:#b07500;
  --sans: "Helvetica Neue", Helvetica, Arial, "Segoe UI", system-ui, sans-serif;
  --stage-bg:#1b1b1b; --slide-bg:#ffffff;
}
html,body{width:100%;height:100%;margin:0;overflow:hidden;background:var(--stage-bg);
  font-family:var(--sans);-webkit-text-size-adjust:100%;}
.deck-viewport{position:fixed;inset:0;overflow:hidden;background:var(--stage-bg);}
.deck-stage{position:absolute;left:0;top:0;width:1920px;height:1080px;overflow:hidden;
  transform-origin:0 0;background:var(--slide-bg);}
.slide{position:absolute;inset:0;width:1920px;height:1080px;overflow:hidden;display:block;
  visibility:hidden;opacity:0;pointer-events:none;background:var(--slide-bg);color:var(--ink);}
.slide.active{visibility:visible;opacity:1;pointer-events:auto;z-index:1;}
img,video,canvas,svg{max-width:100%;max-height:100%;}

/* ---- Swiss Modern grid ---- */
.slide::before{content:"";position:absolute;left:112px;right:112px;top:0;height:0;}
.pad{position:absolute;left:112px;top:72px;right:112px;bottom:76px;}
.kicker{font-size:19px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;
  color:var(--mid);}
.rule{height:5px;background:var(--red);margin:16px 0 0;width:148px;}
h1.sl{font-size:60px;line-height:1.06;font-weight:800;letter-spacing:-.02em;margin:26px 0 0;
  max-width:1560px;}
h1.sl.small{font-size:50px;}
.claim{font-size:26px;line-height:1.34;font-weight:600;color:var(--ink);margin:22px 0 0;
  max-width:1520px;border-left:5px solid var(--red);padding-left:20px;}
.content{margin-top:30px;font-size:21px;line-height:1.5;}
.cols-2{display:grid;grid-template-columns:1fr 1fr;gap:56px;}
h3{font-size:21px;font-weight:800;letter-spacing:.04em;text-transform:uppercase;
  margin:0 0 12px;color:var(--ink);}
h3+h3,.content h3:not(:first-child){margin-top:26px;}
ul.tight,ol.qlist,ol.takehome{margin:0;padding-left:26px;}
ul.tight li{margin-bottom:11px;}
ol.qlist li{margin-bottom:15px;}
ol.takehome{counter-reset:th;list-style:none;padding-left:0;}
ol.takehome li{counter-increment:th;position:relative;padding-left:78px;margin-bottom:22px;
  font-size:24px;line-height:1.42;}
ol.takehome li::before{content:counter(th);position:absolute;left:0;top:-6px;font-size:46px;
  font-weight:800;color:var(--red);line-height:1;}
.fine{font-size:18px;line-height:1.45;color:var(--mid);margin-top:18px;}
.callout{background:var(--wash);border-left:5px solid var(--ink);padding:20px 24px;margin-bottom:20px;}
.callout.warn{background:#fff4f1;border-left-color:var(--red);}
.callout-k{font-size:16px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;
  color:var(--red);margin-bottom:8px;}
.callout p{margin:0 0 10px;font-size:20px;line-height:1.46;}
.callout p:last-child{margin-bottom:0;}
table.grid{border-collapse:collapse;width:100%;font-size:20px;}
table.grid.small{font-size:18px;}
table.grid th{text-align:left;font-size:16px;font-weight:800;letter-spacing:.1em;
  text-transform:uppercase;color:var(--mid);border-bottom:2.5px solid var(--ink);
  padding:0 16px 10px 0;vertical-align:bottom;}
table.grid td{border-bottom:1px solid var(--rule);padding:13px 16px 13px 0;
  vertical-align:top;line-height:1.4;}
table.grid tr.hot td{background:#fff4f1;}
table.grid tr.hot td:first-child{box-shadow:inset 5px 0 0 var(--red);padding-left:16px;}
.figwrap{margin:4px 0 0;}
.figwrap svg{display:block;width:100%;height:auto;}
.small-fig svg{max-height:398px;}
.slide.dense .content{font-size:19px;}
.slide.dense table.grid{font-size:18px;}
.slide.dense table.grid.small{font-size:16.6px;}
.slide.dense table.grid td{padding:10px 14px 10px 0;}
.slide.dense ul.tight li{margin-bottom:9px;}
.slide.dense .callout p{font-size:18.5px;}
.slide.dense .fine{font-size:17px;margin-top:10px;}
code{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:.92em;
  background:var(--wash);padding:1px 6px;}
a.refchip{display:inline-block;min-width:21px;height:21px;line-height:21px;text-align:center;
  background:var(--ink);color:#fff;font-size:13px;font-weight:700;border-radius:11px;
  text-decoration:none;padding:0 6px;margin:0 1px;vertical-align:1px;}
a.refchip:hover{background:var(--red);}
.r{white-space:nowrap;}

/* ---- title slide ---- */
.slide.title-slide .pad{top:120px;}
.title-slide h1{font-size:84px;line-height:1.02;font-weight:800;letter-spacing:-.025em;
  margin:0;max-width:1480px;}
.title-slide .sub{font-size:28px;line-height:1.38;color:var(--mid);margin-top:30px;
  max-width:1340px;}
.title-meta{position:absolute;left:112px;bottom:116px;right:112px;display:flex;gap:64px;
  border-top:2.5px solid var(--ink);padding-top:22px;}
.title-meta div{font-size:19px;line-height:1.5;}
.title-meta b{display:block;font-size:15px;letter-spacing:.12em;text-transform:uppercase;
  color:var(--mid);font-weight:800;margin-bottom:5px;}
.bigred{position:absolute;right:112px;top:120px;width:300px;height:300px;background:var(--red);}
.title-slide .pad{z-index:2;}

/* ---- bibliography slide ---- */
.biblio-slide .pad{top:64px;bottom:64px;}
.biblio{column-count:3;column-gap:40px;font-size:12.2px;line-height:1.33;margin-top:10px;}
.biblio .b{break-inside:avoid;margin-bottom:6px;padding-left:28px;position:relative;}
.biblio .b .n{position:absolute;left:0;top:0;font-weight:800;color:var(--red);font-size:12.5px;}
.biblio a{color:var(--ink);text-decoration:none;border-bottom:1px solid var(--rule);}
.biblio a:hover{color:var(--red);border-bottom-color:var(--red);}
.biblio .lk{color:var(--mid);}
.oa{background:var(--green);color:#fff;font-size:11px;font-weight:800;padding:1px 5px;
  letter-spacing:.06em;text-transform:uppercase;}

/* ---- badge + footer ---- */
.badge{position:absolute;right:112px;top:72px;font-size:15px;font-weight:800;
  letter-spacing:.1em;text-transform:uppercase;padding:7px 14px;color:#fff;}
.b-dh{background:#1f7a4d;} .b-ih{background:#4a7a1f;} .b-an{background:#b07500;}
.b-ce{background:#7a5c1f;} .b-mx{background:#6b6b6b;} .b-sy{background:#111;}
.b-df{background:#444;}
.foot{position:absolute;left:112px;right:112px;bottom:34px;display:flex;
  justify-content:space-between;align-items:baseline;border-top:1px solid var(--rule);
  padding-top:12px;font-size:15px;color:var(--mid);letter-spacing:.04em;}
.foot .sn{font-weight:800;color:var(--ink);}

/* ---- chrome ---- */
.deck-controls{position:fixed;left:50%;bottom:18px;transform:translateX(-50%);z-index:1000;
  display:flex;gap:8px;align-items:center;background:#000000cc;padding:7px 10px;
  border-radius:999px;backdrop-filter:blur(6px);}
.deck-controls button{all:unset;cursor:pointer;color:#fff;font-family:var(--sans);
  font-size:14px;font-weight:700;padding:5px 11px;border-radius:999px;}
.deck-controls button:hover{background:#ffffff26;}
.deck-controls .count{color:#fff;font-size:14px;font-weight:700;padding:0 6px;}
.deck-controls .count input{all:unset;width:34px;text-align:right;color:#fff;
  border-bottom:1px solid #ffffff55;font-size:14px;font-weight:700;}
.progress{position:fixed;left:0;top:0;height:3px;background:var(--red);z-index:1001;
  transition:width .18s ease;}
body.fs .deck-controls,body.fs .progress{display:none;}
body.fs .deck-viewport{cursor:none;}
.overlay{position:fixed;inset:0;background:#000000d9;z-index:2000;display:none;
  color:#fff;font-size:15px;}
.overlay.open{display:block;}
.sheet{position:absolute;inset:4vh 6vw;background:#141414;border:1px solid #333;
  display:flex;flex-direction:column;}
.sheet header{display:flex;gap:10px;align-items:center;padding:14px 18px;
  border-bottom:1px solid #333;}
.sheet header h2{margin:0;font-size:15px;letter-spacing:.14em;text-transform:uppercase;
  flex:1;font-weight:800;}
.sheet .rows{overflow:auto;flex:1;}
.srow{display:flex;gap:12px;align-items:center;padding:9px 18px;border-bottom:1px solid #232323;
  cursor:pointer;}
.srow:hover{background:#1e1e1e;}
.srow.cur{background:#262626;}
.srow .num{width:34px;color:#888;font-variant-numeric:tabular-nums;}
.srow input[type=text]{all:unset;flex:1;color:#fff;border-bottom:1px solid transparent;}
.srow input[type=text]:focus{border-bottom-color:#666;}
.srow .tag{font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:#aaa;
  border:1px solid #444;padding:1px 6px;}
.sheet button{all:unset;cursor:pointer;padding:6px 12px;border:1px solid #444;font-size:13px;
  font-weight:700;letter-spacing:.06em;text-transform:uppercase;}
.sheet button:hover{background:#262626;}
.sheet button.on{background:#fff;color:#111;border-color:#fff;}
.notes{position:fixed;left:0;right:0;bottom:0;max-height:38vh;overflow:auto;
  background:#111;color:#eee;padding:18px 26px 70px;z-index:900;display:none;
  font-size:15px;line-height:1.55;border-top:3px solid var(--red);}
.notes.open{display:block;}
.notes h4{margin:0 0 8px;font-size:12px;letter-spacing:.14em;text-transform:uppercase;
  color:#ff6a3d;}
.help{max-width:620px;margin:12vh auto;background:#141414;border:1px solid #333;padding:26px 30px;}
.help h2{margin:0 0 14px;font-size:14px;letter-spacing:.14em;text-transform:uppercase;}
.help dl{display:grid;grid-template-columns:120px 1fr;gap:7px 16px;margin:0;}
.help dt{font-weight:700;color:#ff6a3d;}
.help dd{margin:0;color:#ccc;}
.utext{position:absolute;inset:0;background:#000;color:#fff;}

/* ---- narrow portrait: the 16:9 stage scales below readable size ---- */
.rotate{display:none;}
@media (max-width:760px) and (orientation:portrait){
  .rotate{display:flex;position:fixed;left:0;right:0;bottom:62px;z-index:1200;
    justify-content:center;}
  .rotate span{background:#000000e0;color:#fff;font-size:12px;font-weight:700;
    letter-spacing:.08em;text-transform:uppercase;padding:7px 13px;border-radius:999px;}
  .deck-controls{bottom:12px;}
}

/* ---- print: one 16:9 slide per page ---- */
@media print{
  html,body{width:1920px;height:auto;overflow:visible;background:#fff;}
  .deck-viewport{position:static;overflow:visible;background:#fff;}
  .deck-stage{position:static;width:auto;height:auto;transform:none!important;background:none;}
  .slide{position:relative;display:block!important;visibility:visible!important;opacity:1!important;
    pointer-events:auto!important;width:1920px;height:1080px;break-after:page;page-break-after:always;}
  .slide:last-child{break-after:auto;page-break-after:auto;}
  .slide[hidden]{display:none!important;}
  .deck-controls,.progress,.overlay,.notes,.rotate{display:none!important;}
  a.refchip{background:#111!important;-webkit-print-color-adjust:exact;print-color-adjust:exact;}
  *{-webkit-print-color-adjust:exact;print-color-adjust:exact;}
  @page{size:1920px 1080px;margin:0;}
}
@media (prefers-reduced-motion: reduce){
  *,*::before,*::after{animation-duration:.01ms!important;transition-duration:.2s!important;}
}
"""

JS = r"""
(function(){
  'use strict';
  var stage = document.getElementById('stage');
  var viewport = document.getElementById('viewport');
  var slides = Array.prototype.slice.call(document.querySelectorAll('.slide'));
  var prefix = 'slides:' + (document.title || location.pathname);
  var state = {
    mode: 'all',                       // 'all' | 'custom'
    visible: slides.map(function(){ return true; }),
    titles: slides.map(function(s){ return s.getAttribute('data-title') || ''; }),
    deleted: slides.map(function(){ return false; }),
    userSlides: []
  };
  var cur = 0, dirty = false;

  /* ---------- persistence ---------- */
  function load(){
    try{
      var m = localStorage.getItem(prefix + ':visibility-mode');
      if (m) state.mode = m;
      var v = JSON.parse(localStorage.getItem(prefix + ':custom-visible-slides') || 'null');
      if (v) slides.forEach(function(s, i){ if (typeof v[i] === 'boolean') state.visible[i] = v[i]; });
      var t = JSON.parse(localStorage.getItem(prefix + ':custom-slide-titles') || 'null');
      if (t) slides.forEach(function(s, i){ if (t[i]) state.titles[i] = t[i]; });
      var d = JSON.parse(localStorage.getItem(prefix + ':deleted-slides') || 'null');
      if (d) slides.forEach(function(s, i){ if (typeof d[i] === 'boolean') state.deleted[i] = d[i]; });
      var u = JSON.parse(localStorage.getItem(prefix + ':user-text-slides') || 'null');
      if (u && u.length) { state.userSlides = u; }
    }catch(e){ /* a corrupt key must never stop the deck rendering */ }
  }
  function save(){
    try{
      localStorage.setItem(prefix + ':visibility-mode', state.mode);
      localStorage.setItem(prefix + ':custom-visible-slides', JSON.stringify(state.visible));
      localStorage.setItem(prefix + ':custom-slide-titles', JSON.stringify(state.titles));
      localStorage.setItem(prefix + ':deleted-slides', JSON.stringify(state.deleted));
      localStorage.setItem(prefix + ':user-text-slides', JSON.stringify(state.userSlides));
      dirty = false; paintMenu();
    }catch(e){ alert('This browser will not save menu changes (storage blocked).'); }
  }
  function reset(){
    try{
      ['visibility-mode','custom-visible-slides','custom-slide-titles','deleted-slides',
       'user-text-slides'].forEach(function(k){ localStorage.removeItem(prefix + ':' + k); });
    }catch(e){}
    location.reload();
  }

  /* ---------- user text slides ---------- */
  function renderUserSlides(){
    Array.prototype.slice.call(document.querySelectorAll('.slide.user')).forEach(function(n){
      n.parentNode.removeChild(n);
    });
    state.userSlides.forEach(function(u){
      var sec = document.createElement('section');
      sec.className = 'slide user';
      sec.setAttribute('data-slide-id', u.id);
      sec.setAttribute('data-title', u.title || 'Text slide');
      sec.setAttribute('data-kind', 'text');
      sec.setAttribute('data-original-skipped', 'false');
      var d = document.createElement('div');
      d.className = 'utext';
      var t = document.createElement('div');
      t.contentEditable = 'true';
      t.style.cssText = 'position:absolute;left:' + u.x + '%;top:' + u.y + '%;' +
        'transform:translate(-50%,-50%);font-size:' + u.size + 'px;color:' + u.color +
        ';font-weight:300;max-width:80%;line-height:1.2;outline:none;';
      t.textContent = u.text;
      t.addEventListener('input', function(){ u.text = t.textContent; dirty = true; paintMenu(); });
      d.appendChild(t); sec.appendChild(d);
      var after = slides[Math.min(u.after, slides.length - 1)];
      after.parentNode.insertBefore(sec, after.nextSibling);
    });
    slides = Array.prototype.slice.call(document.querySelectorAll('.slide'));
  }
  function addUserSlide(afterIdx){
    var u = { id: 'user-' + Date.now(), after: afterIdx, text: 'New slide',
              color: '#ffffff', x: 50, y: 50, size: 72, title: 'Text slide' };
    state.userSlides.push(u);
    dirty = true; rebuild(); go(afterIdx + 1);
  }

  /* ---------- order and visibility ---------- */
  var order = [];
  function rebuild(){
    renderUserSlides();
    var map = {};
    slides.forEach(function(s, i){ map[i] = s; });
    order = [];
    slides.forEach(function(s, i){
      var isUser = s.classList.contains('user');
      var base = isUser ? -1 : baseIndex(s);
      var del = isUser ? false : state.deleted[base];
      var vis = isUser ? true : (state.mode === 'custom' ? state.visible[base] : true);
      s.hidden = !!(del || !vis);
      if (!s.hidden) order.push(s);
    });
    if (!order.length){ slides[0].hidden = false; order = [slides[0]]; }
    if (cur >= order.length) cur = order.length - 1;
    paint();
  }
  function baseIndex(s){ return parseInt(s.getAttribute('data-slide-index'), 10); }

  function paint(){
    order.forEach(function(s, i){ s.classList.toggle('active', i === cur); });
    slides.forEach(function(s){ if (order.indexOf(s) < 0) s.classList.remove('active'); });
    document.getElementById('cnum').value = String(cur + 1);
    document.getElementById('ctot').textContent = String(order.length);
    document.getElementById('prog').style.width =
      (order.length > 1 ? (cur / (order.length - 1)) * 100 : 100) + '%';
    var n = document.getElementById('notes-body');
    var s = order[cur];
    n.innerHTML = s ? (s.getAttribute('data-notes') || '<i>No notes for this slide.</i>') : '';
    try{ history.replaceState(null, '', '#' + (cur + 1)); }catch(e){}
  }
  function go(i){
    if (!order.length) return;
    cur = Math.max(0, Math.min(order.length - 1, i));
    paint();
  }
  function next(){ go(cur + 1); }
  function prev(){ go(cur - 1); }

  /* ---------- scale to fit ---------- */
  function fit(){
    var w = viewport.clientWidth, h = viewport.clientHeight;
    var s = Math.min(w / 1920, h / 1080);
    stage.style.transform = 'translate(' + ((w - 1920 * s) / 2) + 'px,' +
      ((h - 1080 * s) / 2) + 'px) scale(' + s + ')';
  }
  window.addEventListener('resize', fit);
  window.addEventListener('orientationchange', function(){ setTimeout(fit, 150); });

  /* ---------- keyboard ---------- */
  function typing(e){
    var t = e.target;
    return t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' ||
                 t.tagName === 'SELECT' || t.isContentEditable);
  }
  document.addEventListener('keydown', function(e){
    if (typing(e)){
      if (e.key === 'Escape') e.target.blur();
      return;
    }
    switch(e.key){
      case 'ArrowRight': case 'ArrowDown': case 'PageDown': case ' ':
        e.preventDefault(); next(); break;
      case 'ArrowLeft': case 'ArrowUp': case 'PageUp': case 'Backspace':
        e.preventDefault(); prev(); break;
      case 'Home': e.preventDefault(); go(0); break;
      case 'End': e.preventDefault(); go(order.length - 1); break;
      case 'e': case 'E': e.preventDefault(); toggleMenu(); break;
      case 'f': case 'F': e.preventDefault(); toggleFs(); break;
      case 'n': case 'N': e.preventDefault(); toggleNotes(); break;
      case '?': e.preventDefault(); toggleHelp(); break;
      case 'Escape': closeAll(); break;
    }
  });

  /* ---------- fullscreen ---------- */
  function toggleFs(){
    if (!document.fullscreenElement){
      (document.documentElement.requestFullscreen || function(){}).call(document.documentElement);
    } else { document.exitFullscreen(); }
  }
  document.addEventListener('fullscreenchange', function(){
    document.body.classList.toggle('fs', !!document.fullscreenElement);
    setTimeout(fit, 60);
  });

  /* ---------- touch ---------- */
  var tx = 0, ty = 0, tt = 0;
  viewport.addEventListener('touchstart', function(e){
    if (e.touches.length !== 1) return;
    tx = e.touches[0].clientX; ty = e.touches[0].clientY; tt = Date.now();
  }, {passive:true});
  viewport.addEventListener('touchend', function(e){
    if (!e.changedTouches.length) return;
    var dx = e.changedTouches[0].clientX - tx, dy = e.changedTouches[0].clientY - ty;
    if (Date.now() - tt < 700 && Math.abs(dx) > 55 && Math.abs(dx) > Math.abs(dy) * 1.4){
      if (dx < 0) next(); else prev();
    }
  }, {passive:true});

  /* ---------- menu ---------- */
  var menu = document.getElementById('menu');
  function toggleMenu(){ menu.classList.contains('open') ? menu.classList.remove('open') : openMenu(); }
  function openMenu(){ closeAll(); paintMenu(); menu.classList.add('open'); }
  function paintMenu(){
    var rows = document.getElementById('menu-rows');
    rows.innerHTML = '';
    slides.forEach(function(s){
      var isUser = s.classList.contains('user');
      var bi = isUser ? -1 : baseIndex(s);
      if (!isUser && state.deleted[bi]) return;
      var row = document.createElement('div');
      row.className = 'srow' + (order[cur] === s ? ' cur' : '');
      var num = document.createElement('span');
      num.className = 'num';
      num.textContent = String(slides.indexOf(s) + 1);
      row.appendChild(num);
      var cb = document.createElement('input');
      cb.type = 'checkbox';
      cb.checked = isUser ? true : state.visible[bi];
      cb.disabled = isUser;
      /* Use click, not change: the row's own click handler repaints the menu,
         which detaches this node before a 'change' event would be dispatched. */
      cb.addEventListener('click', function(ev){
        ev.stopPropagation();
        if (isUser){ cb.checked = true; return; }
        var shown = state.visible.filter(function(v, i){ return v && !state.deleted[i]; }).length;
        if (!cb.checked && shown <= 1){ cb.checked = true; return; }
        state.visible[bi] = cb.checked; state.mode = 'custom'; dirty = true;
        rebuild(); paintMenu();
      });
      row.appendChild(cb);
      var ti = document.createElement('input');
      ti.type = 'text';
      ti.value = isUser ? (s.getAttribute('data-title') || '') : state.titles[bi];
      ti.addEventListener('click', function(ev){ ev.stopPropagation(); });
      ti.addEventListener('input', function(){
        if (isUser){ s.setAttribute('data-title', ti.value); }
        else { state.titles[bi] = ti.value; }
        dirty = true; paintSaved();
      });
      row.appendChild(ti);
      var kind = s.getAttribute('data-kind');
      if (kind){
        var tg = document.createElement('span'); tg.className = 'tag'; tg.textContent = kind;
        row.appendChild(tg);
      }
      var del = document.createElement('button');
      del.textContent = 'Delete';
      del.addEventListener('click', function(ev){
        ev.stopPropagation();
        if (order.length <= 1) return;
        if (isUser){
          state.userSlides = state.userSlides.filter(function(u){
            return u.id !== s.getAttribute('data-slide-id'); });
        } else { state.deleted[bi] = true; }
        dirty = true; rebuild(); paintMenu();
      });
      row.appendChild(del);
      row.addEventListener('click', function(){
        var i = order.indexOf(s);
        if (i >= 0) go(i);
        paintMenu();
      });
      rows.appendChild(row);
    });
    document.getElementById('m-all').classList.toggle('on', state.mode === 'all');
    document.getElementById('m-sel').classList.toggle('on', state.mode === 'custom');
    paintSaved();
  }
  function paintSaved(){
    var b = document.getElementById('m-save');
    b.classList.toggle('on', !dirty);
    b.textContent = dirty ? 'Save *' : 'Save';
  }

  /* ---------- overlays ---------- */
  var helpEl = document.getElementById('help');
  var notesEl = document.getElementById('notes');
  function toggleHelp(){ helpEl.classList.contains('open') ? helpEl.classList.remove('open')
                         : (closeAll(), helpEl.classList.add('open')); }
  function toggleNotes(){ notesEl.classList.toggle('open'); }
  function closeAll(){ menu.classList.remove('open'); helpEl.classList.remove('open'); }

  /* ---------- wiring ---------- */
  document.getElementById('b-prev').addEventListener('click', prev);
  document.getElementById('b-next').addEventListener('click', next);
  document.getElementById('b-menu').addEventListener('click', toggleMenu);
  document.getElementById('b-notes').addEventListener('click', toggleNotes);
  document.getElementById('b-help').addEventListener('click', toggleHelp);
  document.getElementById('cnum').addEventListener('change', function(e){
    var v = parseInt(e.target.value, 10);
    if (!isNaN(v)) go(v - 1); else paint();
  });
  document.getElementById('m-all').addEventListener('click', function(){
    state.mode = 'all'; dirty = true; rebuild(); paintMenu(); });
  document.getElementById('m-sel').addEventListener('click', function(){
    state.mode = 'custom'; dirty = true; rebuild(); paintMenu(); });
  document.getElementById('m-save').addEventListener('click', save);
  document.getElementById('m-add').addEventListener('click', function(){
    addUserSlide(slides.indexOf(order[cur])); paintMenu(); });
  document.getElementById('m-reset').addEventListener('click', function(){
    if (confirm('Discard all local menu changes and reload the deck as published?')) reset(); });
  document.getElementById('m-close').addEventListener('click', function(){ closeAll(); });
  helpEl.addEventListener('click', function(e){ if (e.target === helpEl) closeAll(); });

  /* reference chips jump to the bibliography slide */
  document.addEventListener('click', function(e){
    var a = e.target.closest ? e.target.closest('a.refchip') : null;
    if (!a) return;
    e.preventDefault();
    var bib = document.querySelector('.biblio-slide');
    var i = order.indexOf(bib);
    if (i >= 0){
      go(i);
      var t = bib.querySelector('#ref-' + a.getAttribute('data-ref'));
      if (t){
        t.style.background = '#fff0ec';
        setTimeout(function(){ t.style.background = ''; }, 2200);
      }
    }
  });

  /* Read the deep link BEFORE rebuild(), which calls go() and rewrites the
     hash to #1; reading it afterwards always yielded slide 1. */
  var h = parseInt((location.hash || '').replace('#', ''), 10);
  load(); rebuild(); fit();
  if (!isNaN(h) && h >= 1) go(h - 1);
})();
"""

HELP = [("→ ↓ Space", "next slide"), ("← ↑ Backspace", "previous slide"),
        ("Home / End", "first / last slide"), ("E", "slide manager"),
        ("F", "fullscreen"), ("N", "presenter notes"), ("?", "this help"),
        ("Esc", "close overlays"), ("swipe", "next / previous on touch")]


def slide_html(i, s, total):
    sid = s.get("id", "slide-%03d" % (i + 1))
    layout = s.get("layout", "standard")
    kicker = s.get("kicker", "")
    title = s.get("title", "")
    notes = html.escape(s.get("notes", ""))
    cls = "slide"
    if layout == "title":
        cls += " title-slide"
    if layout == "biblio":
        cls += " biblio-slide"
    if s.get("dense"):
        cls += " dense"
    attrs = ('class="%s" data-slide-id="%s" data-slide-index="%d" '
             'data-title="%s" data-original-skipped="false" data-notes="%s"'
             % (cls, sid, i, html.escape(title if layout == "standard" else
                                         (SCOPE["title"] if layout == "title"
                                          else "Bibliography")), notes))

    if layout == "title":
        body = """
  <div class="bigred" aria-hidden="true"></div>
  <div class="pad">
    <div class="kicker">%s &middot; evidence synthesis, not a dosing guide</div>
    <div class="rule"></div>
    <h1>%s</h1>
    <p class="sub">%s</p>
  </div>
  <div class="title-meta">
    <div><b>Prepared by</b>%s</div>
    <div><b>Last literature search</b>%s</div>
    <div><b>Verified records</b>%d, all checked against the published abstract</div>
    <div><b>Free full text</b>3 of %d</div>
    <div><b>Version</b>%s</div>
  </div>""" % (html.escape(kicker), html.escape(SCOPE["title"]),
               html.escape(SCOPE["subtitle"]), html.escape(SCOPE["author"]),
               html.escape(SCOPE["search_date"]), len(STUDIES), len(STUDIES),
               html.escape(SCOPE["version"]))
    elif layout == "biblio":
        items = []
        for s2 in BIB:
            n = REFNO[s2["study_id"]]
            lk = " &middot; ".join('<a href="%s" target="_blank" rel="noopener">%s</a>'
                                   % (u, t) for t, u in links(s2))
            oa = ""
            if s2["full_text_access"] in ("free_pmc", "open_access_cc_by",
                                          "green_oa_submitted", "free_html"):
                oa = ' <span class="oa">free</span>'
            items.append('<div class="b" id="ref-%d"><span class="n">%d</span>%s%s '
                         '<span class="lk">%s</span></div>' % (n, n, full_cite(s2), oa, lk))
        body = """
  <div class="pad">
    <div class="kicker">%s</div>
    <div class="rule"></div>
    <h1 class="sl small">Bibliography &mdash; %d verified records</h1>
    <div class="biblio">%s</div>
  </div>""" % (html.escape(kicker), len(BIB), "".join(items))
    else:
        bod = s["body"]
        if "{corrections}" in bod:
            rows = "".join(
                "<tr><td><b>%s</b></td><td>%s</td><td>%s</td></tr>"
                % (html.escape(c["lead"]), html.escape(c["finding"]),
                   html.escape(c["action"])) for c in CORRECTIONS)
            bod = bod.replace("{corrections}", rows)
        for k, v in FIGS.items():
            bod = bod.replace("{svg:%s}" % k, v)
        bod = expand_refs(bod)
        claim = s.get("claim", "")
        claim_html = ('<p class="claim">%s</p>' % expand_refs(claim)) if claim else ""
        badge = s.get("badge")
        badge_html = ""
        if badge and badge in BADGE:
            lab, cl = BADGE[badge]
            badge_html = '<div class="badge %s">%s</div>' % (cl, html.escape(lab))
        tcls = "sl" + (" small" if len(title) > 62 else "")
        body = """%s
  <div class="pad">
    <div class="kicker">%s</div>
    <div class="rule"></div>
    <h1 class="%s">%s</h1>
    %s
    <div class="content">%s</div>
  </div>""" % (badge_html, html.escape(kicker), tcls, title, claim_html, bod)

    foot = ('\n  <div class="foot"><span>%s &middot; last search %s</span>'
            '<span class="sn">%02d / %02d</span></div>'
            % (html.escape(SCOPE["title"]), html.escape(SCOPE["search_date"]),
               i + 1, total))
    if layout == "title":
        foot = ""
    return "<section %s>%s%s\n</section>" % (attrs, body, foot)


def deck_html():
    total = len(SLIDES)
    body = "\n".join(slide_html(i, s, total) for i, s in enumerate(SLIDES))
    helprows = "".join("<dt>%s</dt><dd>%s</dd>" % (html.escape(k), html.escape(v))
                       for k, v in HELP)
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>%s</title>
<meta name="description" content="%s">
<meta name="author" content="%s">
<style>%s</style>
</head>
<body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7"
 orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#111111"/></marker>
<marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7"
 orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#ff3300"/></marker>
<marker id="bar" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="8" markerHeight="8"
 orient="auto"><rect x="4" y="0" width="2.5" height="10" fill="#ff3300"/></marker>
</defs></svg>

<div class="progress" id="prog"></div>
<div class="rotate" aria-hidden="true"><span>Turn the phone sideways for a readable slide</span></div>
<div class="deck-viewport" id="viewport">
  <div class="deck-stage" id="stage">
%s
  </div>
</div>

<div class="deck-controls" role="toolbar" aria-label="Presentation controls">
  <button id="b-prev" aria-label="Previous slide">&larr;</button>
  <span class="count"><input id="cnum" value="1" aria-label="Go to slide number"
    inputmode="numeric"> / <span id="ctot">1</span></span>
  <button id="b-next" aria-label="Next slide">&rarr;</button>
  <button id="b-menu" aria-label="Slide manager">E</button>
  <button id="b-notes" aria-label="Presenter notes">N</button>
  <button id="b-help" aria-label="Keyboard help">?</button>
</div>

<div class="notes" id="notes" aria-live="polite">
  <h4>Presenter notes</h4>
  <div id="notes-body"></div>
</div>

<div class="overlay" id="menu" role="dialog" aria-label="Slide manager">
  <div class="sheet">
    <header>
      <h2>Slides</h2>
      <button id="m-all">All</button>
      <button id="m-sel">Selection</button>
      <button id="m-add">+ Slide</button>
      <button id="m-save">Save</button>
      <button id="m-reset">Reset</button>
      <button id="m-close">Close</button>
    </header>
    <div class="rows" id="menu-rows"></div>
  </div>
</div>

<div class="overlay" id="help" role="dialog" aria-label="Keyboard shortcuts">
  <div class="help">
    <h2>Keyboard</h2>
    <dl>%s</dl>
    <p style="color:#888;margin:18px 0 0;font-size:13px">Menu changes are stored in this
    browser only and are not shared with anyone else viewing the page.</p>
  </div>
</div>

<script>%s</script>
</body>
</html>
""" % (html.escape(SCOPE["title"]),
       html.escape("Evidence review of receptor desensitisation and carbohydrate effects "
                   "for modified GRF(1-29) without DAC and ipamorelin. Not a dosing guide."),
       html.escape(SCOPE["author"]), CSS, body, helprows, JS)


# ------------------------------------------------------------------ previews
PREVIEW_THEMES = {
    "swiss-modern": dict(
        name="A — Swiss Modern",
        note="Medical-journal minimal. Pure white, pure black, one red accent, visible "
             "grid and asymmetric layout. This is the theme used in index.html.",
        css=":root{--ink:#111111;--mid:#6b6b6b;--rule:#d8d8d8;--red:#ff3300;"
            "--paper:#ffffff;--wash:#f2f2f0;--slide-bg:#ffffff;--stage-bg:#1b1b1b;}"),
    "paper-ink": dict(
        name="B — Paper & Ink",
        note="Editorial academic. Warm cream stock, charcoal text, crimson accent, "
             "serif display face. Reads like a printed review article.",
        css=":root{--ink:#1a1a1a;--mid:#6d6459;--rule:#ddd5c8;--red:#c41e3a;"
            "--paper:#faf9f7;--wash:#f1ede4;--slide-bg:#faf9f7;--stage-bg:#2a2520;}"
            "h1.sl,.title-slide h1{font-family:Georgia,'Times New Roman',serif;"
            "letter-spacing:-.01em;} .claim{font-family:Georgia,serif;font-style:italic;}"),
    "scientific-dark": dict(
        name="C — Scientific Dark",
        note="High-contrast dashboard. Near-black stage, pale type, amber accent. "
             "Built for a dim lecture theatre; costs more ink in print.",
        css=":root{--ink:#f0efec;--mid:#9a978f;--rule:#39372f;--red:#ffb000;"
            "--paper:#17171a;--wash:#202024;--slide-bg:#17171a;--stage-bg:#000000;}"
            "table.grid tr.hot td{background:#2a2118;} .callout.warn{background:#2a2118;}"
            ".badge{color:#17171a;}"),
}


def preview_html(key, theme):
    """A runnable preview with four real slides in the candidate style."""
    picks = [SLIDES[0], SLIDES[2], SLIDES[18], SLIDES[24]]
    body = "\n".join(slide_html(i, s, len(picks)) for i, s in enumerate(picks))
    return """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Style preview %s — %s</title>
<style>%s
%s
.pvbar{position:fixed;left:0;right:0;top:0;z-index:3000;background:#000;color:#fff;
  font-family:var(--sans);font-size:13px;padding:9px 16px;display:flex;gap:18px;align-items:baseline;}
.pvbar b{letter-spacing:.12em;text-transform:uppercase;}
.pvbar span{color:#aaa;}
.deck-viewport{top:36px;}
</style></head>
<body>
<div class="pvbar"><b>%s</b><span>%s</span><span>4 real slides &middot; arrow keys to move</span></div>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7"
 orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#111111"/></marker>
<marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7"
 orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#ff3300"/></marker>
<marker id="bar" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="8" markerHeight="8"
 orient="auto"><rect x="4" y="0" width="2.5" height="10" fill="#ff3300"/></marker>
</defs></svg>
<div class="progress" id="prog"></div>
<div class="deck-viewport" id="viewport"><div class="deck-stage" id="stage">
%s
</div></div>
<div class="deck-controls">
  <button id="b-prev">&larr;</button>
  <span class="count"><input id="cnum" value="1"> / <span id="ctot">1</span></span>
  <button id="b-next">&rarr;</button>
  <button id="b-menu">E</button><button id="b-notes">N</button><button id="b-help">?</button>
</div>
<div class="notes" id="notes"><h4>Presenter notes</h4><div id="notes-body"></div></div>
<div class="overlay" id="menu"><div class="sheet"><header><h2>Slides</h2>
<button id="m-all">All</button><button id="m-sel">Selection</button>
<button id="m-add">+ Slide</button><button id="m-save">Save</button>
<button id="m-reset">Reset</button><button id="m-close">Close</button></header>
<div class="rows" id="menu-rows"></div></div></div>
<div class="overlay" id="help"><div class="help"><h2>Keyboard</h2><dl>%s</dl></div></div>
<script>%s</script>
</body></html>
""" % (key, html.escape(theme["name"]), CSS, theme["css"],
       html.escape(theme["name"]), html.escape(theme["note"]), body,
       "".join("<dt>%s</dt><dd>%s</dd>" % (html.escape(k), html.escape(v))
               for k, v in HELP), JS)


def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full) or ".", exist_ok=True)
    with open(full, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print("wrote %-34s %8.1f KB" % (path, len(text.encode("utf-8")) / 1024.0))


def main():
    # every {r:...} must resolve, or the build fails
    for s in SLIDES:
        refs_in(s.get("body", "") + s.get("claim", ""))
    write("index.html", deck_html())
    for key, theme in PREVIEW_THEMES.items():
        write("previews/%s.html" % key, preview_html(key, theme))
    print("\n%d slides, %d references." % (len(SLIDES), len(BIB)))


if __name__ == "__main__":
    main()
