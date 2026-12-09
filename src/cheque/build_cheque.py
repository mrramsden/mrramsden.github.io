"""Builds The Cheque Printer page.

    cd src/cheque && python3 build_cheque.py

Embeds cheque_engine.py into template.html, writes ../static/cheque-printer.html,
then publishes it to ks5/ with add_static.py.
"""
import json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cheque_engine as E  # noqa: E402

# What the signed-off cheque shows for each stage (amount in figures, words).
SHOWCASE = [("13.00", "Thirteen pounds only"), ("42.00", "Forty-two pounds only"),
            ("342.00", "Three hundred and forty-two pounds only"),
            ("2345.00", "Two thousand three hundred and forty-five pounds only"),
            ("9999.99", "Nine thousand nine hundred and ninety-nine pounds and ninety-nine pence")]


def js(obj):
    return json.dumps(obj).replace("<", "\\u003c")


info = [{"fn": s["fn"], "visible": s["visible"], "hidden": len(s["hidden"]), "figure": f, "showcase": w}
        for s, (f, w) in zip(E.STAGES, SHOWCASE)]
engine = open(os.path.join(HERE, "cheque_engine.py"), encoding="utf-8").read()
page = open(os.path.join(HERE, "template.html"), encoding="utf-8").read()
page = page.replace("__ENGINE__", js(engine), 1).replace("__STAGES__", js(info), 1)
assert "__ENGINE__" not in page and "__STAGES__" not in page
assert "—" not in page, "em dash in page"
out = os.path.join(HERE, "..", "static", "cheque-printer.html")
open(out, "w", encoding="utf-8").write(page)
subprocess.run([sys.executable, os.path.join(HERE, "..", "add_static.py"), out, "ks5", "cheque-printer.html", "--back", "programming"], check=True)
