"""Tests for The Cheque Printer in normal Python: python3 test_cheque.py

Checks every expected answer against an independent number-to-words routine,
then runs the model answer (must pass all five stages) and every typical
mistake (must fail with its stated message).
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cheque_engine as E  # noqa: E402
from solutions_cheque import GOOD, BAD  # noqa: E402

problems = 0

# 1. Independent check of every expected answer (written separately from GOOD).
ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = {2: "twenty", 3: "thirty", 4: "forty", 5: "fifty", 6: "sixty", 7: "seventy", 8: "eighty", 9: "ninety"}


def ref(n):
    th, h, r = n // 1000, n // 100 % 10, n % 100
    bits = []
    if th:
        bits.append(ONES[th] + " thousand")
    if h:
        bits.append(ONES[h] + " hundred")
    if r:
        small = ONES[r] if r < 20 else TENS[r // 10] + ("-" + ONES[r % 10] if r % 10 else "")
        bits.append(("and " if bits else "") + small)
    return " ".join(bits) if bits else "zero"


def ref_cheque(s):
    p, q = (int(x) for x in s.split("."))
    parts = []
    if p:
        parts.append(ref(p) + (" pound" if p == 1 else " pounds"))
    if q:
        parts.append(ref(q) + (" penny" if q == 1 else " pence"))
    w = parts[0] + " only" if len(parts) == 1 else " and ".join(parts)
    return w[0].upper() + w[1:]


cases = 0
for s in E.STAGES:
    for c in s["visible"] + s["hidden"]:
        arg, want = c[0], c[1]
        got = ref_cheque(arg) if s["fn"] == "cheque_words" else ref(arg)
        cases += 1
        if got != want:
            print("expected answer wrong:", s["fn"], arg, want, "ref:", got)
            problems += 1
# the float trap must really bite
for s in ("0.29", "1.15"):
    v = float(s)
    if int(v * 100) - int(v) * 100 == int(s.split(".")[1]):
        print("float trap does not bite for", s)
        problems += 1
print("expected answers checked:", cases)

# 2. Model answer passes every stage, including all earlier stages each time.
for n in range(1, 6):
    r = json.loads(E.test_stage(GOOD, n))
    ok = (not r["err"]) and r["now"]["passed"] and all(e["passed"] for e in r["earlier"])
    if not ok:
        print("GOOD fails stage", n, json.dumps(r)[:800])
        problems += 1
print("model answer: 5 stages")

# 3. Typical mistakes fail with the right message.
for name, code, n, expect in BAD:
    r = json.loads(E.test_stage(code, n))
    try:
        ok = bool(expect(r))
    except Exception as e:  # noqa: BLE001
        ok = False
        print("  expect raised", e)
    if not ok:
        print("BAD not caught as expected:", name, json.dumps(r)[:900])
        problems += 1
print("typical mistakes:", len(BAD))

# 4. run_code works and shows output.
r = json.loads(E.run_code(GOOD))
if r["out"].strip() != "Three hundred and twelve pounds and seventy-five pence" or r["err"]:
    print("run_code output wrong", r)
    problems += 1

print("problems:", problems)
sys.exit(1 if problems else 0)
