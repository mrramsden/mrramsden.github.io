"""The Cheque Printer: test engine.

This exact file is embedded in ks5/cheque-printer.html and runs in Pyodide.
It is also imported by test_cheque.py, so the page and the tests share one copy.

Each stage has visible cases (shown from the start) and hidden "awkward
cheques" that only run once every visible case passes. Testing a stage also
re-runs every earlier stage in full, so a pupil who "fixes" stage 3 by
breaking stage 1 is told straight away.
"""
import ast, io, json, sys, traceback, builtins

STAGES = [
    {
        "fn": "under_twenty", "uses": None,
        "visible": [[3, "three"], [7, "seven"], [12, "twelve"]],
        "hidden": [
            [0, "zero", "Zero is a number too. If your list starts at `one`, every answer is out by one."],
            [11, "eleven", "Eleven and twelve don't follow the -teen pattern, so they need their own words."],
            [13, "thirteen", "Building teens from the units word gives `threeteen`. It's `thirteen`."],
            [15, "fifteen", "Building teens from the units word gives `fiveteen`. It's `fifteen`."],
            [18, "eighteen", "Building teens from the units word gives `eightteen`. It's `eighteen`, with one t."],
            [19, "nineteen", "19 is the top of the range. Check your list really reaches it."],
        ],
    },
    {
        "fn": "under_hundred", "uses": "under_twenty",
        "visible": [[42, "forty-two"], [67, "sixty-seven"], [25, "twenty-five"]],
        "hidden": [
            [40, "forty", "Round tens have no units part: `forty`, not `forty-zero`. And it's `forty`, not `fourty`."],
            [20, "twenty", "Round tens have no units part, so no hyphen and no `zero`."],
            [90, "ninety", "Round tens have no units part, so no hyphen and no `zero`."],
            [80, "eighty", "It's `eighty`, with one t."],
            [15, "fifteen", "Numbers under 20 aren't tens and units. Hand them straight to `under_twenty`."],
            [0, "zero", "Numbers under 20 aren't tens and units. Hand them straight to `under_twenty`."],
            [99, "ninety-nine", "99 is the top of the range. Check your tens list reaches ninety."],
            [51, "fifty-one", "It's `fifty`, not `fivety`."],
        ],
    },
    {
        "fn": "under_thousand", "uses": "under_hundred",
        "visible": [[342, "three hundred and forty-two"], [715, "seven hundred and fifteen"], [864, "eight hundred and sixty-four"]],
        "hidden": [
            [100, "one hundred", "A cheque never says `one hundred and zero`. If the rest is 0, stop after `hundred`."],
            [500, "five hundred", "A cheque never says `and zero`. If the rest is 0, stop after `hundred`."],
            [101, "one hundred and one", "The rest is just 1 here. Does your code still add `and`?"],
            [110, "one hundred and ten", "The rest is 10, which is under 20. `under_hundred` already knows that."],
            [99, "ninety-nine", "No hundreds at all, so no `zero hundred and`. Hand it to `under_hundred`."],
            [0, "zero", "No hundreds at all. Hand it to `under_hundred`, which hands it on to `under_twenty`."],
            [999, "nine hundred and ninety-nine", "999 is the top of the range."],
            [120, "one hundred and twenty", "The rest is a round ten. `under_hundred` should already handle that."],
        ],
    },
    {
        "fn": "to_words", "uses": "under_thousand",
        "visible": [[2345, "two thousand three hundred and forty-five"], [7812, "seven thousand eight hundred and twelve"]],
        "hidden": [
            [1000, "one thousand", "Nothing after the thousands, so stop after `thousand`."],
            [1005, "one thousand and five", "British English says `one thousand and five`. When the rest is under 100, it needs `and`."],
            [3010, "three thousand and ten", "When the rest is under 100, British English adds `and`."],
            [4099, "four thousand and ninety-nine", "When the rest is under 100, British English adds `and`."],
            [2100, "two thousand one hundred", "When the rest has hundreds in it, there's no `and` straight after `thousand`."],
            [999, "nine hundred and ninety-nine", "No thousands at all. Hand it straight to `under_thousand`."],
            [0, "zero", "No thousands at all. Hand it straight to `under_thousand`."],
            [9999, "nine thousand nine hundred and ninety-nine", "9999 is the top of the range."],
        ],
    },
    {
        "fn": "cheque_words", "uses": "to_words",
        "visible": [["45.20", "Forty-five pounds and twenty pence"], ["312.75", "Three hundred and twelve pounds and seventy-five pence"]],
        "hidden": [
            ["1.00", "One pound only", "One pound, not one pounds. And with no pence, the cheque ends with `only`."],
            ["250.00", "Two hundred and fifty pounds only", "No pence, so no `and zero pence`. End with `only`."],
            ["0.29", "Twenty-nine pence only", "If you used `float`, try `print(float(\"0.29\") * 100)`. Computers can't store most decimals exactly. Split the string on the dot instead."],
            ["1.15", "One pound and fifteen pence", "If you used `float`, try `print(float(\"1.15\") * 100)`. Split the string on the dot instead."],
            ["12.01", "Twelve pounds and one penny", "One penny, not one pence."],
            ["2000.05", "Two thousand pounds and five pence", "`05` is five pence, not fifty."],
            ["9999.99", "Nine thousand nine hundred and ninety-nine pounds and ninety-nine pence", "The biggest cheque the printer takes."],
        ],
    },
]

LIMIT = 300000  # lines of pupil code per run before we call it a runaway loop


class TooLong(Exception):
    pass


def _no_input(*a, **k):
    raise RuntimeError("The printer can't type answers for you. Take input() out and test with print() instead.")


def _guarded(fn, *args):
    count = [0]

    def tracer(frame, event, arg):
        if event == "line" and frame.f_code.co_filename == "<your code>":
            count[0] += 1
            if count[0] > LIMIT:
                raise TooLong()
        return tracer

    old = sys.gettrace()
    sys.settrace(tracer)
    try:
        return fn(*args)
    finally:
        sys.settrace(old)


def _friendly(e, tb_lines=True):
    if isinstance(e, TooLong):
        return "Your code was still running after a very long time. Check any `while` loop can actually finish."
    if isinstance(e, RecursionError):
        return "A function kept calling itself and never stopped. Check you call the earlier function, not the same one."
    line = None
    for fr in traceback.extract_tb(e.__traceback__):
        if fr.filename == "<your code>":
            line = fr.lineno
    if isinstance(e, SyntaxError):
        line = e.lineno
    where = f" on line {line}" if line else ""
    msg = f"{type(e).__name__}{where}: {e.msg if isinstance(e, SyntaxError) else e}"
    if isinstance(e, IndentationError):
        msg += " Check the line lines up with the code around it."
    elif isinstance(e, IndexError):
        msg += " Your list may be too short, or the number went past the end of it."
    elif isinstance(e, TypeError) and "concatenate" in str(e):
        msg += " One of the pieces is probably `None`. Did an earlier function `print` instead of `return`?"
    elif isinstance(e, NameError):
        msg += " Check the spelling, and that the function is defined above where you use it."
    return msg


def _load(code):
    """Run the pupil's file. Returns (namespace, printed output, error message or None)."""
    ns = {"__name__": "__main__", "input": _no_input}
    out = io.StringIO()
    old = sys.stdout
    sys.stdout = out
    try:
        compiled = compile(code, "<your code>", "exec")
        _guarded(exec, compiled, ns)
        err = None
    except BaseException as e:  # noqa: BLE001
        err = _friendly(e)
    finally:
        sys.stdout = old
    return ns, out.getvalue(), err


def run_code(code):
    ns, out, err = _load(code)
    return json.dumps({"out": out, "err": err})


def _calls(tree, fn, target):
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == fn:
            for sub in ast.walk(node):
                if isinstance(sub, ast.Call) and isinstance(sub.func, ast.Name) and sub.func.id == target:
                    return True
    return False


def _show(v):
    return repr(v) if not isinstance(v, str) else '"' + v + '"'


def _case(ns, fn, arg, want, tip=None):
    f = ns[fn]
    out = io.StringIO()
    old = sys.stdout
    sys.stdout = out
    try:
        got = _guarded(f, arg)
        err = None
    except BaseException as e:  # noqa: BLE001
        got, err = None, _friendly(e)
    finally:
        sys.stdout = old
    res = {"arg": arg, "want": want, "ok": got == want and err is None}
    if res["ok"]:
        return res
    if err:
        res["got"] = "(crashed)"
        res["why"] = err
    else:
        res["got"] = _show(got)
        printed = out.getvalue().strip()
        if got is None and printed:
            res["why"] = "Your function printed something but returned `None`. Use `return`, not `print`, so later functions can use the words."
        elif got is None:
            res["why"] = "Your function didn't return anything. Is there a `return` for this case?"
        elif not isinstance(got, str):
            res["why"] = "The printer needs words in a string, not " + type(got).__name__ + "."
        elif got.strip() != got:
            res["why"] = "Nearly. There's a space at the start or end. Look for a stray space when you join the pieces."
        elif "  " in got:
            res["why"] = "Nearly. There are two spaces together somewhere."
        elif got.lower() == want.lower():
            res["why"] = "Right words, wrong capital letters." + (" Only the very first letter is a capital." if fn == "cheque_words" else " Stages 1 to 4 are all lower case.")
        elif tip:
            res["why"] = tip
    return res


def _stage(ns, tree, i, full):
    s = STAGES[i]
    fn = s["fn"]
    r = {"stage": i + 1, "fn": fn, "visible": [], "hidden": [], "hidden_count": len(s["hidden"]), "missing": False}
    if not callable(ns.get(fn)):
        r["missing"] = True
        return r
    r["visible"] = [_case(ns, fn, a, w) for a, w in s["visible"]]
    if full or all(c["ok"] for c in r["visible"]):
        r["hidden"] = [_case(ns, fn, a, w, t) for a, w, t in s["hidden"]]
    if s["uses"]:
        r["reuse"] = {"needs": s["uses"], "ok": _calls(tree, fn, s["uses"])}
    r["passed"] = (all(c["ok"] for c in r["visible"]) and len(r["hidden"]) == len(s["hidden"])
                   and all(c["ok"] for c in r["hidden"]) and r.get("reuse", {"ok": True})["ok"])
    return r


def test_stage(code, n):
    """Test stage n (1 to 5), and re-run every earlier stage in full."""
    ns, out, err = _load(code)
    res = {"stage": n, "out": out, "err": err}
    if err:
        return json.dumps(res)
    tree = ast.parse(code)
    res["now"] = _stage(ns, tree, n - 1, False)
    res["earlier"] = [_stage(ns, tree, i, True) for i in range(n - 1)]
    return json.dumps(res)
