# Content for Neko Neko Cafe: Christmas Rush, Year 12 edition (OCR A Level H446, no OOP).
# Every job is a function that returns its answer, and every check calls it with its own test data.
# Tested by test_xmas.py 12 (CPython) and tests/node_xmas.mjs 12 (real Pyodide)
# against the model answers and typical mistakes in solutions_xmas12.py.

# Shared check helpers, pasted in front of each check.
H = r'''
def said(v):
    return repr(v)

async def back(name, *args, inputs=()):
    r = await C.call(name, *args, inputs=inputs)
    return r

def need_return(name, args, r, want):
    if r.ret is None:
        shown_args = ", ".join(repr(a) for a in args)
        if r.out.strip() and want is not None:
            fail(f"I called `{name}({shown_args})`. It printed something but sent nothing back. Use `return`, not `print`, so other code can use the answer.")
        if want is not None:
            fail(f"I called `{name}({shown_args})` and nothing came back. Finish the function with a `return` line.")

def uses_loop(fn):
    return C.count(ast.For, inside=fn) + C.count(ast.While, inside=fn) > 0

def calls_self(fn):
    return C.calls(fn, inside=fn)
'''

PRICES = '{"latte": 320, "hot chocolate": 300, "mince pie": 250, "gingerbread cat": 180, "yule log": 450}'
PRICES_LINE = "# Prices are in pence, so there are no rounding problems\nPRICES = " + PRICES + "\n"

SHIFTS = [
    {"name": "Doors Open", "when": "8am: fairy lights on", "lesson": 1,
     "intro": "Functions, strings and validation. Every job is a function that returns its answer, so other code can use it."},
    {"name": "The Morning Rush", "when": "10am: queue out the door", "lesson": 1,
     "intro": "Lists and dictionaries. Keep track of what everyone is ordering and where they are sitting."},
    {"name": "Lunch Rush", "when": "12pm: every table full", "lesson": 2,
     "intro": "Algorithms. Sort the queue, search the stockroom and fix the staff rota."},
    {"name": "Christmas Eve", "when": "4pm: last orders", "lesson": 2,
     "intro": "Recursion, a Secret Santa cipher and the end-of-night report. Head chef material."},
]

CARDS = []

# ====================================================================
# Shift 1: Doors Open
# ====================================================================
CARDS.append({
    "id": "price", "shift": 0, "icon": "tag", "title": "Price Tags",
    "summary": "Turn a price in pence into a proper price tag.",
    "skills": ["functions", "// and %", "f-strings"],
    "predict": {"q": "What will this print?", "code": 'print(725 // 100, 725 % 100)',
                "o": ["7.25", "7 25", "7 2.5", "725 0"], "a": 1,
                "e": "// is whole-number division (725 // 100 is 7) and % is the remainder (725 % 100 is 25). Exactly what you need for pounds and pence."},
    "brief": "<p>The till stores every price as a whole number of pence, so there are no rounding errors. Write <code>price_label(pence)</code> to <strong>return</strong> it as a price tag.</p>"
             "<p>Pence always need two digits: 5p is <code>£0.05</code>, not <code>£0.5</code>.</p>"
             "<div class=\"note\">Every job on this board is a function. Check my code calls your function with its own test data, so the answer must be <code>return</code>ed, not printed. The <code>print</code> lines at the bottom of the starter are just for you to try it out.</div>",
    "example_label": "What it should send back",
    "example": ">>> price_label(320)\n'£3.20'\n>>> price_label(5)\n'£0.05'\n>>> price_label(1999)\n'£19.99'",
    "starter": "def price_label(pence):\n    # Return pence as text like £3.20\n    return \"\"\n\n# Try it out (these lines are just for you)\nprint(price_label(320))\nprint(price_label(5))\n",
    "hints": [
        {"p": "Pounds are <code>pence // 100</code> and the pence left over are <code>pence % 100</code>. In an f-string, <code>{left:02d}</code> pads <code>left</code> to two digits, so 5 becomes 05."},
        {"p": "Like this:", "code": 'def price_label(pence):\n    pounds = pence // 100\n    left = pence % 100\n    return f"£{pounds}.{left:02d}"\n\nprint(price_label(320))\nprint(price_label(5))'},
    ],
    "check": {"defs_only": True, "win": "Every price tag right, even the 5p ones.", "py": H + r'''
C.need("price_label", 1)
for p, want in [(320, "£3.20"), (250, "£2.50"), (5, "£0.05"), (90, "£0.90"), (1000, "£10.00"), (0, "£0.00"), (1999, "£19.99")]:
    r = await back("price_label", p)
    need_return("price_label", [p], r, want)
    v = r.ret
    if not isinstance(v, str):
        fail(f"I called `price_label({p})` and it sent back {said(v)}, which isn't text. It should send back {said(want)}.")
    if v == want:
        continue
    if not v.startswith("£"):
        fail(f"I called `price_label({p})`. It should send back {said(want)}, starting with a £ sign, but sent back {said(v)}.")
    if "." in v and len(v.split(".")[-1]) == 1:
        fail(f"I called `price_label({p})` and got {said(v)}. The pence need two digits: {said(want)}. Try `{{left:02d}}` in your f-string, or `str(left).zfill(2)`.")
    fail(f"I called `price_label({p})`. It should send back {said(want)}, but sent back {said(v)}.")
'''},
    "ext": {
        "title": "Line up the receipt",
        "brief": "<p>Receipts look neater when the prices line up. Write <code>receipt_line(item, pence)</code> to return the item name, then dots, then the price tag, so the whole line is <strong>exactly 24 characters</strong>. Use your <code>price_label</code> for the price.</p>"
                 "<div class=\"note\"><code>\".\" * 6</code> gives six dots, and <code>len()</code> tells you how long a string is. (Or look up <code>.ljust()</code>.)</div>",
        "example": ">>> receipt_line(\"latte\", 320)\n'latte..............£3.20'\n>>> receipt_line(\"gingerbread cat\", 180)\n'gingerbread cat....£1.80'",
        "check": {"defs_only": True, "win": "A receipt the cats would be proud of.", "py": H + r'''
C.need("price_label", 1)
C.need("receipt_line", 2)
r = await back("price_label", 5)
if r.ret != "£0.05":
    fail("Your `price_label` should still work: `price_label(5)` should send back '£0.05'.")
for item, p, label in [("latte", 320, "£3.20"), ("gingerbread cat", 180, "£1.80"), ("yule log", 4500, "£45.00"), ("tea", 5, "£0.05")]:
    r = await back("receipt_line", item, p)
    need_return("receipt_line", [item, p], r, "x")
    v = r.ret
    if not isinstance(v, str):
        fail(f"`receipt_line({item!r}, {p})` should send back text, but sent back {said(v)}.")
    if not v.startswith(item):
        fail(f"`receipt_line({item!r}, {p})` should start with the item name. Yours: {said(v)}")
    if not v.endswith(label):
        fail(f"`receipt_line({item!r}, {p})` should end with the price tag {label}. Yours: {said(v)}")
    if len(v) != 24:
        fail(f"`receipt_line({item!r}, {p})` gave a line {len(v)} characters long: {said(v)}. It should be exactly 24, so work out the number of dots as 24 minus the other two lengths.")
    middle = v[len(item):len(v) - len(label)]
    if not middle or set(middle) != {"."}:
        fail(f"Between the item and the price there should only be dots. Yours: {said(v)}")
'''},
    },
})

CARDS.append({
    "id": "code", "shift": 0, "icon": "key", "title": "Gift Voucher Codes",
    "summary": "Is this Christmas voucher code real?",
    "skills": ["validation", "slicing", "True / False"],
    "brief": "<p>Christmas vouchers have codes like <code>XMAS2026</code>. Write <code>valid_code(code)</code> to return <code>True</code> if the code is real and <code>False</code> if not. A real code:</p>"
             "<ul><li>is exactly <strong>8 characters</strong> long</li><li>starts with <code>XMAS</code></li><li>ends with <strong>4 digits</strong></li></ul>"
             "<div class=\"note\">Slicing helps: <code>code[:4]</code> is the first four characters and <code>code[4:]</code> is the rest. <code>\"2026\".isdigit()</code> is <code>True</code>.</div>",
    "example_label": "What it should send back",
    "example": ">>> valid_code(\"XMAS2026\")\nTrue\n>>> valid_code(\"XMAS202\")\nFalse\n>>> valid_code(\"XMASABCD\")\nFalse",
    "starter": "def valid_code(code):\n    # 8 characters, starts with XMAS, ends with 4 digits\n    return False\n\nprint(valid_code(\"XMAS2026\"))\nprint(valid_code(\"XMAS202\"))\n",
    "hints": [
        {"p": "Check each rule in turn, and <code>return False</code> as soon as one is broken. If you get to the end, <code>return True</code>. Check the length first, so the slices make sense."},
        {"p": "Like this:", "code": 'def valid_code(code):\n    if len(code) != 8:\n        return False\n    if code[:4] != "XMAS":\n        return False\n    if not code[4:].isdigit():\n        return False\n    return True\n\nprint(valid_code("XMAS2026"))\nprint(valid_code("XMAS202"))'},
    ],
    "check": {"defs_only": True, "win": "No fake vouchers get past you.", "py": H + r'''
C.need("valid_code", 1)
why = {"XMAS2026": "is a real code", "XMAS1234": "is a real code", "XMAS0000": "is a real code",
       "XMAS202": "is only 7 characters", "XMAS20266": "is 9 characters long", "XMAZ2026": "doesn't start with XMAS",
       "SANT2026": "doesn't start with XMAS", "XMASABCD": "ends in letters, not digits",
       "XMAS20a6": "has a letter in the last four", "": "is empty", "XMAS": "is only 4 characters"}
for code in why:
    want = why[code] == "is a real code"
    try:
        r = await back("valid_code", code)
    except CheckFail as e:
        if "IndexError" in str(e):
            fail(f"I called `valid_code({code!r})` and it crashed with an IndexError. Check the length first, before you look at single characters.")
        raise
    v = r.ret
    if v is None:
        fail(f"I called `valid_code({code!r})` and nothing came back. Every path through your function needs to `return True` or `return False`.")
    if not isinstance(v, bool):
        fail(f"I called `valid_code({code!r})` and it sent back {said(v)}. It should send back `True` or `False` (no speech marks).")
    if v != want:
        fail(f"I called `valid_code({code!r})`. That code {why[code]}, so it should send back {want}, but sent back {v}.")
'''},
    "ext": {
        "title": "Sloppy typing",
        "brief": "<p>Customers type codes in lower case, and copy them with spaces at either end. Make <code>valid_code(\" xmas2026 \")</code> return <code>True</code>. Spaces in the <strong>middle</strong> still make it fake.</p>"
                 "<div class=\"note\"><code>.strip()</code> removes spaces from both ends and <code>.upper()</code> makes it capitals.</div>",
        "example": ">>> valid_code(\" xmas2026 \")\nTrue\n>>> valid_code(\"xmas 2026\")\nFalse",
        "check": {"defs_only": True, "win": "Friendly to sloppy typists, strict on fakes.", "py": H + r'''
C.need("valid_code", 1)
for code, want in [(" xmas2026 ", True), ("Xmas1234", True), ("XMAS2026", True), ("  XMAS0001", True),
                   ("xmas 2026", False), ("xmasabcd", False), ("   ", False), ("xmaz2026", False)]:
    r = await back("valid_code", code)
    if r.ret is not want:
        fail(f"I called `valid_code({code!r})`. It should send back {want}, but sent back {said(r.ret)}. Tidy the code with `code = code.strip().upper()` at the start.")
'''},
    },
})

CARDS.append({
    "id": "ask", "shift": 0, "icon": "bell", "title": "Which Table?",
    "summary": "Keep asking until you get a sensible table number.",
    "skills": ["while loops", "try / except", "validation"],
    "brief": "<p>Write <code>ask_int(prompt, low, high)</code>. It asks the question, and keeps asking until the answer is a <strong>whole number</strong> from <code>low</code> to <code>high</code> (both count). Then it <strong>returns</strong> that number as an <code>int</code>.</p>"
             "<p>Bad answers must not crash it: <code>abc</code>, <code>2.5</code> and an empty answer all just get asked again. Print a short message each time so the customer knows why.</p>"
             "<div class=\"note\"><code>int(\"abc\")</code> raises a <code>ValueError</code>. Catch it with <code>try:</code> and <code>except ValueError:</code>.</div>",
    "example_label": "Example run of ask_int(\"Table number? \", 1, 10)",
    "example": "Table number? abc\nPlease type a whole number.\nTable number? 12\nPlease choose from 1 to 10.\nTable number? 7\n(sends back 7)",
    "starter": "def ask_int(prompt, low, high):\n    # Keep asking until the answer is a whole number from low to high\n    # Return it as an int\n    return 0\n\ntable = ask_int(\"Table number? \", 1, 10)\nprint(\"Table\", table, \"it is.\")\n",
    "hints": [
        {"p": "Use <code>while True:</code>. Inside it: ask, then <code>try:</code> turning the answer into an int. In <code>except ValueError:</code> print a message and <code>continue</code>. If the number is in range, <code>return</code> it; otherwise print a message and go round again."},
        {"p": "Like this:", "code": 'def ask_int(prompt, low, high):\n    while True:\n        answer = input(prompt)\n        try:\n            number = int(answer)\n        except ValueError:\n            print("Please type a whole number.")\n            continue\n        if low <= number <= high:\n            return number\n        print(f"Please choose from {low} to {high}.")\n\ntable = ask_int("Table number? ", 1, 10)\nprint("Table", table, "it is.")'},
    ],
    "check": {"defs_only": True, "win": "Bulletproof. Nothing a customer types can crash it.", "py": H + r'''
C.need("ask_int", 3)
for low, high, typed, want in [(1, 10, ["5"], 5), (1, 10, ["abc", "5"], 5), (1, 10, ["0", "11", "10"], 10), (1, 10, ["1"], 1),
                               (1, 10, ["2.5", "-3", "7"], 7), (1, 10, ["", "seven", "3"], 3), (2, 4, ["1", "5", "4"], 4)]:
    said_typed = ", ".join(repr(t) for t in typed)
    try:
        r = await back("ask_int", "Table number? ", low, high, inputs=typed)
    except CheckFail as e:
        m = str(e)
        if "ValueError" in m:
            fail(f"I called `ask_int(\"Table number? \", {low}, {high})` and typed {said_typed}. It crashed with a ValueError. Put the `int()` inside `try:` and catch it with `except ValueError:` so a bad answer just asks again.")
        if "kept asking" in m:
            fail(f"I called `ask_int(\"Table number? \", {low}, {high})` and typed {said_typed}. It should accept {want}, but it kept asking. Both ends count: use `low <= number <= high`.")
        raise
    v = r.ret
    if v is None:
        fail(f"I typed {said_typed} and nothing came back. Once the answer is good, `return` it.")
    if isinstance(v, str):
        fail(f"I typed {said_typed} and it sent back the text {said(v)}. Send back the number, made with `int()`.")
    if v != want:
        fail(f"I called `ask_int(\"Table number? \", {low}, {high})` and typed {said_typed}. It should send back {want}, but sent back {said(v)}. Anything outside {low} to {high} should be asked again.")
    if r.used != len(typed):
        fail(f"I typed {said_typed}. It should ask {len(typed)} times, but asked {r.used}.")
'''},
    "ext": {
        "title": "Three strikes",
        "brief": "<p>Some customers will never give a sensible answer. After <strong>3 bad answers</strong> in a row, print <code>Let's start again.</code> and return <code>None</code>. Bad numbers and out-of-range numbers both count as strikes.</p>",
        "example": "Table number? a\nPlease type a whole number.\nTable number? b\nPlease type a whole number.\nTable number? 99\nPlease choose from 1 to 10.\nLet's start again.\n(sends back None)",
        "check": {"defs_only": True, "win": "Three strikes and they're out. Politely.", "py": H + r'''
C.need("ask_int", 3)
for typed, want in [(["a", "b", "c"], None), (["a", "b", "4"], 4), (["0", "x", "11"], None), (["7"], 7), (["99", "6"], 6)]:
    said_typed = ", ".join(repr(t) for t in typed)
    try:
        r = await back("ask_int", "Table number? ", 1, 10, inputs=typed)
    except CheckFail as e:
        if "kept asking" in str(e):
            fail(f"I typed {said_typed}, three bad answers, but it kept asking. Count the strikes, and after 3 return `None`.")
        raise
    if r.ret != want:
        fail(f"I typed {said_typed} for a table from 1 to 10. It should send back {said(want)}, but sent back {said(r.ret)}.")
    if r.used != len(typed):
        fail(f"I typed {said_typed}. It should ask exactly {len(typed)} times, but asked {r.used}.")
'''},
    },
})

# ====================================================================
# Shift 2: The Morning Rush
# ====================================================================
CARDS.append({
    "id": "bill", "shift": 1, "icon": "receipt", "title": "Add Up the Bill",
    "summary": "Look up every item in the price list and total it.",
    "skills": ["dictionaries", "lists", "for loops"],
    "predict": {"q": "What will this print?", "code": 'stock = {"pie": 3}\nprint(stock.get("cake", 0))',
                "o": ["0", "None", "An error: KeyError", "3"], "a": 0,
                "e": "stock[\"cake\"] would crash with a KeyError, but .get() sends back the default you give it (here 0) when the key isn't there."},
    "brief": "<p>The prices live in a dictionary. Write <code>bill_total(order)</code>: <code>order</code> is a list of item names, and it returns the total in <strong>pence</strong>.</p>"
             "<p>Anything not in <code>PRICES</code> (someone always asks for pizza) is skipped, not charged and not crashed on. Look every price up in <code>PRICES</code>, so a price change only needs one edit.</p>",
    "example_label": "What it should send back",
    "example": ">>> bill_total([\"latte\", \"mince pie\"])\n570\n>>> bill_total([\"latte\", \"pizza\"])\n320\n>>> bill_total([])\n0",
    "starter": PRICES_LINE + "\ndef bill_total(order):\n    # Add up the price of every item in the order list\n    return 0\n\nprint(bill_total([\"latte\", \"mince pie\"]))\n",
    "hints": [
        {"p": "Start <code>total = 0</code>, loop <code>for item in order:</code>, and if <code>item in PRICES</code>, add <code>PRICES[item]</code>. Return the total after the loop."},
        {"p": "Like this:", "code": PRICES_LINE + '\ndef bill_total(order):\n    total = 0\n    for item in order:\n        if item in PRICES:\n            total = total + PRICES[item]\n    return total\n\nprint(bill_total(["latte", "mince pie"]))'},
    ],
    "check": {"defs_only": True, "win": "Every bill right, and the pizza fans aren't charged.", "py": H + r'''
C.need("bill_total", 1)
if not isinstance(ns.get("PRICES"), dict):
    fail("Keep the `PRICES` dictionary at the top of your code, as in the starter.")
for order, want in [(["latte", "mince pie"], 570), ([], 0), (["yule log"] * 3, 1350), (["hot chocolate", "gingerbread cat", "latte"], 800),
                    (["latte", "pizza"], 320), (["sprouts"], 0)]:
    try:
        r = await back("bill_total", order)
    except CheckFail as e:
        if "KeyError" in str(e):
            fail(f"I called `bill_total({order!r})` and it crashed with a KeyError: something isn't on the price list. Check `if item in PRICES:` before you look it up.")
        raise
    need_return("bill_total", [order], r, want)
    v = r.ret
    if isinstance(v, str):
        fail(f"`bill_total({order!r})` sent back text, {said(v)}. Send back the number of pence, {want}.")
    if v != want:
        fail(f"I called `bill_total({order!r})`. It should send back {want} pence, but sent back {said(v)}.")
old = dict(ns["PRICES"])
ns["PRICES"]["latte"] = 999
try:
    r = await back("bill_total", ["latte", "latte"])
finally:
    ns["PRICES"].clear(); ns["PRICES"].update(old)
if r.ret != 1998:
    fail("I put the price of a latte up to 999 in `PRICES`, but your total didn't change. Look every price up in the dictionary with `PRICES[item]` instead of typing numbers.")
'''},
    "ext": {
        "title": "Three for two",
        "brief": "<p>Christmas offer: mince pies are <strong>3 for the price of 2</strong>. Every third mince pie in an order is free (so 4 pies cost the same as 3, and 6 cost the same as 4). Change <code>bill_total</code> to take it off.</p>"
                 "<div class=\"note\"><code>order.count(\"mince pie\")</code> counts them, and <code>// 3</code> tells you how many are free.</div>",
        "example": ">>> bill_total([\"mince pie\", \"mince pie\", \"mince pie\"])\n500\n>>> bill_total([\"mince pie\"] * 4)\n750",
        "check": {"defs_only": True, "win": "Offer applied. Mince pie fans everywhere rejoice.", "py": H + r'''
C.need("bill_total", 1)
for order, want in [(["mince pie"] * 3, 500), (["mince pie"] * 4, 750), (["mince pie"] * 6, 1000), (["mince pie"] * 2, 500),
                    (["mince pie", "latte", "mince pie", "mince pie"], 820), (["latte"], 320), ([], 0), (["mince pie", "pizza"], 250)]:
    r = await back("bill_total", order)
    if r.ret != want:
        n = order.count("mince pie")
        fail(f"I called `bill_total({order!r})`. That has {n} mince pie{'' if n == 1 else 's'}, {n // 3} of them free, so it should send back {want}. Yours sent back {said(r.ret)}.")
'''},
    },
})

CARDS.append({
    "id": "tally", "shift": 1, "icon": "ticket", "title": "Tally the Orders",
    "summary": "Count how many of each thing has been ordered.",
    "skills": ["dictionaries", "counting"],
    "brief": "<p>At the end of the morning the chef wants to know what's selling. Write <code>tally(orders)</code>: it takes a list of item names and returns a <strong>dictionary</strong> of how many times each one appears.</p>"
             "<p>Only include items that were actually ordered. An empty list gives an empty dictionary.</p>",
    "example_label": "What it should send back",
    "example": ">>> tally([\"latte\", \"mince pie\", \"latte\"])\n{'latte': 2, 'mince pie': 1}\n>>> tally([])\n{}",
    "starter": "def tally(orders):\n    # Return a dictionary: item name -> how many times it was ordered\n    return {}\n\nprint(tally([\"latte\", \"mince pie\", \"latte\"]))\n",
    "hints": [
        {"p": "Start with <code>counts = {}</code>. For each item: if it's already a key, add 1 to it; if not, set it to 1. (Or in one line: <code>counts[item] = counts.get(item, 0) + 1</code>.)"},
        {"p": "Like this:", "code": 'def tally(orders):\n    counts = {}\n    for item in orders:\n        if item in counts:\n            counts[item] = counts[item] + 1\n        else:\n            counts[item] = 1\n    return counts\n\nprint(tally(["latte", "mince pie", "latte"]))'},
    ],
    "check": {"defs_only": True, "win": "The chef knows exactly what's selling.", "py": H + r'''
C.need("tally", 1)
for orders, want in [(["latte", "mince pie", "latte"], {"latte": 2, "mince pie": 1}), ([], {}), (["tea"] * 4, {"tea": 4}),
                     (["a", "b", "c", "b", "a", "b"], {"a": 2, "b": 3, "c": 1})]:
    try:
        r = await back("tally", orders)
    except CheckFail as e:
        if "KeyError" in str(e):
            fail(f"I called `tally({orders!r})` and it crashed with a KeyError. The first time you see an item it isn't a key yet: set it to 1 instead of adding 1.")
        raise
    need_return("tally", [orders], r, want)
    v = r.ret
    if not isinstance(v, dict):
        fail(f"`tally({orders!r})` should send back a dictionary, but sent back {said(v)}.")
    if v == want:
        continue
    if set(v) == set(want) and all(v[k] == want[k] - 1 for k in want):
        fail(f"I called `tally({orders!r})`. Every count is 1 too low: {said(v)}. The first time you see an item, it has been ordered once, so start it at 1.")
    if set(v) > set(want):
        fail(f"I called `tally({orders!r})` and got {said(v)}. Only include things that were actually ordered.")
    fail(f"I called `tally({orders!r})`. It should send back {said(want)}, but sent back {said(v)}.")
'''},
    "ext": {
        "title": "Best seller",
        "brief": "<p>Write <code>most_popular(orders)</code> to return the item ordered most often. Use your <code>tally</code>. If there's a tie, the one that comes first <strong>alphabetically</strong> wins. An empty list returns <code>None</code>.</p>",
        "example": ">>> most_popular([\"tea\", \"latte\", \"latte\"])\n'latte'\n>>> most_popular([\"tea\", \"latte\", \"latte\", \"tea\"])\n'latte'\n>>> most_popular([])\nNone",
        "check": {"defs_only": True, "win": "Best seller found, ties and all.", "py": H + r'''
C.need("tally", 1)
C.need("most_popular", 1)
for orders, want, note in [(["tea", "latte", "latte"], "latte", ""), (["tea", "latte", "latte", "tea"], "latte", " It's a tie, so the one first alphabetically wins."),
                           (["yule log", "mince pie", "yule log", "mince pie"], "mince pie", " It's a tie, so the one first alphabetically wins."),
                           (["tea"], "tea", ""), (["b", "c", "c", "a", "c"], "c", ""), ([], None, " There's nothing to choose from.")]:
    r = await back("most_popular", orders)
    if r.ret != want:
        fail(f"I called `most_popular({orders!r})`. It should send back {said(want)}, but sent back {said(r.ret)}.{note}")
'''},
    },
})

TABLES = '[["Ana", "Ben"], ["Cat", "Dev", "Eli"], [], ["Fay"]]'
CARDS.append({
    "id": "seats", "shift": 1, "icon": "advent", "title": "The Seating Plan",
    "summary": "Find which table a guest is sitting at.",
    "skills": ["2D lists", "nested loops"],
    "brief": "<p>The Christmas Eve seating plan is a <strong>list of lists</strong>: each inner list is one table. Write <code>find_guest(tables, name)</code> to return the table number the guest is at, counting tables <strong>from 1</strong>. If they aren't on the plan, return <code>-1</code>.</p>"
             "<p>Some tables are empty, and that's fine.</p>",
    "example_label": "What it should send back",
    "example": ">>> find_guest(TABLES, \"Ana\")\n1\n>>> find_guest(TABLES, \"Eli\")\n2\n>>> find_guest(TABLES, \"Zed\")\n-1",
    "starter": "TABLES = " + TABLES + "\n\ndef find_guest(tables, name):\n    # Return the table number (counting from 1), or -1 if not found\n    return -1\n\nprint(find_guest(TABLES, \"Eli\"))\n",
    "hints": [
        {"p": "Loop over the table positions with <code>for t in range(len(tables)):</code>, and check <code>if name in tables[t]:</code>. Positions start at 0 but table numbers start at 1. Only return -1 once you've checked <strong>every</strong> table."},
        {"p": "Like this:", "code": "TABLES = " + TABLES + '\n\ndef find_guest(tables, name):\n    for t in range(len(tables)):\n        for guest in tables[t]:\n            if guest == name:\n                return t + 1\n    return -1\n\nprint(find_guest(TABLES, "Eli"))'},
    ],
    "check": {"defs_only": True, "win": "Every guest found. Nobody eats their turkey standing up.", "py": H + r'''
C.need("find_guest", 2)
plan = [["Ana", "Ben"], ["Cat", "Dev", "Eli"], [], ["Fay"]]
other = [["Gus"], ["Hal", "Ivy"]]
for tables, name, want in [(plan, "Ana", 1), (plan, "Ben", 1), (plan, "Eli", 2), (plan, "Fay", 4), (plan, "Zed", -1),
                           (other, "Ivy", 2), (other, "Gus", 1), (other, "Ana", -1), ([], "Ana", -1)]:
    r = await back("find_guest", tables, name)
    v = r.ret
    if v == want:
        continue
    if v is None:
        fail(f"I called `find_guest({tables!r}, {name!r})` and nothing came back. Make sure it ends with `return -1` for guests who aren't there.")
    if want > 0 and v == want - 1:
        fail(f"I looked for {name} and got {v}. People count tables from 1, not 0: send back the position plus 1.")
    if want > 0 and v == -1:
        fail(f"I looked for {name}, who is at table {want}, but got -1. Is your `return -1` inside the loop? It should only run after every table has been checked.")
    fail(f"I called `find_guest({tables!r}, {name!r})`. It should send back {want}, but sent back {said(v)}.")
'''},
    "ext": {
        "title": "Room for more",
        "brief": "<p>Write <code>seats_left(tables, size)</code>, where every table seats <code>size</code> people. Return a list of the table numbers (from 1, in order) that still have at least one free seat.</p>",
        "example": ">>> seats_left(TABLES, 3)\n[1, 3, 4]\n>>> seats_left(TABLES, 1)\n[3]",
        "check": {"defs_only": True, "win": "Late arrivals seated in seconds.", "py": H + r'''
C.need("find_guest", 2)
C.need("seats_left", 2)
plan = [["Ana", "Ben"], ["Cat", "Dev", "Eli"], [], ["Fay"]]
for tables, size, want in [(plan, 3, [1, 3, 4]), (plan, 2, [3, 4]), (plan, 1, [3]), (plan, 4, [1, 2, 3, 4]), ([["A"], ["B", "C"]], 2, [1]), ([], 4, [])]:
    r = await back("seats_left", tables, size)
    if r.ret != want:
        fail(f"I called `seats_left({tables!r}, {size})`. It should send back {want}, but sent back {said(r.ret)}. A table has room if its `len()` is less than `size`.")
'''},
    },
})

# ====================================================================
# Shift 3: Lunch Rush
# ====================================================================
CARDS.append({
    "id": "sort", "shift": 2, "icon": "sortbars", "title": "Sort the Queue",
    "summary": "Bubble sort the orders, shortest wait first.",
    "skills": ["bubble sort", "nested loops", "swapping"],
    "predict": {"q": "What will this print?", "code": 'a = [3, 1]\nb = a\nb.append(2)\nprint(a)',
                "o": ["[3, 1]", "[3, 1, 2]", "[2]", "An error"], "a": 1,
                "e": "b = a doesn't copy the list. a and b are two names for the same list, so changing b changes a. That's why a sort function can change the list you pass it."},
    "brief": "<p>Orders are waiting in a jumble. Write <code>sort_waits(waits)</code> to sort a list of waiting times into ascending order using a <strong>bubble sort</strong>, and return the sorted list.</p>"
             "<p>No <code>sorted()</code> and no <code>.sort()</code>: write the algorithm yourself, as you would in the exam.</p>"
             "<div class=\"note\">One pass compares each neighbouring pair and swaps them if they're the wrong way round. Python can swap in one line: <code>waits[i], waits[i + 1] = waits[i + 1], waits[i]</code>.</div>",
    "example_label": "What it should send back",
    "example": ">>> sort_waits([5, 2, 9, 1])\n[1, 2, 5, 9]\n>>> sort_waits([])\n[]",
    "starter": "def sort_waits(waits):\n    # Bubble sort waits into ascending order, then return it\n    return waits\n\nprint(sort_waits([5, 2, 9, 1]))\n",
    "hints": [
        {"p": "You need two loops. The inner one goes along the list comparing <code>waits[i]</code> with <code>waits[i + 1]</code>, so it stops one before the end: <code>range(len(waits) - 1)</code>. The outer one repeats the whole pass enough times for every item to bubble into place."},
        {"p": "Like this:", "code": 'def sort_waits(waits):\n    n = len(waits)\n    for p in range(n - 1):\n        for i in range(n - 1):\n            if waits[i] > waits[i + 1]:\n                waits[i], waits[i + 1] = waits[i + 1], waits[i]\n    return waits\n\nprint(sort_waits([5, 2, 9, 1]))'},
    ],
    "check": {"defs_only": True, "win": "Queue sorted, and not a sorted() in sight.", "py": H + r'''
C.need("sort_waits", 1)
if C.calls("sorted", inside="sort_waits") or C.calls("sort", inside="sort_waits"):
    fail("No `sorted()` or `.sort()` allowed here: write the bubble sort yourself, comparing neighbours and swapping.")
for waits in [[5, 2, 9, 1], [], [7], [3, 3, 1], [1, 2, 3, 4], [4, 1, 3, 1], list(range(20, 0, -1)), [12, 5, 8, 5, 30, 2]]:
    want = sorted(waits)
    try:
        r = await back("sort_waits", list(waits))
    except CheckFail as e:
        if "IndexError" in str(e):
            fail(f"I called `sort_waits({waits!r})` and it crashed with an IndexError. When you compare `waits[i + 1]`, the loop must stop one before the end: `range(len(waits) - 1)`.")
        raise
    v = r.ret
    if v is None:
        fail(f"I called `sort_waits({waits!r})` and nothing came back. Finish with `return waits`, lined up with the first loop.")
    if v == want:
        continue
    if sorted(v) == want and len(waits) > 2 and v != waits:
        fail(f"I called `sort_waits({waits!r})` and got {v!r}. That looks like only one pass. One pass only bubbles the biggest to the end: repeat the pass with an outer loop.")
    fail(f"I called `sort_waits({waits!r})`. It should send back {want!r}, but sent back {said(v)}.")
'''},
    "ext": {
        "title": "Sort the tickets",
        "brief": "<p>Real order tickets are dictionaries. Write <code>sort_tickets(tickets)</code> to bubble sort a list of tickets by their <code>\"mins\"</code> value, shortest first, and return it.</p>"
                 "<p>If two tickets have the <strong>same</strong> wait, they must stay in the order they came in (a <em>stable</em> sort). Still no <code>sorted()</code> or <code>.sort()</code>.</p>",
        "example": ">>> sort_tickets([{\"name\": \"Ana\", \"mins\": 12}, {\"name\": \"Ben\", \"mins\": 5}])\n[{'name': 'Ben', 'mins': 5}, {'name': 'Ana', 'mins': 12}]",
        "check": {"defs_only": True, "win": "Tickets in order, and ties kept fair.", "py": H + r'''
C.need("sort_tickets", 1)
if C.calls("sorted", inside="sort_tickets") or C.calls("sort", inside="sort_tickets"):
    fail("No `sorted()` or `.sort()` here either: bubble sort the tickets yourself.")
def tk(pairs):
    return [{"name": n, "mins": m} for n, m in pairs]
for pairs in [[("Ana", 12), ("Ben", 5), ("Cat", 12), ("Dev", 3)], [("Eve", 4)], [], [("Fin", 9), ("Gus", 9), ("Hal", 9)],
              [("Ivy", 20), ("Jo", 15), ("Kai", 10), ("Lu", 15)]]:
    want = [t["name"] for t in sorted(tk(pairs), key=lambda t: t["mins"])]
    r = await back("sort_tickets", tk(pairs))
    if not isinstance(r.ret, list):
        fail(f"`sort_tickets` should send back the list of tickets, but sent back {said(r.ret)}.")
    got = [t.get("name") if isinstance(t, dict) else t for t in r.ret]
    if got == want:
        continue
    if sorted(got) == sorted(want) and [dict(pairs)[g] for g in got] == sorted(m for _, m in pairs):
        fail(f"The waits are in order, but tickets with the same wait swapped places: {got} should be {want}. Only swap when one is strictly greater, `>` not `>=`.")
    fail(f"Tickets came back in the order {got}, but should be {want}. Compare `tickets[i][\"mins\"]` with `tickets[i + 1][\"mins\"]`.")
'''},
    },
})

STOCK = '["bauble", "candle", "cracker", "holly", "mince pie", "ribbon", "tinsel", "wreath"]'
SPY = r'''
class Spy(list):
    looks = 0
    def __getitem__(self, i):
        Spy.looks += 1
        return list.__getitem__(self, i)
    def __iter__(self):
        Spy.looks += len(self)
        return list.__iter__(self)

def no_cheats(fn):
    node = C.func_node(fn)
    for n in ast.walk(node):
        if isinstance(n, ast.Compare) and any(isinstance(o, (ast.In, ast.NotIn)) for o in n.ops):
            fail("No `in` here: that's Python doing a linear search for you. Write the binary search yourself, with low, high and mid.")
    if C.calls("index", inside=fn):
        fail("No `.index()` here: that's a linear search. Write the binary search yourself, with low, high and mid.")

async def looks_for(fn, n, target):
    items = Spy(range(0, n * 3, 3))
    Spy.looks = 0
    await back(fn, items, target)
    return Spy.looks - n
'''
CARDS.append({
    "id": "binary", "shift": 2, "icon": "magnify", "title": "Search the Stockroom",
    "summary": "Binary search the sorted stock list.",
    "skills": ["binary search", "while loops", "//"],
    "brief": "<p>The stockroom list is kept in alphabetical order, so you don't have to check every shelf. Write <code>find_stock(items, target)</code> to <strong>binary search</strong> a sorted list and return the position of <code>target</code>, or <code>-1</code> if it isn't there.</p>"
             "<p>No <code>in</code> and no <code>.index()</code>. Check my code also counts how many items your search looks at, so a linear search won't pass.</p>"
             "<div class=\"note\">Keep <code>low</code> and <code>high</code> positions. Look at the middle, <code>mid = (low + high) // 2</code>. Too small? Search the top half. Too big? The bottom half. Stop when <code>low</code> passes <code>high</code>.</div>",
    "example_label": "What it should send back",
    "example": ">>> find_stock(STOCK, \"holly\")\n3\n>>> find_stock(STOCK, \"angel\")\n-1",
    "starter": "STOCK = " + STOCK + "\n\ndef find_stock(items, target):\n    # Binary search: return the position of target, or -1\n    return -1\n\nprint(find_stock(STOCK, \"holly\"))\n",
    "hints": [
        {"p": "Start <code>low = 0</code> and <code>high = len(items) - 1</code>. Loop <code>while low &lt;= high:</code>. Found it? Return <code>mid</code>. If <code>items[mid] &lt; target</code>, set <code>low = mid + 1</code>, otherwise <code>high = mid - 1</code>. Return -1 after the loop."},
        {"p": "Like this:", "code": "STOCK = " + STOCK + '\n\ndef find_stock(items, target):\n    low = 0\n    high = len(items) - 1\n    while low <= high:\n        mid = (low + high) // 2\n        if items[mid] == target:\n            return mid\n        elif items[mid] < target:\n            low = mid + 1\n        else:\n            high = mid - 1\n    return -1\n\nprint(find_stock(STOCK, "holly"))'},
    ],
    "check": {"defs_only": True, "win": "Found in a handful of looks. That's the power of halving.", "py": H + SPY + r'''
C.need("find_stock", 2)
no_cheats("find_stock")
stock = ["bauble", "candle", "cracker", "holly", "mince pie", "ribbon", "tinsel", "wreath"]
cases = [(t, i) for i, t in enumerate(stock)] + [("angel", -1), ("dates", -1), ("yarn", -1)]
cases = [(stock, t, w) for t, w in cases] + [([], "star", -1), (["star"], "star", 0), (["star"], "angel", -1), ([2, 4, 6, 8, 10], 10, 4), ([2, 4, 6, 8, 10], 7, -1)]
for items, target, want in cases:
    try:
        r = await back("find_stock", items, target)
    except CheckFail as e:
        m = str(e)
        if "float" in m or "TypeError" in m:
            fail(f"I searched {items!r} for {target!r} and it crashed: list positions must be whole numbers. Use `//` for the middle: `mid = (low + high) // 2`.")
        if "IndexError" in m:
            fail(f"I searched {items!r} for {target!r} and it crashed with an IndexError. The last position is `len(items) - 1`, so start `high` there.")
        if "never ends" in m:
            fail(f"I searched {items!r} for {target!r} and it got stuck. Each time round, move `low` to `mid + 1` or `high` to `mid - 1`, so the search area always shrinks.")
        raise
    v = r.ret
    if v == want:
        continue
    if want != -1 and v == -1:
        fail(f"I searched {items!r} for {target!r} and got -1, but it's at position {want}. When `low` and `high` meet there's still one item left to check: loop `while low <= high:`.")
    fail(f"I searched {items!r} for {target!r}. It should send back {want}, but sent back {said(v)}.")
for target in [2997, 1, 1500, 0]:
    looked = await looks_for("find_stock", 1000, target)
    if looked > 40:
        fail(f"Your search gives the right answers, but to search 1000 sorted items for {target} it looked at {looked} of them. A binary search needs about 10 looks: halve the search area each time instead of checking one by one.")
'''},
    "ext": {
        "title": "Where does it go?",
        "brief": "<p>New stock arrives. Write <code>insert_point(items, target)</code> to binary search for the position where <code>target</code> should go to keep the list sorted: the position of the first item that is <strong>greater than or equal to</strong> it. If it belongs at the end, that's <code>len(items)</code>. Same rules: no <code>in</code>, no <code>.index()</code>, and no checking one by one.</p>",
        "example": ">>> insert_point([10, 20, 30, 40], 25)\n2\n>>> insert_point([10, 20, 30, 40], 45)\n4\n>>> insert_point([10, 20, 30, 40], 10)\n0",
        "check": {"defs_only": True, "win": "New stock slots straight into place.", "py": H + SPY + r'''
C.need("insert_point", 2)
no_cheats("insert_point")
import bisect
for items, target in [([10, 20, 30, 40], 25), ([10, 20, 30, 40], 45), ([10, 20, 30, 40], 10), ([10, 20, 30, 40], 5), ([10, 20, 30, 40], 40),
                      ([], 7), ([5], 5), ([5], 9), (["bauble", "holly", "tinsel"], "candle"), ([1, 2, 2, 2, 3], 2)]:
    want = bisect.bisect_left(items, target)
    r = await back("insert_point", items, target)
    if r.ret != want:
        fail(f"I called `insert_point({items!r}, {target!r})`. It should send back {want}, but sent back {said(r.ret)}.")
looked = await looks_for("insert_point", 1000, 1501)
if looked > 40:
    fail(f"Right answers, but it looked at {looked} of 1000 items. Use a binary search: halve the search area each time.")
'''},
    },
})

ROTA = '[["Mon", "Ana", 6], ["Tue", "Ben", 4], ["Wed", "Ana", 5], ["Thu", "Cat", 8], ["Fri", "Ana", 3]]'
CARDS.append({
    "id": "rota", "shift": 2, "icon": "clock", "title": "The Wonky Rota",
    "summary": "The staff hours function is broken. Fix it, then test it properly.",
    "skills": ["fix it", "testing", "2D lists"],
    "brief": "<p>Each row of the rota is <code>[day, name, hours]</code>. <code>hours_for(rota, name)</code> should add up all the hours one person works that week. Ana should get 14.</p>"
             "<p>It has <strong>three</strong> bugs. Python will tell you about the first one when you press Run. The other two only show up when you <strong>test</strong> it: try every name, including someone who isn't on the rota.</p>",
    "example_label": "What it should send back",
    "example": ">>> hours_for(ROTA, \"Ana\")\n14\n>>> hours_for(ROTA, \"Cat\")\n8\n>>> hours_for(ROTA, \"Zed\")\n0",
    "starter": "ROTA = " + ROTA + "\n\ndef hours_for(rota, name):\n    total = 0\n    for i in range(len(rota) - 1):\n        day = rota[i]\n        if day[1] = name:\n            total = total + day[2]\n            return total\n\nprint(hours_for(ROTA, \"Ana\"))\n",
    "hints": [
        {"p": "Bug 1: comparing needs <code>==</code>. Bug 2: where does <code>return</code> belong, inside the loop or after it? Bug 3: does the loop reach Friday? <code>range(len(rota))</code> already stops before the end."},
        {"p": "Fixed version:", "code": "ROTA = " + ROTA + '\n\ndef hours_for(rota, name):\n    total = 0\n    for i in range(len(rota)):\n        day = rota[i]\n        if day[1] == name:\n            total = total + day[2]\n    return total\n\nprint(hours_for(ROTA, "Ana"))'},
    ],
    "check": {"defs_only": True, "win": "All three bugs squashed: one by Python, two by your testing.", "py": H + r'''
C.need("hours_for", 2)
rota = [["Mon", "Ana", 6], ["Tue", "Ben", 4], ["Wed", "Ana", 5], ["Thu", "Cat", 8], ["Fri", "Ana", 3]]
for rt, name, want in [(rota, "Ana", 14), (rota, "Ben", 4), (rota, "Cat", 8), (rota, "Zed", 0),
                       ([["Mon", "Eve", 2], ["Tue", "Fin", 7]], "Fin", 7), ([], "Ana", 0)]:
    r = await back("hours_for", rt, name)
    v = r.ret
    if v == want:
        continue
    if rt is rota and name == "Ana" and v == 6:
        fail("Ana got 6: only her Monday counted. The function returns as soon as it finds her first shift. Move `return total` out of the loop, lined up with `for`.")
    if rt is rota and name == "Ana" and v == 11:
        fail("Ana got 11: her Friday shift is missing. The loop stops one row early: `range(len(rota))` already stops before the end, so take off the `- 1`.")
    if name == "Fin" and v in (0, None):
        fail("Fin only works on the last day of that rota, and got nothing. The loop never reaches the last row: check its `range`.")
    if v is None:
        fail(f"I called `hours_for(..., {name!r})` and nothing came back. `return total` has to run even when the name isn't found, so put it after the loop.")
    fail(f"I called `hours_for({rt!r}, {name!r})`. It should send back {want}, but sent back {said(v)}.")
'''},
    "ext": {
        "title": "Employee of the week",
        "brief": "<p>Write <code>busiest(rota)</code> to return the name of whoever works the most hours in total. Build a dictionary of totals as you go. Ties go to whoever comes first alphabetically, and an empty rota returns <code>None</code>.</p>",
        "example": ">>> busiest(ROTA)\n'Ana'\n>>> busiest([[\"Mon\", \"Ben\", 5], [\"Tue\", \"Ana\", 5]])\n'Ana'",
        "check": {"defs_only": True, "win": "Employee of the week crowned.", "py": H + r'''
C.need("busiest", 1)
rota = [["Mon", "Ana", 6], ["Tue", "Ben", 4], ["Wed", "Ana", 5], ["Thu", "Cat", 8], ["Fri", "Ana", 3]]
for rt, want, note in [(rota, "Ana", ""), ([["Mon", "Ben", 5], ["Tue", "Ana", 5]], "Ana", " It's a tie, so the one first alphabetically wins."),
                       ([["Mon", "Cat", 3], ["Tue", "Dev", 2], ["Wed", "Dev", 2]], "Dev", " Dev's two shifts add up to more than Cat's one."),
                       ([["Mon", "Eve", 1]], "Eve", ""), ([], None, " There's nobody on the rota.")]:
    r = await back("busiest", rt)
    if r.ret != want:
        fail(f"I called `busiest({rt!r})`. It should send back {said(want)}, but sent back {said(r.ret)}.{note}")
'''},
    },
})

# ====================================================================
# Shift 4: Christmas Eve
# ====================================================================
CARDS.append({
    "id": "tower", "shift": 3, "icon": "ginger", "title": "The Gingerbread Tower",
    "summary": "Count the cats in a tower, recursively.",
    "skills": ["recursion", "base case"],
    "predict": {"q": "What will this print?", "code": 'def f(n):\n    if n == 0:\n        return 0\n    return n + f(n - 1)\n\nprint(f(3))',
                "o": ["3", "6", "0", "It never stops"], "a": 1,
                "e": "f(3) is 3 + f(2), which is 2 + f(1), which is 1 + f(0). f(0) is the base case and returns 0, so it all adds up to 3 + 2 + 1 + 0 = 6."},
    "brief": "<p>The window display is a tower of gingerbread cats: 1 on the top row, 2 on the next, and so on. Write <code>cats(rows)</code> to return how many cats a tower with that many rows needs.</p>"
             "<p>It must be <strong>recursive</strong>: <code>cats</code> calls itself, with no loops and no <code>sum()</code>. A tower of <code>n</code> rows is <code>n</code> cats plus a tower of <code>n - 1</code> rows. A tower of 0 rows has 0 cats.</p>",
    "example_label": "What it should send back",
    "example": ">>> cats(1)\n1\n>>> cats(4)\n10\n>>> cats(0)\n0",
    "starter": "def cats(rows):\n    # Base case: 0 rows means 0 cats\n    # Otherwise: rows cats on the bottom, plus a smaller tower\n    return 0\n\nprint(cats(4))\n",
    "hints": [
        {"p": "Two parts. The base case: <code>if rows == 0:</code> return 0. The general case: return <code>rows</code> plus <code>cats(rows - 1)</code>."},
        {"p": "Like this:", "code": 'def cats(rows):\n    if rows == 0:\n        return 0\n    return rows + cats(rows - 1)\n\nprint(cats(4))'},
    ],
    "check": {"defs_only": True, "win": "Tower built, one recursive call at a time.", "py": H + r'''
C.need("cats", 1)
if not calls_self("cats"):
    fail("`cats` should be recursive: somewhere inside it, it calls `cats(rows - 1)`.")
if uses_loop("cats") or C.calls("sum", inside="cats"):
    fail("No loops or `sum()` here: let the recursion do the repeating.")
for rows, want in [(0, 0), (1, 1), (2, 3), (4, 10), (10, 55), (50, 1275)]:
    try:
        r = await back("cats", rows)
    except CheckFail as e:
        if "Recursion" in str(e) or "recursion" in str(e):
            fail(f"I called `cats({rows})` and it never stopped calling itself. It needs a base case: `if rows == 0: return 0`, checked before the recursive call.")
        raise
    v = r.ret
    if v == want:
        continue
    if v is None:
        fail(f"I called `cats({rows})` and nothing came back. Both the base case and the recursive case need `return`.")
    if rows > 1 and v == rows:
        fail(f"`cats({rows})` sent back {v}. Each call should add its own row of `rows` cats to the smaller tower, not just 1.")
    fail(f"I called `cats({rows})`. It should send back {want}, but sent back {said(v)}.")
'''},
    "ext": {
        "title": "Mirror writing",
        "brief": "<p>The café window is painted from the inside, so the words have to be backwards. Write a recursive <code>mirror(text)</code> that returns the text reversed. No loops, no <code>reversed()</code> and no <code>[::-1]</code>.</p>"
                 "<div class=\"note\">Think: the mirror of <code>\"noel\"</code> is the mirror of <code>\"oel\"</code> followed by <code>\"n\"</code>. And the mirror of an empty string is an empty string.</div>",
        "example": ">>> mirror(\"noel\")\n'leon'\n>>> mirror(\"Santa\")\n'atnaS'",
        "check": {"defs_only": True, "win": "Mirror writing, done the recursive way.", "py": H + r'''
C.need("mirror", 1)
if not calls_self("mirror"):
    fail("`mirror` should be recursive: inside it, call `mirror` on a shorter piece of the text.")
if uses_loop("mirror") or C.calls("reversed", inside="mirror") or C.calls("join", inside="mirror"):
    fail("No loops, `reversed()` or `join` here: let the recursion do the work.")
for n in ast.walk(C.func_node("mirror")):
    if isinstance(n, ast.Slice) and n.step is not None:
        fail("No `[::-1]` here. Take one letter off with `text[1:]` and let the recursion do the rest.")
for text in ["noel", "", "a", "Santa", "tinsel!", "Merry Christmas"]:
    try:
        r = await back("mirror", text)
    except CheckFail as e:
        if "ecursion" in str(e):
            fail(f"I called `mirror({text!r})` and it never stopped. It needs a base case: an empty string mirrors to an empty string.")
        raise
    if r.ret != text[::-1]:
        fail(f"I called `mirror({text!r})`. It should send back {text[::-1]!r}, but sent back {said(r.ret)}.")
'''},
    },
})

CARDS.append({
    "id": "cipher", "shift": 3, "icon": "scroll", "title": "Secret Santa Cipher",
    "summary": "Encrypt the Secret Santa list with a Caesar cipher.",
    "skills": ["strings", "ord and chr", "%"],
    "brief": "<p>The Secret Santa list mustn't be read by nosy cats. Write <code>encode(message, shift)</code> to return the message with a <strong>Caesar cipher</strong>: every letter moves <code>shift</code> places along the alphabet.</p>"
             "<ul><li>Letters wrap round: with a shift of 3, <code>x</code> becomes <code>a</code>.</li><li>Capitals stay capitals and lower case stays lower case.</li><li>Anything that isn't a letter (spaces, punctuation, digits) stays as it is.</li><li>Negative shifts move backwards, and shifts bigger than 26 wrap too.</li></ul>"
             "<div class=\"note\"><code>ord(\"a\")</code> is 97 and <code>chr(97)</code> is <code>\"a\"</code>. Work out the letter's position from 0 to 25, add the shift, then use <code>% 26</code> to wrap.</div>",
    "example_label": "What it should send back",
    "example": ">>> encode(\"abc\", 1)\n'bcd'\n>>> encode(\"Hello, Santa!\", 3)\n'Khoor, Vdqwd!'\n>>> encode(\"abc\", -1)\n'zab'",
    "starter": "def encode(message, shift):\n    # Shift every letter, keep case, leave everything else alone\n    return message\n\nprint(encode(\"Hello, Santa!\", 3))\n",
    "hints": [
        {"p": "Build a new string, <code>result = \"\"</code>, one character at a time. For a lower-case letter, <code>(ord(ch) - ord(\"a\") + shift) % 26</code> is its new position, so add <code>ord(\"a\")</code> back and use <code>chr()</code>. Do the same with <code>\"A\"</code> for capitals. <code>ch.islower()</code> and <code>ch.isupper()</code> tell you which."},
        {"p": "Like this:", "code": 'def encode(message, shift):\n    result = ""\n    for ch in message:\n        if ch.islower():\n            result = result + chr((ord(ch) - ord("a") + shift) % 26 + ord("a"))\n        elif ch.isupper():\n            result = result + chr((ord(ch) - ord("A") + shift) % 26 + ord("A"))\n        else:\n            result = result + ch\n    return result\n\nprint(encode("Hello, Santa!", 3))'},
    ],
    "check": {"defs_only": True, "win": "Top secret. The cats will never know who's buying for whom.", "py": H + r'''
C.need("encode", 2)
def ref(m, s):
    out = ""
    for ch in m:
        if "a" <= ch <= "z":
            out += chr((ord(ch) - 97 + s) % 26 + 97)
        elif "A" <= ch <= "Z":
            out += chr((ord(ch) - 65 + s) % 26 + 65)
        else:
            out += ch
    return out
for m, s in [("abc", 1), ("xyz", 3), ("Hello, Santa!", 3), ("abc", 27), ("abc", -1), ("", 5), ("Table 7 gets the Yule log.", 13), ("ZEBRA", 2), ("Ana -> Ben", 0)]:
    want = ref(m, s)
    r = await back("encode", m, s)
    v = r.ret
    if v == want:
        continue
    if v is None:
        fail(f"I called `encode({m!r}, {s})` and nothing came back. Return the new string at the end.")
    if not isinstance(v, str) or len(v) != len(m):
        fail(f"I called `encode({m!r}, {s})`. It should send back {want!r}, the same length as the message, but sent back {said(v)}.")
    if any(not c.isalpha() for c in v if c not in m) or any(a.isalpha() and not b.isalpha() for a, b in zip(m, v)):
        fail(f"I called `encode({m!r}, {s})` and got {v!r}. Some letters went past z (or before a) and turned into symbols. Wrap round with `% 26`. It should be {want!r}.")
    if any(not a.isalpha() and a != b for a, b in zip(m, v)):
        fail(f"I called `encode({m!r}, {s})` and got {v!r}. Only letters should move: spaces, punctuation and digits stay as they are.")
    if any(a.isupper() != b.isupper() for a, b in zip(m, v) if a.isalpha() and b.isalpha()):
        fail(f"I called `encode({m!r}, {s})` and got {v!r}. Capitals should stay capitals and lower case should stay lower case. It should be {want!r}.")
    fail(f"I called `encode({m!r}, {s})`. It should send back {want!r}, but sent back {said(v)}.")
'''},
    "ext": {
        "title": "Crack the code",
        "brief": "<p>A note from Santa's elves has turned up, but nobody knows the shift. Write <code>crack(secret)</code> to try every shift from 0 to 25 (your <code>encode</code> can decode, with a negative shift) and return the first decoded message that contains the word <code>santa</code> in any case. If none do, return <code>None</code>.</p>",
        "example": ">>> crack(\"Ijfw Xfsyf, f gnpj uqjfxj\")\n'Dear Santa, a bike please'",
        "check": {"defs_only": True, "win": "Code cracked. The elves' secrets are out.", "py": H + r'''
C.need("encode", 2)
C.need("crack", 1)
def ref(m, s):
    out = ""
    for ch in m:
        if "a" <= ch <= "z":
            out += chr((ord(ch) - 97 + s) % 26 + 97)
        elif "A" <= ch <= "Z":
            out += chr((ord(ch) - 65 + s) % 26 + 65)
        else:
            out += ch
    return out
r = await back("encode", "Hello, Santa!", 3)
if r.ret != "Khoor, Vdqwd!":
    fail("Your `encode` should still work: `encode(\"Hello, Santa!\", 3)` should send back 'Khoor, Vdqwd!'.")
for plain, s in [("Dear Santa, a bike please", 5), ("SANTA IS COMING", 11), ("Love from Santa x", 25), ("santa", 0)]:
    secret = ref(plain, s)
    r = await back("crack", secret)
    if r.ret != plain:
        fail(f"I called `crack({secret!r})`. It should send back {plain!r}, but sent back {said(r.ret)}. Try each shift with `encode(secret, -shift)`, and check `\"santa\" in` the lower-case result.")
r = await back("crack", "Nothing festive here")
if r.ret is not None:
    fail(f"I called `crack(\"Nothing festive here\")`. No shift gives the word santa, so it should send back None, but sent back {said(r.ret)}.")
'''},
    },
})

CARDS.append({
    "id": "report", "shift": 3, "icon": "star", "title": "Head Chef: The Night's Takings",
    "summary": "Total every table's bill for the end-of-night report.",
    "skills": ["lists of dictionaries", "dictionaries", "functions"],
    "predict": {"q": "What will this print?", "code": 'totals = {}\ntotals[3] = totals.get(3, 0) + 5\ntotals[3] = totals.get(3, 0) + 2\nprint(totals)',
                "o": ["{3: 5}", "{3: 2}", "{3: 7}", "An error: KeyError"], "a": 2,
                "e": "The first .get(3, 0) finds nothing and gives 0, so totals[3] becomes 5. The second finds 5 and adds 2, so it ends up as 7. That's how to add to a total that might not exist yet."},
    "brief": "<p>Every order ticket is a dictionary like <code>{\"table\": 3, \"items\": [\"latte\", \"mince pie\"]}</code>, and the night's tickets are a list of them. Write <code>table_bills(orders)</code> to return a dictionary of each table number and its total in pence.</p>"
             "<p>Busy tables order more than once, so <strong>add</strong> to their total rather than replacing it. Items not on the price list are skipped, as before.</p>",
    "example_label": "What it should send back",
    "example": ">>> table_bills([{\"table\": 1, \"items\": [\"latte\", \"mince pie\"]},\n...              {\"table\": 2, \"items\": [\"yule log\"]},\n...              {\"table\": 1, \"items\": [\"hot chocolate\"]}])\n{1: 870, 2: 450}",
    "starter": PRICES_LINE + "\ndef table_bills(orders):\n    # Return a dictionary: table number -> total in pence\n    return {}\n\nnight = [{\"table\": 1, \"items\": [\"latte\", \"mince pie\"]}, {\"table\": 2, \"items\": [\"yule log\"]}, {\"table\": 1, \"items\": [\"hot chocolate\"]}]\nprint(table_bills(night))\n",
    "hints": [
        {"p": "Loop over the tickets. For each one, work out that ticket's total (a loop over <code>ticket[\"items\"]</code>, just like Add Up the Bill), then add it on with <code>bills[t] = bills.get(t, 0) + total</code>."},
        {"p": "Like this:", "code": PRICES_LINE + '\ndef table_bills(orders):\n    bills = {}\n    for ticket in orders:\n        total = 0\n        for item in ticket["items"]:\n            if item in PRICES:\n                total = total + PRICES[item]\n        t = ticket["table"]\n        bills[t] = bills.get(t, 0) + total\n    return bills\n\nnight = [{"table": 1, "items": ["latte", "mince pie"]}, {"table": 2, "items": ["yule log"]}, {"table": 1, "items": ["hot chocolate"]}]\nprint(table_bills(night))'},
    ],
    "check": {"defs_only": True, "win": "Head chef! The till balances to the penny.", "py": H + r'''
C.need("table_bills", 1)
if not isinstance(ns.get("PRICES"), dict):
    fail("Keep the `PRICES` dictionary at the top of your code, as in the starter.")
night = [{"table": 1, "items": ["latte", "mince pie"]}, {"table": 2, "items": ["yule log"]}, {"table": 1, "items": ["hot chocolate"]}]
for orders, want in [(night, {1: 870, 2: 450}), ([], {}), ([{"table": 3, "items": ["pizza", "latte"]}], {3: 320}),
                     ([{"table": 4, "items": []}], {4: 0}),
                     ([{"table": 5, "items": ["latte"]}, {"table": 5, "items": ["latte"]}, {"table": 5, "items": ["mince pie"]}], {5: 890})]:
    try:
        r = await back("table_bills", orders)
    except CheckFail as e:
        if "KeyError" in str(e):
            fail("It crashed with a KeyError. Either an item isn't on the price list (check `if item in PRICES:`), or a table is being added to before it has a total (use `bills.get(t, 0)`).")
        raise
    v = r.ret
    if v == want:
        continue
    if v is None:
        fail("Nothing came back. Return the dictionary of bills after the loop.")
    if orders is night and isinstance(v, dict) and v.get(1) == 300:
        fail("Table 1 ordered twice (£5.70, then £3.00), but only the last ticket counted. Add to the table's total instead of replacing it: `bills[t] = bills.get(t, 0) + total`.")
    fail(f"I called `table_bills({orders!r})`. It should send back {want}, but sent back {said(v)}.")
'''},
    "ext": {
        "title": "The end-of-night report",
        "self": True,
        "brief": "<p>Put the whole café together. Bring in your <code>price_label</code> and <code>receipt_line</code> from Price Tags, then print a report of the night: one receipt line per table (in table number order, using <code>sorted()</code> now that you've earned it), the grand total, and the table that spent the most.</p>"
                 "<p>Test it with at least three different nights, including an empty one. Tick it off when you're happy.</p>",
        "example": "Table 1............£8.70\nTable 2............£4.50\n========================\nTotal.............£13.20\nBig spenders: table 1",
    },
})
