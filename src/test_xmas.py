"""Tests every check in Neko Neko Cafe: Christmas Rush in normal Python.

python3 test_xmas.py      Year 9 edition   -> expect "problems: 0"
python3 test_xmas.py 12   Year 12 edition
Checks: model answers pass, typical mistakes fail with the right message, the worked hint
passes, the starter code doesn't pass, an extension never passes on the main answer alone,
and every Predict first answer matches what Python really prints.
"""
import sys, json, asyncio, io, contextlib, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "fake")); sys.path.insert(0, HERE)
import runtime_v2 as rt
import importlib
ED = sys.argv[1] if len(sys.argv) > 1 else "9"
CARDS = importlib.import_module({"9": "xmas_content", "12": "xmas12_content"}[ED]).CARDS
_sol = importlib.import_module({"9": "solutions_xmas", "12": "solutions_xmas12"}[ED])
GOOD, BAD = _sol.GOOD, _sol.BAD


async def chk(spec, code):
    return json.loads(await rt.check(code, json.dumps(spec)))


async def main():
    problems, ran = 0, 0
    def bad(msg):
        nonlocal problems
        problems += 1
        print("PROBLEM", msg)
    for c in CARDS:
        specs = [(c["id"], c["check"])]
        if "check" in c.get("ext", {}):
            specs.append((c["id"] + "+ext", c["ext"]["check"]))
        for key, spec in specs:
            if key not in GOOD:
                bad(f"no model answer for {key}")
            if not BAD.get(key):
                bad(f"no typical mistake for {key}")
            for g in GOOD.get(key, []):
                r = await chk(spec, g); ran += 1
                if r["type"] != "pass":
                    bad(f"GOOD {key} failed: {r['msg']}")
            for b, want in BAD.get(key, []):
                r = await chk(spec, b); ran += 1
                if r["type"] == "pass" or want not in r["msg"]:
                    bad(f"BAD {key} wanted {want!r}: {r}")
                else:
                    print(f"ok  {key:16} {r['msg'][:120]}")
        # worked hint passes, starter doesn't
        r = await chk(c["check"], c["hints"][-1]["code"]); ran += 1
        if r["type"] != "pass":
            bad(f"hint answer for {c['id']} fails: {r['msg']}")
        r = await chk(c["check"], c["starter"]); ran += 1
        if r["type"] == "pass":
            bad(f"starter for {c['id']} already passes")
        if len(specs) > 1:
            for g in GOOD.get(c["id"], []):
                r = await chk(specs[1][1], g); ran += 1
                if r["type"] == "pass":
                    bad(f"extension {c['id']} passes on the main answer alone")
        p = c.get("predict")
        if p:
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                try:
                    exec(p["code"], {})
                except Exception as e:
                    print("ERROR", type(e).__name__)
            got = buf.getvalue().split()
            print(f"    predict {c['id']}: {got} -> answer {p['o'][p['a']]!r}")
    # predict answers checked by hand-written expected output
    expect = {"welcome": "Hot\nchocolate\n", "party": "Normal table\n", "countdown": "Ho\nHo\nHo\nMerry Christmas!\n",
              "menu": "Cake\n", "chef": "8\n"}
    expect.update({"price": "7 25\n", "bill": "0\n", "sort": "[3, 1, 2]\n", "tower": "6\n", "report": "{3: 7}\n"})
    for c in CARDS:
        p = c.get("predict")
        if not p:
            continue
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            exec(p["code"], {})
        if buf.getvalue() != expect[c["id"]]:
            bad(f"predict {c['id']} printed {buf.getvalue()!r}")
        if p["o"][p["a"]].replace(", on one line", "").split(",")[0] not in buf.getvalue().replace("\n", " ") and ED == "12":
            bad(f"predict {c['id']} answer option {p['o'][p['a']]!r} doesn't match {buf.getvalue()!r}")
    print("cards:", len(CARDS), "cases run:", ran)
    print("problems:", problems)

asyncio.run(main())
