"""Builds Neko Neko Cafe: Christmas Rush, both editions.

python3 build_xmas.py        builds both
python3 build_xmas.py 9      Year 9 only  -> ../ks3/year-9/neko-christmas.html  (content: xmas_content.py)
python3 build_xmas.py 12     Year 12 only -> ../ks5/neko-christmas.html         (content: xmas12_content.py)
The page code is shared: base/xmas_app.js and base/xmas_art.js, with each edition's wording in VARIANTS below.
Test with: python3 test_xmas.py [9|12], then tests/node_xmas.mjs [9|12] (real Pyodide) and tests/xmas_ui.py [9|12] (click-through).
"""
import importlib, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from runner_patch import runner
from add_static import XMAS_BACK

W = os.path.join(HERE, "base") + "/"

VARIANTS = {
    "9": {
        "content": "xmas_content", "out": ("ks3", "year-9", "neko-christmas.html"), "up": "../../",
        "title": "Neko Neko Café: Christmas Rush (Year 9 Python)",
        "home": ("./", "Back to the Year 9 resources", "&larr; Year 9"),
        "page": {"key": "nekoChristmasY9.v1", "app": "neko-christmas", "eyebrow": "Year 9 Python", "subtitle": "Christmas Rush",
                 "intro": "It's the busiest week of the year and the cats have their tinsel on. You're the new kitchen crew. Twelve coding jobs across four shifts: Lesson 1 is the morning, Lesson 2 is the afternoon.",
                 "checkText": "When you think it works, press Check my code. I'll test it with my own customers, some of them awkward.",
                 "certSkills": "print · input · if, elif and else · for and while loops · lists · subroutines"},
    },
    "12": {
        "content": "xmas12_content", "out": ("ks5", "neko-christmas.html"), "up": "../",
        "title": "Neko Neko Café: Christmas Rush (Year 12 Python)",
        "home": ("programming/", "Back to A Level Programming", "&larr; A Level Programming"),
        "page": {"key": "nekoChristmasY12.v1", "app": "neko-christmas-y12", "eyebrow": "Year 12 Python", "subtitle": "Christmas Rush: Head Office",
                 "intro": "Christmas week, and the café has been promoted to its own head office. The cats need proper code this time: every job is a function that returns its answer. Twelve jobs across four shifts: Lesson 1 is the morning, Lesson 2 is the afternoon.",
                 "checkText": "When you think it works, press Check my code. I'll call your function with my own test data, some of it awkward, and tell you exactly what came back.",
                 "certSkills": "functions · validation · dictionaries · 2D lists · bubble sort · binary search · recursion · ciphers"},
    },
}


def jsdump(o):
    return json.dumps(o, ensure_ascii=False).replace("<", "\\u003c")


def read(name):
    return open(W + name, encoding="utf-8").read()


runtime = open(os.path.join(HERE, "runtime_v2.py"), encoding="utf-8").read()
icons = read("icons_base.js").rstrip().rstrip("};").rstrip().rstrip(",") + ","
icons += """
  indent: '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 5h18M11 10h10M11 14h10M3 19h18M3 9.5l4 2.5-4 2.5z" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
  star: '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z" fill="currentColor"/></svg>',
  upload: '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 15V4M7 9l5-5 5 5M5 20h14" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
};
"""

css = read("v2.css") + r"""
/* ================= Neko Neko Cafe: Christmas Rush ================= */
:root{
  --navy:#3A2330; --deep:#5B2C3A; --blue:#B23A42; --mid:#9A6F62; --sky:#F5C9CF;
  --pale:#FBEDE6; --bg:#FFF8EF; --line:#EBD8CB; --amber:#E2A93B; --amber-pale:#FFF4E2;
  --red:#B23A42; --red-pale:#FDECEA; --green:#2C7A55;
  --holly:#2C7A55; --berry:#B23A42; --gold:#E2A93B; --cocoa:#5A3A2E; --cream:#FFFDF8;
}
body{background:var(--bg) radial-gradient(circle at 12px 12px, rgba(178,58,66,.05) 2px, transparent 2.5px) 0 0/28px 28px;font-family:'M PLUS Rounded 1c',"Segoe UI",system-ui,sans-serif;color:var(--navy)}
h1,h2,h3,.brand,.jtitle,.lesson{font-family:'Zen Maru Gothic','M PLUS Rounded 1c',sans-serif}
code{background:var(--pale);color:var(--deep)}
.top{background:var(--navy);gap:12px;box-shadow:0 2px 0 var(--gold)}
.top .brand{margin-right:auto}
.top .brand svg{width:34px;height:34px}
.top .brand small{color:var(--sky)}
.homelink{color:#fff;background:rgba(255,255,255,.12);border-radius:999px;padding:6px 14px;font-weight:600;text-decoration:none;font-size:.9rem;white-space:nowrap}
.homelink:hover{background:rgba(255,255,255,.24)}
.filebar button{background:rgba(255,255,255,.12)}
.filebar button.savebtn{background:var(--gold);color:var(--navy)}
main{max-width:1040px}
.hero{display:flex;gap:24px;align-items:center;background:var(--berry);color:#fff;border-radius:22px;padding:22px 28px;margin-top:18px;position:relative;overflow:hidden;
  background-image:radial-gradient(circle, rgba(255,255,255,.3) 1.6px, transparent 2px),radial-gradient(circle, rgba(255,255,255,.18) 1.2px, transparent 1.6px);background-size:46px 46px,29px 29px;background-position:0 0,13px 19px}
.herocat{flex:none;width:132px;height:132px;background:var(--cream);border-radius:50%;display:grid;place-items:center;border:4px solid var(--gold)}
.herocat svg{width:112px;height:112px}
.hero h1{font-size:2.1rem;margin:2px 0 8px}
.hero h1 span{display:block;font-size:1.3rem;color:var(--gold)}
.hero p{margin:0;max-width:640px}
.eyebrow{text-transform:uppercase;letter-spacing:.12em;font-size:.78rem;font-weight:700;margin:0;opacity:.85}
.howto{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:16px 0}
.howto div{background:#fff;border:1px solid var(--line);border-radius:14px;padding:12px 14px;font-size:.93rem}
.howto b{display:flex;gap:6px;align-items:center;color:var(--berry);margin-bottom:4px}
.prog{display:grid;grid-template-columns:1fr 1fr;gap:10px 18px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:14px 18px}
.prog div{display:grid;grid-template-columns:auto auto 1fr;gap:10px;align-items:center}
.prog b{font-size:1.25rem}.prog small{font-weight:400;color:var(--mid);font-size:.85rem}
.prog .bar{height:12px;background:var(--pale);border-radius:99px;overflow:hidden}
.prog .bar i{display:block;height:100%;background:var(--holly);border-radius:99px;transition:width .4s}
.prog .bar.gold i{background:var(--gold)}
.prog p{grid-column:1/-1;margin:0;color:var(--mid);font-size:.95rem}
.shift{margin-top:26px}
.shift-head{display:flex;align-items:center;gap:12px;flex-wrap:wrap}
.shift-head h2{font-size:1.45rem}
.lesson{background:var(--navy);color:#fff;border-radius:999px;padding:3px 12px;font-size:.8rem;font-weight:700}
.s0 .lesson,.s1 .lesson{background:var(--holly)}.s2 .lesson,.s3 .lesson{background:var(--berry)}
.when{color:var(--mid);font-size:.92rem}
.shiftdone{margin-left:auto;background:#E3F4EC;color:#1C5C42;border-radius:999px;padding:3px 12px;font-weight:700;font-size:.85rem;display:inline-flex;gap:6px;align-items:center}
.shift-intro{margin:4px 0 12px;color:var(--deep)}
.jobs{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
button.job{position:relative;display:flex;flex-direction:column;align-items:flex-start;gap:6px;text-align:left;background:#fff;border:2px solid var(--line);border-radius:18px;padding:16px 16px 14px;font:inherit;color:inherit;cursor:pointer;transition:transform .12s,border-color .12s,box-shadow .12s}
button.job:hover{transform:translateY(-3px);border-color:var(--berry);box-shadow:0 6px 14px rgba(90,58,46,.12)}
button.job:focus-visible{outline:3px solid var(--gold);outline-offset:2px}
button.job.done{border-color:#9CD3B8;background:#F6FCF8}
.jno{position:absolute;top:12px;right:14px;font-family:var(--code);font-size:.8rem;color:var(--mid)}
.badge{position:absolute;top:34px;right:12px;width:28px;height:28px;border-radius:50%;display:grid;place-items:center;color:#fff}
.badge.tick{background:var(--holly)}
.badge.starb{background:var(--gold);color:var(--navy);top:66px}
.jicon{width:64px;height:64px}.jicon svg{width:100%;height:100%}
.jicon.big{width:92px;height:92px;flex:none;background:var(--cream);border-radius:22px;padding:8px;border:2px solid var(--line)}
.jtitle{font-weight:700;font-size:1.12rem}
.jsum{font-size:.93rem;color:var(--deep);flex:1}
.chips{display:flex;gap:6px;flex-wrap:wrap}
.chip{font-size:.75rem;font-weight:700;background:var(--pale);color:var(--deep);border-radius:999px;padding:2px 9px;font-family:var(--code)}
.certwrap{margin-top:30px}
.certwrap.locked .lockcert{display:flex;gap:14px;align-items:center;background:#fff;border:2px dashed var(--line);border-radius:18px;padding:16px 20px;color:var(--mid)}
.lockcert .i{width:28px;height:28px;color:var(--gold)}
.lockcert b{display:block;color:var(--navy)}
.certctl{display:flex;gap:12px;align-items:flex-end;flex-wrap:wrap;margin-bottom:12px}
.certctl label{display:flex;flex-direction:column;gap:4px;font-weight:700;font-size:.9rem}
.certctl input{font:inherit;font-size:1.05rem;padding:8px 12px;border:2px solid var(--line);border-radius:10px;min-width:260px}
.printbtn,.selftick,.crumbs .back,.endnav button{border:0;border-radius:999px;padding:9px 18px;font-weight:700;display:inline-flex;gap:8px;align-items:center;background:var(--navy);color:#fff}
.cert{background:var(--cream);border:10px double var(--holly);border-radius:18px;padding:30px;text-align:center;position:relative}
.certcat{width:96px;height:96px;margin:0 auto}
.cert h2{font-size:2.2rem;color:var(--berry);margin:4px 0 10px}
.certtop{font-family:'Zen Maru Gothic',sans-serif;letter-spacing:.2em;text-transform:uppercase;color:var(--holly);font-weight:700;margin:6px 0 0}
.certname{font-family:'Zen Maru Gothic',sans-serif;font-size:2rem;font-weight:700;border-bottom:2px solid var(--gold);display:inline-block;min-width:60%;margin:6px 0 12px}
.certskills{font-family:var(--code);font-size:.85rem;color:var(--mid)}
.certdate{color:var(--mid)}
.crumbs{display:flex;gap:14px;align-items:center;flex-wrap:wrap;margin-top:18px;color:var(--mid);font-size:.92rem}
.jobhead{display:flex;gap:20px;align-items:center;margin:16px 0 6px}
.jobhead h1{font-size:2rem;margin:2px 0 4px}
.jobhead p{margin:0 0 8px}
.jobhead .eyebrow{color:var(--berry)}
.panel{background:#fff;border:1px solid var(--line);border-radius:18px;padding:20px 24px;margin:16px 0}
.panel h2{display:flex;gap:8px;align-items:center;font-size:1.25rem;margin-bottom:8px;color:var(--deep)}
.panel h2 .i{color:var(--berry)}
.predict{border-top:5px solid var(--gold)}
.extpanel{border-top:5px solid var(--gold);background:#FFFCF4}
.extpanel.locked{display:flex;gap:14px;align-items:center;color:var(--mid);background:#fff;border-top-color:var(--line)}
.extpanel.locked .i{width:26px;height:26px;color:var(--gold)}
.extpanel.locked b{display:block;color:var(--navy)}
.lab{font-size:.78rem;font-weight:700;text-transform:uppercase;letter-spacing:.08em;color:var(--mid);margin:14px 0 4px}
pre.outbox{background:var(--navy);color:#F7E9E2;font-family:var(--code);font-size:14.5px;line-height:1.5;padding:10px 14px;border-radius:10px;margin:0;white-space:pre-wrap}
.note{background:var(--amber-pale);border-radius:10px;padding:10px 14px;font-size:.95rem;margin:10px 0}
.slot{margin-top:6px}
.selftick{margin-top:12px;background:var(--holly)}
.selftick.on{background:#E3F4EC;color:#1C5C42}
.hintbox{margin-top:16px;border-top:1px dashed var(--line);padding-top:12px}
.hinthead{display:flex;gap:6px;align-items:center;color:var(--deep);font-size:.95rem}
.hbtns{display:flex;gap:8px;flex-wrap:wrap;margin:8px 0}
.hb{border:2px solid var(--line);background:#fff;border-radius:999px;padding:6px 14px;font-weight:700;color:var(--deep);display:inline-flex;gap:6px;align-items:center}
.hb:not([disabled]):hover{border-color:var(--berry)}
.hb[disabled]{opacity:.6;cursor:default}
.hint{background:var(--pale);border-radius:12px;padding:10px 14px;margin-top:8px}
.hint p{margin:4px 0}
.htag{font-size:.72rem;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:var(--berry)}
.opts{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:8px 0}
.opt{border:2px solid var(--line);background:#fff;border-radius:10px;padding:9px 14px;text-align:left;font:inherit;font-family:'M PLUS Rounded 1c',sans-serif;font-size:.95rem;color:var(--navy)}
.opt:not([disabled]):hover{border-color:var(--berry)}
.opt.right{border-color:var(--green);background:#E3F4EC}
.opt.wrong{border-color:var(--red);background:var(--red-pale)}
.opt[disabled]{cursor:default}
.linkbtn{background:none;border:0;color:var(--berry);font-weight:700;text-decoration:underline;padding:0}
.endnav{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;margin-top:18px}
.endnav .next{background:var(--berry)}
pre.shaded{background:#fff;color:var(--navy);border:1px solid var(--line);font-family:var(--code);font-size:15px;line-height:22px;padding:10px 14px;border-radius:10px;overflow-x:auto;margin:10px 0}
.ig{display:inline-block;white-space:pre;box-shadow:inset 2px 0 0 rgba(178,58,66,.45)}
.ig.l1{background:rgba(178,58,66,.09)}.ig.l2{background:rgba(44,122,85,.12)}.ig.l3{background:rgba(226,169,59,.18)}
.ig.bad{background:rgba(242,165,65,.55);box-shadow:inset 2px 0 0 var(--amber)}
.edwrap{position:relative;background:#fff;min-width:0}
.edwrap .guides{position:absolute;inset:0;margin:0;padding:10px 12px;font:inherit;line-height:22px;white-space:pre;color:transparent;overflow:hidden;pointer-events:none;tab-size:4}
.edwrap textarea{position:relative;background:transparent!important;width:100%;display:block}
.gut div.lintmark{background:var(--amber-pale);color:#9A5B00;border-radius:4px;padding-right:4px;box-shadow:inset 3px 0 0 var(--amber);cursor:help}
.lint{display:flex;gap:8px;align-items:flex-start;background:var(--amber-pale);border-top:1px solid #F5D9A8;padding:8px 14px;font-size:.92rem;color:#6B4200}
.lint[hidden]{display:none}
.toast{bottom:28px}
@media (max-width:820px){.jobs,.howto{grid-template-columns:1fr 1fr}.prog{grid-template-columns:1fr}.hero{flex-direction:column;text-align:center}}
@media (max-width:560px){.jobs,.howto,.opts{grid-template-columns:1fr}.jobhead{flex-direction:column;align-items:flex-start}}
@media print{
  body{background:#fff}
  .top,.hero,.howto,.prog,.shift,.certctl,.toast,.lockcert{display:none!important}
  main{padding:0;max-width:none}
  .certwrap{margin:0}
  .cert{border-color:var(--holly);-webkit-print-color-adjust:exact;print-color-adjust:exact}
}
"""

def build(v):
    V = VARIANTS[v]
    mod = importlib.import_module(V["content"])
    CARDS, SHIFTS = mod.CARDS, mod.SHIFTS
    cards = [dict(c) for c in CARDS]
    out = os.path.join(HERE, "..", *V["out"])
    html = f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{V["title"]}</title>
<link rel="stylesheet" href="{V["up"]}assets/fonts/fonts.css">
<link rel="icon" href="data:,">
<style>{css}</style>
</head>
<body>
<header class="top">
  <div class="brand"><span style="display:inline-flex;width:34px;height:34px;background:#FFFDF8;border-radius:50%;padding:2px">__CAT__</span>
    Neko Neko Café <small>Christmas Rush</small></div>
  <a class="homelink" href="{V["home"][0]}" title="{V["home"][1]}">{V["home"][2]}</a>{XMAS_BACK}
  <div class="filebar">
    <button class="savebtn" id="saveprog" title="Download your progress to keep for next lesson">__SAVE__ Save progress</button>
    <button id="loadprog" title="Carry on from a progress file you saved">__UPLOAD__ Load progress</button>
    <input type="file" id="loadfile" accept=".json,application/json" hidden>
  </div>
</header>
<main id="page"></main>
<div class="toast" id="toast" hidden role="status"></div>
<script>
const PAGE = {jsdump(V["page"])};\nconst SHIFTS = {jsdump(SHIFTS)};
const CARDS = {jsdump(cards)};
const RUNTIME_PY = {jsdump(runtime)};
const PYODIDE_URL = "https://cdn.jsdelivr.net/pyodide/v0.26.4/full/pyodide.js";
{icons}
{read("xmas_art.js")}
{read("indent_helpers.js")}
{read("xmas_app.js")}
{runner}
route();
</script>
</body>
</html>
"""
    cat_small = "<svg" + read("xmas_art.js").split("cat: `<svg", 1)[1].split("</svg>`", 1)[0] + "</svg>"
    html = html.replace("__CAT__", cat_small.replace('viewBox="0 0 120 120"', 'viewBox="0 0 120 120" width="30" height="30"'))
    html = html.replace("__SAVE__", '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4v11M7 10l5 5 5-5M5 20h14" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    html = html.replace("__UPLOAD__", '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 15V4M7 9l5-5 5 5M5 20h14" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    for bad in ["—", "–"]:
        assert bad not in html.replace(runtime, "").replace(jsdump(runtime), ""), "dash found in page text"
    open(out, "w", encoding="utf-8").write(html)
    print("built", out, len(html))


for v in (sys.argv[1:] or VARIANTS):
    build(v)
