"""Builds The Monster Workshop (A Level OOP, OCR H446 and AQA 7517).

    python3 build_oop.py                  -> ../ks5/oop-monster-workshop.html (the site page)
    python3 build_oop.py --preview FILE   -> the same page with no site links, to share privately

Content: oop_content.py (topics) and oop_exam.py (exam questions, OCR/AQA comparison, glossary).
Engine: runtime_v2.py through oop_runtime.py, and the shared runner in runner_patch.py. Pages: base/oop_app.js, base/oop_art.js."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import oop_content as c, oop_exam as e, oop_runtime
from solutions_oop import ANSWER, PY
from runner_patch import runner
from add_static import BACK_SCRIPT

W = os.path.join(HERE, "base") + "/"
KEY = "monsterWorkshop.v1"
read = lambda n: open(W + n, encoding="utf-8").read()
dump = lambda o: json.dumps(o, ensure_ascii=False).replace("<", "\\u003c")


def once(s, a, b):
    assert s.count(a) == 1, a[:60]
    return s.replace(a, b)


for t in c.TOPICS:
    t["task"]["answer"] = ANSWER[t["id"]]
for q in e.QUESTIONS:
    if q["id"] in PY:
        q["py"] = PY[q["id"]]

app = read("pack_app.js")
app = once(app, 'const KEY = "pythonRescue.v1";', f'const KEY = "{KEY}";')
app = once(app, "puzzle: {}, quiz: {}, table: {}, conf: {}", "predict: {}, exam: {}, spot: {}")
runner = once(runner, "Press Run to play your program yourself.", "Press Run to try your program yourself.")
pack = open(os.path.join(HERE, "build_pack.py"), encoding="utf-8").read()
shared_css = re.search(r'css = base_css \+ """(.*?)"""', pack, re.S).group(1).replace("\\\\", "\\")   # the Python Rescue styles
icons = read("icons_base.js").rstrip()
icons = icons.rstrip("};").rstrip().rstrip(",") + """,
  indent: '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 5h18M11 10h10M11 14h10M3 19h18M3 9.5l4 2.5-4 2.5z" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
};"""

css = read("v2.css") + shared_css + """
/* ---- Monster Workshop ---- */
.top .brand{margin-right:0}
.dots{padding:2px 0 14px}.dot{cursor:pointer}
.oophero{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:26px;margin:0 0 18px}
.oophero h1{font-size:2.3rem;margin:0}.oophero .btn{margin-top:18px}.btn{cursor:pointer}
.heroart{display:flex;justify-content:center;align-items:center;gap:10px}
.heroart .plan{border:2px dashed #8CCBF5;border-radius:14px;padding:10px;text-align:center;color:#8CCBF5;font-family:var(--code);font-size:.85rem;background:repeating-linear-gradient(0deg,transparent 0 15px,rgba(140,203,245,.13) 15px 16px),repeating-linear-gradient(90deg,transparent 0 15px,rgba(140,203,245,.13) 15px 16px)}
.heroart .plan svg{display:block;width:100%;max-width:140px;height:auto}.harrow{width:42px;flex:none}
.made{display:grid;grid-template-columns:1fr 1fr;gap:4px 10px}.made figure{margin:0;text-align:center}.made svg{width:76px;height:76px}.made figcaption{font-family:var(--code);font-size:.85rem;line-height:1.2}.made small{display:block;color:var(--sky)}
.step .slot,.card>.slot{margin-top:12px}
h3.sub{font-size:1.05rem;margin:20px 0 4px;color:var(--deep)}
.changes{margin:0;padding-left:1.3em}.changes li{margin:6px 0}
.means{display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,1fr);gap:26px;align-items:start}
.learn p:first-child{margin-top:0}.also{background:var(--pale);border-radius:10px;padding:10px 14px;font-size:.95rem}
.dia{margin:0;background:var(--bg);border-radius:12px;padding:14px}.dia figcaption{font-size:.9rem;color:var(--deep);margin-top:10px}
.diarow{display:flex;gap:16px;flex-wrap:wrap;align-items:flex-start}.fam{display:flex;flex-direction:column;align-items:center;flex:1 1 130px}.fam>.dlab{align-self:flex-start}
.dlab{font-size:.85rem;font-weight:700;color:#4B6C90;margin-bottom:4px;display:block}
.kids{display:flex;gap:8px;flex-wrap:wrap;justify-content:center;width:100%}.kids .cls{flex:1 1 90px}.up{width:22px;height:32px;margin:2px 0}
.cls{border:2px solid var(--deep);border-radius:6px;background:#fff;width:100%;font-size:.86rem;overflow:hidden}.cls b{display:block;background:var(--deep);color:#fff;text-align:center;padding:4px 8px}.cls i{display:block;padding:8px;text-align:center;color:#4B6C90}
.cls ul{list-style:none;margin:0;padding:5px 8px;font-family:var(--code);font-size:.82rem;border-top:1px solid var(--line);overflow-wrap:anywhere;min-height:12px}
.objs{flex:1 1 130px;display:flex;flex-direction:column;gap:8px}.objs .dlab{margin:0}.objb{background:#fff;border:2px solid var(--green);border-radius:16px;padding:6px 12px;font-size:.86rem}.objb small{font-weight:400;color:#4B6C90}.objb div{display:flex;justify-content:space-between;gap:8px;font-family:var(--code);font-size:.82rem}
.define{border:2px solid var(--blue);border-radius:12px;padding:12px 16px;margin:0 0 14px;font-size:1.05rem}.define b{display:block;font-size:.88rem;color:var(--blue)}
.boards2{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:16px}.bn{background:var(--bg);border-radius:12px;padding:14px 16px;font-size:.96rem}.bn h3{font-size:1rem;margin:0 0 6px}.bn p{margin:.5em 0}
.bd{display:inline-block;border-radius:6px;padding:1px 9px;font-size:.82rem;font-weight:700;color:#fff;vertical-align:.08em}.bd.ocr{background:#1F6FB2}.bd.aqa{background:#6C55B8}
pre.mini{background:var(--navy);color:#E6F0FB;border-radius:8px;padding:10px 12px;font-family:var(--code);font-size:.8rem;line-height:1.45;overflow-x:auto;margin:8px 0}
.runit summary{cursor:pointer;color:var(--blue);font-weight:600}.hint pre.shaded{max-height:340px;overflow:auto}
.opt{overflow-wrap:anywhere}
.cmp th[scope=row],.glos th[scope=row]{background:none;color:var(--navy);border-bottom:1px solid var(--line);vertical-align:top;font-size:.95rem}
.cmp td{vertical-align:top}.cmp code,.glos code{overflow-wrap:anywhere}
.extra{display:grid;grid-template-columns:1fr 1fr;gap:12px 22px;margin:12px 0}.extra dt,.gaqa dt{font-weight:700;color:var(--deep)}.extra dd,.gaqa dd{margin:0}
.spot small{color:#4B6C90}.spot .why{font-size:.9rem;color:#1C5C42;margin-top:3px}.spot td{overflow-wrap:anywhere}.spot select{width:100%;min-height:36px}
.filter{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin:12px 0 0}.filter button{border:2px solid var(--line);background:#fff;border-radius:999px;padding:6px 16px;font-weight:600;color:var(--navy)}.filter button[aria-pressed=true]{border-color:var(--blue);background:var(--pale)}.filter b{margin-left:auto}
.examq h2{font-size:1.2rem;display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin-bottom:8px}.examq h2 small{margin-left:auto;font-weight:600;font-size:.95rem;color:var(--deep)}.examq ol li{margin:6px 0}
.ans{font-weight:600;display:block;margin:12px 0 4px}.ansbox{width:100%;font:inherit;border:2px solid var(--line);border-radius:10px;padding:10px 12px;color:var(--navy);resize:vertical}.ansbox:focus{border-color:var(--blue);outline:0}
.msbox{margin-top:14px}.ms{background:var(--bg);border-radius:12px;padding:14px 18px}.ms h3{font-size:1.05rem}.ms h4{margin:14px 0 0}.ms .steps input:checked+span{text-decoration:none;color:#1C5C42;font-weight:600}.ms ul:not(.steps){padding-left:1.3em}
.umlwrap{overflow-x:auto}.uml{width:100%;min-width:480px;max-width:640px;font:15px var(--code);fill:var(--navy)}
.ghead{display:flex;justify-content:space-between;gap:12px;align-items:center;flex-wrap:wrap}.gloss h2{font-size:1.1rem;margin-top:16px}.gaqa{display:grid;grid-template-columns:repeat(3,1fr);gap:8px 20px;font-size:.95rem;margin:8px 0 0}
.nav button:focus-visible,.opt:focus-visible,.linkbtn:focus-visible,.hintbtn:focus-visible,.filter button:focus-visible,.resetall:focus-visible,summary:focus-visible{outline:3px solid var(--amber);outline-offset:2px}
a{color:var(--blue)}
@media (max-width:820px){.oophero,.means,.boards2,.extra,.gaqa{grid-template-columns:minmax(0,1fr)}.nav{margin-left:0}}
@media (max-width:600px){main{padding:14px 12px 50px}.card{padding:16px}.top{position:static;padding:10px 12px}.oophero{padding:22px 18px}.oophero h1{font-size:1.9rem}.made svg{width:60px;height:60px}.dots{gap:6px}.dot{width:32px;height:32px}
 .cmp thead,.glos thead{display:none}.cmp tr,.glos tr{display:block;padding:10px 0;border-bottom:1px solid var(--line)}.cmp td,.cmp th[scope=row],.glos td,.glos th[scope=row]{display:block;border:0;padding:3px 0}.cmp td::before,.glos td[data-l]::before{content:attr(data-l) ": ";font-weight:700;color:#4B6C90}}
@media print{@page{size:A4 landscape;margin:9mm}body{background:#fff;font-size:9.5pt;line-height:1.3}.top,.endnav,.dots,#print,.mr-back{display:none!important}main{max-width:none;padding:0}.card{box-shadow:none;padding:0;margin:0}.gloss h1{font-size:15pt}.gloss h2{font-size:11pt;margin-top:7px}
 .ttable{overflow:visible;margin:5px 0}.glos{font-size:9pt!important}.glos th,.glos td,.glos th[scope=row]{padding:2.6px 7px;font-size:9pt}.glos thead th{-webkit-print-color-adjust:exact;print-color-adjust:exact}.glos td{vertical-align:top}.glos th:nth-child(2){width:40%}.bd{-webkit-print-color-adjust:exact;print-color-adjust:exact}.glos code{white-space:nowrap;background:none;padding:0;font-size:8.5pt}.glos th[scope=row]{white-space:nowrap}.gaqa{font-size:9pt;gap:3px 16px;grid-template-columns:repeat(3,1fr)}}
"""

TITLE = "The Monster Workshop"
DESC = "Object-oriented programming in Python from scratch, for A Level: ten ideas, one growing program, real Python in the page, tasks that check themselves, exam questions and a glossary."


def build(preview=False):
    nav = "".join(f'<button data-go="{i}">{n}</button>' for i, n in [("home", "Topics"), ("finished", "Finished program"), ("boards", "OCR and AQA"), ("exam", "Exam questions"), ("glossary", "Glossary")])
    head = f'<meta name="claude:search" content="{DESC} An interactive OOP tutorial with a Python runner, in navy and blue, with cartoon monsters.">' if preview else '<link rel="icon" href="data:,">'
    home = "" if preview else '<a class="homelink" href="programming/" title="Back to A Level Programming">&larr; A Level Programming</a>'
    logo = '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 21c-1-9 1-14 8-14s9 5 8 14zM6 8L4 3l5 3M18 8l2-5-5 3" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><circle cx="9.5" cy="13" r="1.4" fill="currentColor"/><circle cx="14.5" cy="13" r="1.4" fill="currentColor"/></svg>'
    data = "\n".join(f"const {k} = {dump(v)};" for k, v in {"TOPICS": c.TOPICS, "FULL": c.FULL, "TERMS": c.TERMS, "SPOT": c.SPOT, "QUESTIONS": e.QUESTIONS, "COMPARE": e.COMPARE,
        "AQA_ONLY": e.AQA_ONLY, "SLIPS": e.SLIPS, "EXTRA_CODE": e.EXTRA_CODE, "GLOSSARY": e.GLOSSARY, "GLOSSARY_AQA": e.GLOSSARY_AQA, "RUNTIME_PY": oop_runtime.source()}.items())
    return f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITLE}</title>
<meta name="description" content="{DESC}">
{head}
<style>{css}</style>
</head>
<body>
<header class="top"><div class="brand">{logo} {TITLE}</div>
  {home}<nav class="nav" aria-label="Sections">{nav}</nav>
  <button class="resetall" id="resetall" title="Clear all your answers on this computer">Start again</button></header>
{"" if preview else BACK_SCRIPT}
<main id="page"></main>
<script>
{data}
const PYODIDE_URL = "https://cdn.jsdelivr.net/pyodide/v0.26.4/full/pyodide.js";
{icons}
{app}
{runner}
{read("oop_art.js")}
{read("oop_app.js")}
</script>
</body>
</html>
"""


if __name__ == "__main__":
    prev = "--preview" in sys.argv
    out = sys.argv[sys.argv.index("--preview") + 1] if prev else os.path.join(HERE, "..", "ks5", "oop-monster-workshop.html")
    html = build(prev)
    assert "\u2014" not in re.sub(r"const RUNTIME_PY.*", "", html), "em dash in the page"
    open(out, "w", encoding="utf-8").write(html)
    print("built", os.path.relpath(out), len(html))
