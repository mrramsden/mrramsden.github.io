"""Model answer and typical mistakes for The Cheque Printer.

GOOD must pass every stage. Each BAD entry is (name, code, stage, expect), where
expect is a function of the test_stage result that must be True.
"""

GOOD = '''SMALL = ["zero", "one", "two", "three", "four", "five", "six", "seven",
         "eight", "nine", "ten", "eleven", "twelve", "thirteen", "fourteen",
         "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy",
        "eighty", "ninety"]


def under_twenty(n):
    return SMALL[n]


def under_hundred(n):
    if n < 20:
        return under_twenty(n)
    tens = TENS[n // 10]
    units = n % 10
    if units == 0:
        return tens
    return tens + "-" + under_twenty(units)


def under_thousand(n):
    if n < 100:
        return under_hundred(n)
    words = under_twenty(n // 100) + " hundred"
    rest = n % 100
    if rest > 0:
        words = words + " and " + under_hundred(rest)
    return words


def to_words(n):
    if n < 1000:
        return under_thousand(n)
    words = under_twenty(n // 1000) + " thousand"
    rest = n % 1000
    if rest == 0:
        return words
    if rest < 100:
        return words + " and " + under_hundred(rest)
    return words + " " + under_thousand(rest)


def cheque_words(amount):
    pounds_text, pence_text = amount.split(".")
    pounds = int(pounds_text)
    pence = int(pence_text)
    parts = []
    if pounds > 0:
        if pounds == 1:
            parts.append("one pound")
        else:
            parts.append(to_words(pounds) + " pounds")
    if pence > 0:
        if pence == 1:
            parts.append("one penny")
        else:
            parts.append(to_words(pence) + " pence")
    if len(parts) == 1:
        words = parts[0] + " only"
    else:
        words = parts[0] + " and " + parts[1]
    return words[0].upper() + words[1:]


print(cheque_words("312.75"))
'''


def swap(old, new, code=GOOD):
    assert old in code, old
    return code.replace(old, new, 1)


def hidden_tip(arg, phrase):
    """The current stage's hidden case for arg failed, with a message containing phrase."""
    def check(r):
        for c in r["now"]["hidden"]:
            if c["arg"] == arg:
                return (not c["ok"]) and phrase in c.get("why", "")
        return False
    return check


def visible_fail(arg):
    def check(r):
        cs = [c for c in r["now"]["visible"] if c["arg"] == arg]
        return bool(cs) and not cs[0]["ok"] and r["now"]["hidden"] == []
    return check


TEENS_BUILT = swap('''def under_twenty(n):
    return SMALL[n]''', '''def under_twenty(n):
    if n >= 13:
        return SMALL[n - 10] + "teen"
    return SMALL[n]''')

FROM_ONE = swap('''def under_twenty(n):
    return SMALL[n]''', '''def under_twenty(n):
    return SMALL[1:][n - 1]''')

FORTY_ZERO = swap('''    if units == 0:
        return tens
    return''', '''    return''')

FOURTY = swap('"forty"', '"fourty"')

NO_SMALL = swap('''    if n < 20:
        return under_twenty(n)
    tens''', '''    tens''')

AND_ZERO = swap('''    if rest > 0:
        words = words + " and " + under_hundred(rest)''', '''    words = words + " and " + under_hundred(rest)''')

# Breaks stage 1 to make stage 3 easier: the thing Ian wants pupils to avoid.
BROKE_STAGE1 = swap('SMALL = ["zero",', 'SMALL = ["",', swap('''    words = under_twenty(n // 100) + " hundred"
    rest = n % 100
    if rest > 0:
        words = words + " and " + under_hundred(rest)
    return words''', '''    words = under_twenty(n // 100) + " hundred"
    rest = under_hundred(n % 100)
    if rest != "":
        words = words + " and " + rest
    return words'''))

ZERO_HUNDRED = swap('''    if n < 100:
        return under_hundred(n)
    words = under_twenty(n // 100)''', '''    words = under_twenty(n // 100)''')

NO_AND_THOUSAND = swap('''    if rest < 100:
        return words + " and " + under_hundred(rest)
''', '')

ALWAYS_AND_THOUSAND = swap('''    if rest < 100:
        return words + " and " + under_hundred(rest)
    return words + " " + under_thousand(rest)''', '''    return words + " and " + under_thousand(rest)''')

FLOAT_PENCE = swap('''    pounds_text, pence_text = amount.split(".")
    pounds = int(pounds_text)
    pence = int(pence_text)''', '''    value = float(amount)
    pounds = int(value)
    pence = int(value * 100) - pounds * 100''')

ALWAYS_POUNDS = swap('''        if pounds == 1:
            parts.append("one pound")
        else:
            parts.append(to_words(pounds) + " pounds")''', '''        parts.append(to_words(pounds) + " pounds")''')

PRINTS = swap('''def under_twenty(n):
    return SMALL[n]''', '''def under_twenty(n):
    print(SMALL[n])''', GOOD.replace('print(cheque_words("312.75"))', ''))

LOOPS = swap('''def under_twenty(n):
    return SMALL[n]''', '''def under_twenty(n):
    i = 0
    while i != n:
        i = i + 2
    return SMALL[n]''', GOOD.replace('print(cheque_words("312.75"))', ''))

OWN_LIST = swap('''    if n < 20:
        return under_twenty(n)''', '''    if n < 20:
        return SMALL[n]''', swap('return tens + "-" + under_twenty(units)', 'return tens + "-" + SMALL[units]'))

CAPITAL = swap('''def under_twenty(n):
    return SMALL[n]''', '''def under_twenty(n):
    return SMALL[n].capitalize()''')

ASKS = GOOD + '\nn = int(input("Number? "))\n'

SYNTAX = swap('def under_hundred(n):', 'def under_hundred(n)')

STRAY_SPACE = swap('return tens + "-" + under_twenty(units)', 'return tens + "-" + under_twenty(units) + " "')


def earlier_broken(stage):
    return lambda r: r["earlier"][stage - 1]["passed"] is False


BAD = [
    ("teens built from units", TEENS_BUILT, 1, hidden_tip(13, "threeteen")),
    ("teens built: eighteen", TEENS_BUILT, 1, hidden_tip(18, "eightteen")),
    ("list starts at one passes visible", FROM_ONE, 1, hidden_tip(0, "Zero is a number too")),
    ("capitals", CAPITAL, 1, lambda r: "wrong capital letters" in r["now"]["visible"][0]["why"]),
    ("printed not returned", PRINTS, 1, lambda r: "returned `None`" in r["now"]["visible"][0]["why"]),
    ("runaway loop", LOOPS, 1, lambda r: "very long time" in r["now"]["visible"][0]["why"]),
    ("forty-zero", FORTY_ZERO, 2, hidden_tip(40, "Round tens")),
    ("fourty fails a visible case", FOURTY, 2, visible_fail(42)),
    ("no under-20 branch", NO_SMALL, 2, hidden_tip(15, "Hand them straight to `under_twenty`")),
    ("own list instead of reuse", OWN_LIST, 2, lambda r: r["now"]["reuse"]["ok"] is False and r["now"]["passed"] is False),
    ("stray space", STRAY_SPACE, 2, lambda r: "stray space" in r["now"]["visible"][0]["why"]),
    ("and zero", AND_ZERO, 3, hidden_tip(100, "one hundred and zero")),
    ("zero hundred", ZERO_HUNDRED, 3, hidden_tip(99, "zero hundred and")),
    ("broke stage 1 to fix stage 3", BROKE_STAGE1, 3, earlier_broken(1)),
    ("no British and", NO_AND_THOUSAND, 4, hidden_tip(1005, "British English")),
    ("always and after thousand", ALWAYS_AND_THOUSAND, 4, visible_fail(2345)),
    ("float pence", FLOAT_PENCE, 5, hidden_tip("0.29", "float")),
    ("float pence 1.15", FLOAT_PENCE, 5, hidden_tip("1.15", "float")),
    ("one pounds", ALWAYS_POUNDS, 5, hidden_tip("1.00", "One pound, not one pounds")),
    ("input left in", ASKS, 1, lambda r: r["err"] and "input()" in r["err"]),
    ("syntax error", SYNTAX, 1, lambda r: r["err"] and "line 12" in r["err"]),
]
