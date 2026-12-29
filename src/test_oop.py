"""Tests every check, example, predict answer and exam answer in The Monster Workshop, in normal Python.
    python3 test_oop.py   -> expect "problems: 0".   Real Pyodide: tests/node_oop.mjs runs run_all() from this file."""
import asyncio, builtins, contextlib, io, json, sys


def plain(code):
    f = io.StringIO()
    err = ""
    with contextlib.redirect_stdout(f):
        try:
            exec(compile(code, "<t>", "exec"), {"__name__": "__main__"})
        except Exception as e:
            err = f"{type(e).__name__}: {e}"
    return " ".join(f.getvalue().split()), err


async def quiet_run(rt, code):
    with contextlib.redirect_stdout(io.StringIO()):
        return json.loads(await rt.run(code))


async def run_all(rt, verbose=False):
    from oop_content import TOPICS, FULL, SPOT, TERMS
    from oop_exam import QUESTIONS, TRACE, EXTRA_CODE, SKELETON
    from solutions_oop import GOOD, BAD, ANSWER
    problems, ran = 0, 0

    def bad(*a):
        nonlocal problems
        problems += 1
        print("PROBLEM", *a)

    async def chk(code, spec):
        nonlocal ran
        ran += 1
        return json.loads(await rt.check(code, json.dumps(spec)))

    specs = {t["id"]: (t["task"]["check"], t["task"]["starter"]) for t in TOPICS}
    specs.update({q["id"]: (q["check"], q["starter"]) for q in QUESTIONS if "check" in q})
    for key, (spec, starter) in specs.items():
        if (await chk(starter, spec))["type"] == "pass": bad("starter passes", key)
        for g in GOOD[key]:
            r = await chk(g, spec)
            if r["type"] != "pass": bad("good answer fails", key, r["msg"])
            r = await quiet_run(rt, g)
            if r["type"] != "ok": bad("good answer doesn't run", key, r)
        if not BAD.get(key): bad("no mistakes listed for", key)
        for b, want in BAD[key]:
            r = await chk(b, spec)
            if r["type"] == "pass" or want not in r["msg"]: bad("mistake", key, "wanted", repr(want), "got", r)
            elif "Details for your teacher" in r["msg"]: bad("check crashed", key, r["msg"])
            elif verbose: print(f"  {key}: {r['msg'][:230]}")
    for t in TOPICS:
        out, err = plain(t["example"])
        if err or not out: bad("example", t["id"], err)
        if (await quiet_run(rt, t["example"]))["type"] != "ok": bad("example in runner", t["id"])
        p = t["predict"]
        out, err = plain(p["code"])
        want = p.get("out", p["o"][p["a"]])
        if err: bad("predict crashes", t["id"], err)
        elif p.get("concept"):
            if out: bad("concept predict prints", t["id"])
        elif out != want: bad("predict", t["id"], repr(out), "!=", repr(want))
        if verbose: print(f"  {t['id']}: predict {out!r}")
    out, err = plain(FULL)
    if err or not out.endswith("Total damage: 36"): bad("finished program", out, err)
    if plain(TRACE) != ("20 35 20", ""): bad("trace question", plain(TRACE))
    if plain(EXTRA_CODE)[1]: bad("AQA extras", plain(EXTRA_CODE))
    if "abstract" not in plain(EXTRA_CODE.replace('# Monster("Nobody")', 'Monster("Nobody")'))[1]: bad("abstract class can be instantiated")
    if not plain(GOOD["q10"][0])[0].endswith("Kingfisher costs 140"): bad("skeleton output", plain(GOOD["q10"][0]))
    if sorted(s[2] for s in SPOT) != sorted(TERMS): bad("spot the term isn't one of each")
    for s in SPOT:   # every code snippet really is in the finished program
        if s[0].startswith(("def", "class", "self", "total", "Dragon")) and s[0] not in FULL: bad("snippet not in the program", s[0])
    for q in QUESTIONS:
        if not q.get("levels") and len(q["ms"]) < q["marks"]: bad("too few mark points", q["id"])
    if sum(q["marks"] for q in QUESTIONS) != 50: bad("total marks")
    # hints on Run, for the changes pupils are told to try
    T = {t["id"]: t["example"] for t in TOPICS}
    for code, want in [(T["method"].replace("describe(self)", "describe()"), "missing self"), (T["init"].replace('("Grub", 30)', '("Grub")'), "'health'"), (T["encap"] + "\nprint(grub.__health)", "encapsulation doing its job"),
                       (T["inherit"].replace("        super().__init__(name, health)\n", ""), "super().__init__"), (T["inherit"] + '\nMonster("G", 1).breathe_fire()', "doesn't have a method called breathe_fire"),
                       (T["attr"].replace("grub.health = 30\n", ""), "health"), (T["class"].replace("    pass\n", ""), "indented"),
                       ("class A:\n    def ask(self):\n        self.x = input('?')\na = A()\na.ask()", "can't use input() inside a class"), ("class A:\n    def go(self):\n        return 1\nprint(A().go > 0)", "brackets are missing"),
                       ("class A:\n    private x\n", "OCR pseudocode"), ("class A:\n    def go(self):\n        return 1\nA.go()", "Make an object first"), ("class A:\n    def go(self, n):\n        return 1\nA().go(1, 2)", "needs 1 value in the brackets, but this line passes 2")]:
        r = await quiet_run(rt, code); ran += 1
        if want not in r.get("hint", ""): bad("hint", repr(want), r)
        elif verbose: print("  hint:", r["hint"][:200])
    print("checks:", len(specs), "| cases run:", ran)
    print("problems:", problems)
    return problems


if __name__ == "__main__":
    import oop_runtime
    sys.exit(bool(asyncio.run(run_all(oop_runtime.load(), "-v" in sys.argv))))
