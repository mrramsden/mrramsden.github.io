"""Prepare a single-file HTML resource for the site.

    python3 add_static.py SOURCE.html SECTION NAME.html

    python3 add_static.py SOURCE.html ks4 NAME.html --back programming

SECTION is the folder the page lives in: ks3/year-7, ks3/year-8, ks3/year-9, ks4, ks5, games, digital-futures/year-8
or digital-futures/year-9. KS4 and KS5 pages also name their topic page with --back (programming, theory or revision,
and algorithms in KS5), which is where the back link goes by default. The source is kept in src/static/ and the page is
written to ../SECTION/NAME.html. The script:
  - swaps Google Fonts links for the fonts hosted in assets/fonts (no outside requests),
  - adds a small back link at the top, which returns pupils to whichever menu page they came from
    (topic page, Games, Christmas or year page) and otherwise to the default above,
  - adds an empty tab icon so browsers do not ask for a missing favicon,
  - refuses pages that still load anything from another site.
"""
import json, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
LABELS = {"ks3": "Key Stage 3", "ks3/year-7": "Year 7", "ks3/year-8": "Year 8", "ks3/year-9": "Year 9", "ks4": "Key Stage 4", "ks5": "Key Stage 5",
          "digital-futures/year-8": "Year 8 Digital Futures", "digital-futures/year-9": "Year 9 Digital Futures", "games": "Games",
          "ks4/programming": "GCSE Programming", "ks4/theory": "GCSE Theory", "ks4/revision": "GCSE Revision and games",
          "ks5/algorithms": "A Level Algorithms", "ks5/programming": "A Level Programming", "ks5/theory": "A Level Theory",
          "ks5/revision": "A Level Revision and games", "christmas": "Christmas"}

BACK = (
    '<nav class="mr-back" style="font:600 14px/1.4 system-ui,-apple-system,\'Segoe UI\',Roboto,Arial,sans-serif;'
    'padding:8px 16px;max-width:1200px;margin:0 auto">'
    '<a href="{href}" style="color:#1F6FB2;text-decoration:none">&larr; {label}</a></nav>'
)

# Every resource page carries this. When a pupil arrives from a menu page on this site (a topic page,
# Games, Christmas, a year page), the back link (.mr-back or .homelink) sends them back to that page.
# Arriving any other way (from Teams, a bookmark, another resource) keeps the page's own default link.
MENUS = {"/" + k + "/": v for k, v in LABELS.items()}
BACK_SCRIPT = (
    "<script>(function(){try{var r=document.referrer;if(!r||r.indexOf(location.origin)!==0)return;"
    "var p=new URL(r).pathname.replace(/index\\.html$/,''),M=" + json.dumps(MENUS, separators=(",", ":")) + ",k;"
    "for(k in M){if(p.slice(-k.length)===k){var a=document.querySelector('.mr-back a, a.homelink');"
    "if(a){a.href=p;a.innerHTML='&larr; '+M[k];}return;}}}catch(e){}})();</script>"
)
XMAS_BACK = BACK_SCRIPT  # older name, still imported by build_xmas.py


def prepare(html, section, back=None):
    up = "../" * (section.count("/") + 1)  # path from the page back to the site root
    html = re.sub(r'\s*<link[^>]+fonts\.(?:googleapis|gstatic)\.com[^>]*>', "", html)
    html = html.replace("</head>", '<link rel="stylesheet" href="' + up + 'assets/fonts/fonts.css">\n<link rel="icon" href="data:,">\n</head>', 1)
    # default back link: the page's topic page (back="programming") or its own section page
    nav = BACK.format(href=back + "/" if back else "./", label=LABELS[section + "/" + back] if back else LABELS[section]) + BACK_SCRIPT
    html, n = re.subn(r"(<body[^>]*>)", lambda m: m.group(1) + "\n" + nav, html, count=1)
    assert n == 1, "no <body> tag"
    outside = sorted(set(re.findall(r'(?:src|href)\s*=\s*["\'](https?://[^"\']+)', html)))
    outside = [u for u in outside if not u.startswith("http://www.w3.org")]
    assert not outside, "page still loads from outside the site: " + ", ".join(outside)
    return html


if __name__ == "__main__":
    src, section, name = sys.argv[1], sys.argv[2], sys.argv[3]
    back = sys.argv[sys.argv.index("--back") + 1] if "--back" in sys.argv else None  # topic page, e.g. programming
    keep = os.path.join(HERE, "static", name)
    if os.path.abspath(src) != os.path.abspath(keep):
        os.makedirs(os.path.dirname(keep), exist_ok=True)
        shutil.copy(src, keep)
    html = prepare(open(keep, encoding="utf-8").read(), section, back)
    out = os.path.join(ROOT, section, name)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(html)
    print("built", os.path.relpath(out, ROOT), len(html))
