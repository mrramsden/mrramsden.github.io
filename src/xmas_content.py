# Content for Neko Neko Cafe: Christmas Rush (Year 9).
# Every check here is tested by test_xmas.py (CPython) and tests/node_xmas.mjs (real Pyodide)
# against the model answers and typical mistakes in solutions_xmas.py.

# Shared check helpers, pasted in front of each check.
H = r'''
def loose(t):
    t = str(t).lower().replace("é", "e")
    return re.sub(r"[^a-z0-9]", "", t)

def after_inputs(r, typed):
    text, pos = r.out, 0
    for t in typed:
        i = text.find(t + "\n", pos)
        if i == -1:
            break
        pos = i + len(t) + 1
    return text[pos:]

def lines_of(text):
    return [l.strip() for l in text.split("\n") if l.strip()]

def nums(text):
    return re.findall(r"\d+", text)

def shown(text):
    t = " / ".join(lines_of(text))
    return t if t else "nothing"
'''

SHIFTS = [
    {"name": "Doors Open", "when": "8am: fairy lights on", "lesson": 1,
     "intro": "Printing, variables and input. Get the café ready for the busiest week of the year."},
    {"name": "The Morning Rush", "when": "10am: queue out the door", "lesson": 1,
     "intro": "if, elif and else. Your code has to make decisions for every customer."},
    {"name": "Lunch Rush", "when": "12pm: every table full", "lesson": 2,
     "intro": "Loops. Do the same job again and again without writing it out each time."},
    {"name": "Christmas Eve", "when": "4pm: last orders", "lesson": 2,
     "intro": "Lists and your own subroutine. Head chef material."},
]

CARDS = []

# ====================================================================
# Shift 1: Doors Open
# ====================================================================
CARDS.append({
    "id": "welcome", "shift": 0, "icon": "bell", "title": "Festive Welcome",
    "summary": "Put the café's Christmas welcome on the screen.",
    "skills": ["print"],
    "predict": {"q": "What will this print?", "code": 'print("Hot")\nprint("chocolate")',
                "o": ["Hot chocolate, on one line", "Hot, then chocolate on the next line", "print Hot print chocolate", "An error"], "a": 1,
                "e": "Every print() starts a new line, so you get two lines."},
    "brief": "<p>Every morning the café needs a festive welcome on the screen. Write a program that prints these two lines, exactly as they are.</p>",
    "example_label": "What it should print",
    "example": "Welcome to the Neko Neko Café!\nMerry Christmas from all the cats.",
    "starter": "# Print the two welcome lines\n",
    "hints": [
        {"p": "You need one <code>print()</code> for each line. The words go inside speech marks, inside the brackets."},
        {"p": "Like this:", "code": 'print("Welcome to the Neko Neko Café!")\nprint("Merry Christmas from all the cats.")'},
    ],
    "check": {"win": "The café is open. The cats are wearing their tinsel.", "py": H + r'''
A, B = loose("Welcome to the Neko Neko Cafe!"), loose("Merry Christmas from all the cats.")
ls = [loose(l) for l in lines_of(out)]
ia = next((i for i, l in enumerate(ls) if A in l), -1)
ib = next((i for i, l in enumerate(ls) if B in l), -1)
if ia != -1 and ia == ib:
    fail("Both bits are on one line. Use two `print()` lines so each one is on its own line.")
if ia == -1:
    fail("I couldn't find the first line, `Welcome to the Neko Neko Café!` Check the spelling inside the speech marks. Yours printed: " + shown(out))
if ib == -1:
    fail("The welcome line is there. Now add a second `print()` for `Merry Christmas from all the cats.` (check the spelling too)")
if ib < ia:
    fail("Both lines are there, but in the wrong order. The welcome comes first.")
'''},
    "ext": {
        "title": "Deck the halls",
        "brief": "<p>Add a line of exactly 20 stars <strong>above and below</strong> the welcome. Don't type 20 stars yourself: Python can multiply text. Try <code>print(\"*\" * 20)</code>.</p>",
        "example": "********************\nWelcome to the Neko Neko Café!\nMerry Christmas from all the cats.\n********************",
        "check": {"win": "Decorated. 20 stars, top and bottom.", "py": H + r'''
ls = lines_of(out)
if not ls:
    fail("Nothing was printed.")
starry = [l for l in ls if set(l) == {"*"}]
if not starry:
    fail("I couldn't find a line of stars. Try `print(\"*\" * 20)`.")
for l in starry:
    if len(l) != 20:
        fail(f"One of your star lines has {len(l)} stars. It should have exactly 20.")
if set(ls[0]) != {"*"} or set(ls[-1]) != {"*"}:
    fail("The stars should go above AND below the welcome: the very first and very last lines.")
body = [loose(l) for l in ls[1:-1]]
if loose("Welcome to the Neko Neko Cafe!") not in body or loose("Merry Christmas from all the cats.") not in body:
    fail("The two welcome lines should still be there, between the stars.")
'''},
    },
})

CARDS.append({
    "id": "cup", "shift": 0, "icon": "cup", "title": "Name on the Cup",
    "summary": "Ask the customer's name and write it on their hot chocolate.",
    "skills": ["input", "variables"],
    "brief": "<p>Ask the customer their name, store it in a variable called <code>name</code>, then print a message with their name in it.</p>"
             "<div class=\"note\">To join text and a variable, use <code>+</code>: <code>\"Merry Christmas, \" + name + \"!\"</code>. Don't put <code>name</code> inside the speech marks, or Python prints the word name.</div>",
    "example_label": "Example run",
    "example": "What's your name? Sam\nMerry Christmas, Sam! Your hot chocolate is ready.",
    "starter": "# Ask the customer's name and store it in a variable called name\n\n# Print the message with their name in it\n",
    "hints": [
        {"p": "<code>input()</code> asks a question and gives back what they typed. Store it: <code>name = input(\"What's your name? \")</code>. Then build the message with <code>+</code>."},
        {"p": "Like this:", "code": 'name = input("What\'s your name? ")\nprint("Merry Christmas, " + name + "! Your hot chocolate is ready.")'},
    ],
    "check": {"inputs": ["Sam"], "win": "Every cup has the right name on it.", "py": H + r'''
if C.used == 0:
    fail("Your program didn't ask me anything. Use `name = input(\"What's your name? \")` to ask for the name.")
for typed in ["Sam", "Priya"]:
    r = await C.rerun([typed])
    rest = loose(after_inputs(r, [typed]))
    if "merrychristmasname" in rest:
        fail("It printed the word `name` instead of what I typed. Take `name` out of the speech marks: `\"Merry Christmas, \" + name + \"!\"`")
    if typed == "Priya" and "sam" in rest:
        fail("I typed Priya, but the message still said Sam. Use the variable `name` in your message instead of typing Sam.")
    if loose(typed) not in rest:
        fail(f"I typed {typed}, but {typed} wasn't in the message. Join the variable `name` into your print.")
    if "merrychristmas" not in rest or "hotchocolateisready" not in rest:
        fail(f"I typed {typed}. The message should be `Merry Christmas, {typed}! Your hot chocolate is ready.` Yours printed: " + shown(after_inputs(r, [typed])))
'''},
    "ext": {
        "title": "Any drink you like",
        "brief": "<p>Not everyone wants hot chocolate. After the name, ask what they'd like to drink and put <strong>that</strong> in the message instead.</p>",
        "example": "What's your name? Sam\nWhat would you like to drink? eggnog\nMerry Christmas, Sam! Your eggnog is ready.",
        "check": {"inputs": ["Sam", "eggnog"], "win": "Name and drink, both on the cup.", "py": H + r'''
for name, drink in [("Sam", "eggnog"), ("Jo", "mulled apple juice")]:
    r = await C.rerun([name, drink])
    if r.used < 2:
        fail("It only asked one question. Add a second `input()` for the drink, and store it in a variable called `drink`.")
    rest = loose(after_inputs(r, [name, drink]))
    if loose(name) not in rest:
        fail(f"I typed {name} as the name, but it wasn't in the message.")
    if loose(drink) not in rest:
        fail(f"I asked for {drink}, but it wasn't in the message. Join the `drink` variable into your print.")
    if "hotchocolate" in rest:
        fail(f"I asked for {drink}, but the message still said hot chocolate. Swap it for the `drink` variable.")
'''},
    },
})

CARDS.append({
    "id": "gingerbread", "shift": 0, "icon": "ginger", "title": "Gingerbread Cats",
    "summary": "Gingerbread cats cost £2 each. How much do they owe?",
    "skills": ["input", "int()", "maths"],
    "brief": "<p>Each gingerbread cat costs <strong>£2</strong>. Ask how many they want, work out the cost, and print it.</p>"
             "<div class=\"note\"><code>input()</code> always gives you text. Wrap it in <code>int()</code> to turn it into a whole number you can do maths with. To put a number into a message, use <code>str(cost)</code>.</div>",
    "example_label": "Example run",
    "example": "How many gingerbread cats? 3\nThat will be £6, please.",
    "starter": "# Each gingerbread cat costs £2\n# Ask how many they want (remember int)\n\n# Work out the cost\n\n# Print the cost\n",
    "hints": [
        {"p": "Three steps: ask with <code>int(input(...))</code>, work out <code>cost = how_many * 2</code>, then print. Python uses <code>*</code> for times."},
        {"p": "Like this:", "code": 'how_many = int(input("How many gingerbread cats? "))\ncost = how_many * 2\nprint("That will be £" + str(cost) + ", please.")'},
    ],
    "check": {"inputs": ["3"], "win": "Right price every time, even for 0 cats.", "py": H + r'''
for typed, cost in [("3", 6), ("1", 2), ("12", 24), ("0", 0)]:
    r = await C.rerun([typed])
    rest = after_inputs(r, [typed])
    ns = nums(rest)
    if typed * 2 in ns:
        fail(f"I typed {typed} and it said {typed * 2}. Python repeated the text \"{typed}\" twice, because `input()` gives text. Wrap it in `int()` so it becomes a number.")
    if str(cost) not in ns:
        fail(f"I typed {typed}. At £2 each, that comes to £{cost}, but I couldn't find {cost} in what it printed: {shown(rest)}")
'''},
    "ext": {
        "title": "Add a hot chocolate",
        "brief": "<p>Hot chocolates are <strong>£3</strong> each. After the gingerbread question, ask how many hot chocolates they want, then print the <strong>total</strong> for both.</p>",
        "example": "How many gingerbread cats? 2\nHow many hot chocolates? 1\nThat will be £7, please.",
        "check": {"inputs": ["2", "1"], "win": "Total for both, every time.", "py": H + r'''
for cats, chocs, total in [("2", "1", 7), ("5", "2", 16), ("0", "3", 9)]:
    r = await C.rerun([cats, chocs])
    if r.used < 2:
        fail("It only asked one question. Add a second `int(input(...))` for the hot chocolates.")
    rest = after_inputs(r, [cats, chocs])
    if str(total) not in nums(rest):
        fail(f"I asked for {cats} gingerbread cat{'' if cats == '1' else 's'} (£{int(cats) * 2}) and {chocs} hot chocolate{'' if chocs == '1' else 's'} (£{int(chocs) * 3}). The total should be £{total}. Yours printed: {shown(rest)}")
'''},
    },
})

# ====================================================================
# Shift 2: The Morning Rush
# ====================================================================
CARDS.append({
    "id": "party", "shift": 1, "icon": "table", "title": "Table for How Many?",
    "summary": "Big groups need the tables pushed together.",
    "skills": ["if / else", "> and >="],
    "predict": {"q": "What will this print?", "code": 'size = 6\nif size > 6:\n    print("Push tables")\nelse:\n    print("Normal table")',
                "o": ["Push tables", "Normal table", "Both", "Nothing"], "a": 1,
                "e": "6 is not more than 6, so the if is False and the else runs. If you wanted 6 to count, you'd need >=."},
    "brief": "<p>Ask how many people are in the party. If it is <strong>more than 6</strong>, say you'll push some tables together. Otherwise, show them to a table.</p>"
             "<p>The big group message must include the words <code>push some tables together</code>.</p>",
    "example_label": "Two example runs",
    "example": "How many in your party? 2\nLovely, right this way to a table for 2.\n\nHow many in your party? 8\nA party of 8! We'll push some tables together.",
    "starter": 'size = int(input("How many in your party? "))\n# If size is more than 6, push some tables together\n\n# Otherwise, show them to a table\n',
    "hints": [
        {"p": "You need <code>if size &gt; 6:</code>, an indented print, then <code>else:</code> and another indented print. Don't forget the colons."},
        {"p": "Like this:", "code": 'size = int(input("How many in your party? "))\nif size > 6:\n    print("A party of " + str(size) + "! We\'ll push some tables together.")\nelse:\n    print("Lovely, right this way to a table for " + str(size) + ".")'},
    ],
    "check": {"inputs": ["2"], "win": "Every group seated, and you got the boundary at 6 right.", "py": H + r'''
for typed, big in [("2", False), ("8", True), ("7", True), ("6", False), ("1", False)]:
    r = await C.rerun([typed])
    rest = after_inputs(r, [typed])
    if not rest.strip():
        fail(f"I typed {typed} and nothing was printed after that. Every party needs a reply: check that your if and your else both print something.")
    pushed = "push" in rest.lower()
    if typed == "6" and pushed:
        fail("I typed 6. 6 is not more than 6, so they get a normal table. That's a boundary: check whether you need `>` or `>=`.")
    if typed == "7" and not pushed:
        fail("I typed 7. That's more than 6, so you should push some tables together. Check the test in your if: it should be `size > 6`.")
    if big and not pushed:
        fail(f"I typed {typed}. That's a big group, so the reply should say you'll push some tables together. Yours printed: {shown(rest)}")
    if not big and pushed:
        fail(f"I typed {typed}. That's a small group, so they should just be shown to a table.")
'''},
    "ext": {
        "title": "Too big to fit",
        "brief": "<p>The café only fits 10. For <strong>more than 10</strong>, say <code>Sorry, we can't fit a party of 11.</code> (with their number). Use <code>elif</code>. Think carefully about which test goes first.</p>",
        "example": "How many in your party? 11\nSorry, we can't fit a party of 11.",
        "check": {"inputs": ["11"], "win": "Three kinds of party, all handled. Order matters, and you got it right.", "py": H + r'''
for typed, kind in [("11", "sorry"), ("20", "sorry"), ("10", "push"), ("7", "push"), ("6", "normal")]:
    r = await C.rerun([typed])
    rest = after_inputs(r, [typed]).lower()
    sorry, pushed = "sorry" in rest, "push" in rest
    if kind == "sorry" and pushed and not sorry:
        fail(f"I typed {typed} and it pushed tables together. Python runs the FIRST test that's True, and {typed} is more than 6. Test for more than 10 first, then use `elif size > 6`.")
    if kind == "sorry" and not sorry:
        fail(f"I typed {typed}. That's more than 10, so it should say sorry, you can't fit them.")
    if kind == "sorry" and typed not in nums(rest):
        fail(f"I typed {typed}. Put their number in the sorry message: `Sorry, we can't fit a party of {typed}.`")
    if typed == "10" and sorry:
        fail("I typed 10. The café fits 10, so that's a push-the-tables party, not sorry. Check `>` against `>=` in your first test.")
    if kind == "push" and not pushed:
        fail(f"I typed {typed}. That should still push some tables together.")
    if kind == "normal" and (pushed or sorry):
        fail("I typed 6. That's a normal table, as before.")
'''},
    },
})

CARDS.append({
    "id": "jumper", "shift": 1, "icon": "jumper", "title": "Christmas Jumper Day",
    "summary": "Wear a Christmas jumper, get a free candy cane.",
    "skills": ["if / else", "== with text"],
    "brief": "<p>Ask if they're wearing a Christmas jumper. If the answer is <code>yes</code>, they get a free candy cane. If not, tell them to wear one tomorrow.</p>"
             "<p>Only the yes message should mention a <code>candy cane</code>.</p>"
             "<div class=\"note\">Comparing text? Use <code>==</code> (two equals) and put the word in speech marks: <code>if answer == \"yes\":</code></div>",
    "example_label": "Two example runs",
    "example": "Are you wearing a Christmas jumper? (yes/no) yes\nLove the jumper! Have a free candy cane.\n\nAre you wearing a Christmas jumper? (yes/no) no\nHo ho ho! Wear one tomorrow for a treat.",
    "starter": "# Ask if they're wearing a Christmas jumper (yes/no)\n\n# yes: free candy cane\n# otherwise: wear one tomorrow\n",
    "hints": [
        {"p": "Store the answer: <code>answer = input(\"Are you wearing a Christmas jumper? (yes/no) \")</code>. Then <code>if answer == \"yes\":</code> and an <code>else:</code>."},
        {"p": "Like this:", "code": 'answer = input("Are you wearing a Christmas jumper? (yes/no) ")\nif answer == "yes":\n    print("Love the jumper! Have a free candy cane.")\nelse:\n    print("Ho ho ho! Wear one tomorrow for a treat.")'},
    ],
    "check": {"inputs": ["yes"], "win": "Jumpers rewarded. Everyone else gently encouraged.", "py": H + r'''
if C.used == 0:
    fail("Your program didn't ask me anything. Start with `answer = input(\"Are you wearing a Christmas jumper? (yes/no) \")`.")
r = await C.rerun(["yes"])
rest = after_inputs(r, ["yes"]).lower()
if "candy cane" not in rest:
    fail("I typed yes, so they should get a free candy cane. Check your if compares with `\"yes\"`, in speech marks and lower case, using `==`.")
r = await C.rerun(["no"])
rest = after_inputs(r, ["no"])
if not rest.strip():
    fail("I typed no and nothing was printed. Add an `else:` for people without a jumper.")
if "candy cane" in rest.lower():
    fail("I typed no, but they still got the candy cane. That line should only run when the answer is yes. Is it indented inside the if? (and only the yes message should mention the candy cane)")
'''},
    "ext": {
        "title": "Awkward customers",
        "brief": "<p>Some customers type <code>YES</code> or <code>Yes</code>, and miss out on their candy cane. Make those work too. Look up <code>.lower()</code>: it turns <code>YES</code> into <code>yes</code>.</p>",
        "example": "Are you wearing a Christmas jumper? (yes/no) YES\nLove the jumper! Have a free candy cane.",
        "check": {"inputs": ["YES"], "win": "Even the shouty customers get their candy cane.", "py": H + r'''
for typed in ["YES", "Yes", "yes"]:
    r = await C.rerun([typed])
    if "candy cane" not in after_inputs(r, [typed]).lower():
        fail(f"An awkward customer typed {typed} and missed out on their candy cane. Try `answer = answer.lower()` before your if, so it becomes yes.")
r = await C.rerun(["no"])
if "candy cane" in after_inputs(r, ["no"]).lower():
    fail("I typed no, and they still got a candy cane.")
'''},
    },
})

CARDS.append({
    "id": "advent", "shift": 1, "icon": "advent", "title": "The Advent Calendar",
    "summary": "Open the right advent door, or close the café for Christmas Day.",
    "skills": ["if / elif / else", "<= and =="],
    "brief": "<p>Ask for the date in December. Then:</p><ul><li><strong>1 to 24:</strong> open that advent door, e.g. <code>Advent door 12 is open. Here's a chocolate coin!</code></li>"
             "<li><strong>25:</strong> <code>Merry Christmas! The café is closed today.</code></li><li><strong>Anything else:</strong> <code>Advent is over. See you next year!</code></li></ul>",
    "example_label": "Three example runs",
    "example": "What's the date in December? 12\nAdvent door 12 is open. Here's a chocolate coin!\n\nWhat's the date in December? 25\nMerry Christmas! The café is closed today.\n\nWhat's the date in December? 28\nAdvent is over. See you next year!",
    "starter": 'day = int(input("What\'s the date in December? "))\n# 1 to 24: open that advent door\n\n# 25: Merry Christmas, the café is closed\n\n# anything else: advent is over\n',
    "hints": [
        {"p": "Three choices means <code>if</code>, <code>elif</code> and <code>else</code>, all lined up. Test <code>day &lt;= 24</code> first, then <code>day == 25</code>."},
        {"p": "Like this:", "code": 'day = int(input("What\'s the date in December? "))\nif day <= 24:\n    print("Advent door " + str(day) + " is open. Here\'s a chocolate coin!")\nelif day == 25:\n    print("Merry Christmas! The café is closed today.")\nelse:\n    print("Advent is over. See you next year!")'},
    ],
    "check": {"inputs": ["12"], "win": "Right door, right day. You tested the boundaries at 24, 25 and 26.", "py": H + r'''
for typed, kind in [("1", "door"), ("12", "door"), ("24", "door"), ("25", "closed"), ("26", "over"), ("31", "over")]:
    r = await C.rerun([typed])
    rest = after_inputs(r, [typed]).lower()
    got = [k for k in ("door", "closed", "over") if k in rest]
    if len(got) > 1:
        fail(f"I typed {typed} and it printed more than one message. Use `elif` and `else` so only one runs.")
    if typed == "24" and got != ["door"]:
        fail("I typed 24. Christmas Eve is the last advent door, so door 24 should open. That's a boundary: check `<` against `<=`.")
    if typed == "25" and "door" in got:
        fail("I typed 25. That's Christmas Day, so the café is closed, not another advent door. Your first test should stop at 24.")
    if typed == "26" and "closed" in got:
        fail("I typed 26 and it said the café was closed. Only the 25th is Christmas Day: use `==` for that test.")
    if got != [kind]:
        want = {"door": "open advent door " + typed, "closed": "say the café is closed", "over": "say advent is over"}[kind]
        fail(f"I typed {typed}. It should {want}. Yours printed: {shown(rest)} (the message needs the word `{kind}` in it)")
    if kind == "door" and typed not in nums(rest):
        fail(f"I typed {typed}. The message should say which door: `Advent door {typed} is open.` Put `day` into the message with `str(day)`.")
'''},
    "ext": {
        "title": "No such date",
        "brief": "<p>An awkward customer types <code>0</code> or <code>40</code>. December has no day 0 and no day 40! For anything below 1 <strong>or</strong> above 31, print <code>That's not a date in December.</code> Hint: test it first, using <code>or</code>.</p>",
        "example": "What's the date in December? 40\nThat's not a date in December.",
        "check": {"inputs": ["40"], "win": "No more door 0. The awkward customers are sorted.", "py": H + r'''
for typed, kind in [("0", "bad"), ("32", "bad"), ("40", "bad"), ("1", "door"), ("24", "door"), ("25", "closed"), ("31", "over")]:
    r = await C.rerun([typed])
    rest = after_inputs(r, [typed]).lower()
    if kind == "bad":
        if "not a date" not in rest:
            extra = " There's no door 0!" if typed == "0" else ""
            fail(f"I typed {typed}.{extra} It should say `That's not a date in December.` Add `if day < 1 or day > 31:` as your first test.")
        if "door" in rest or "over" in rest:
            fail(f"I typed {typed}. It should only say it's not a date, nothing else. Make the other tests `elif`.")
    elif "not a date" in rest or kind not in rest:
        fail(f"I typed {typed}. That's a real date, so it should work as before. Check the numbers in your new test: `day < 1 or day > 31`.")
'''},
    },
})

# ====================================================================
# Shift 3: Lunch Rush
# ====================================================================
CARDS.append({
    "id": "countdown", "shift": 2, "icon": "clock", "title": "Countdown to Christmas",
    "summary": "Count down the sleeps, then wish everyone a merry Christmas.",
    "skills": ["for loops", "range"],
    "predict": {"q": "What will this print?", "code": 'for i in range(3):\n    print("Ho")\nprint("Merry Christmas!")',
                "o": ["Ho once, then Merry Christmas!", "Ho three times, then Merry Christmas! once", "Ho and Merry Christmas! three times each", "Merry Christmas! only"], "a": 1,
                "e": "Only the indented line is inside the loop, so Ho prints 3 times. Merry Christmas! is back out, so it prints once, after the loop."},
    "brief": "<p>Ask how many sleeps until Christmas. Count down to 1, one line each, then print <code>Merry Christmas!</code> <strong>once</strong> at the end.</p>"
             "<div class=\"note\"><code>range</code> can count backwards: <code>range(5, 0, -1)</code> gives 5, 4, 3, 2, 1. It starts at the first number, stops <strong>before</strong> the second, and goes up by the third (here, down by 1).</div>",
    "example_label": "Example run",
    "example": "How many sleeps until Christmas? 3\n3 sleeps to go...\n2 sleeps to go...\n1 sleeps to go...\nMerry Christmas!",
    "starter": 'sleeps = int(input("How many sleeps until Christmas? "))\n# Count down from sleeps to 1\n\n# Then Merry Christmas! once\n',
    "hints": [
        {"p": "Use <code>for number in range(sleeps, 0, -1):</code> and print <code>number</code> inside the loop. The Merry Christmas line goes after the loop, with no indent."},
        {"p": "Like this:", "code": 'sleeps = int(input("How many sleeps until Christmas? "))\nfor number in range(sleeps, 0, -1):\n    print(str(number) + " sleeps to go...")\nprint("Merry Christmas!")'},
    ],
    "check": {"inputs": ["3"], "loop_tip": "Something inside your loop has to change the number, like `sleeps = sleeps - 1`.",
              "win": "3, 2, 1, Merry Christmas! Perfect countdown.", "py": H + r'''
for n in [3, 1, 5, 0]:
    r = await C.rerun([str(n)])
    ls = lines_of(after_inputs(r, [str(n)]))
    merry = [i for i, l in enumerate(ls) if "merry christmas" in l.lower()]
    seq = [int(re.search(r"\d+", l).group()) for l in ls if re.search(r"\d+", l) and "merry" not in l.lower()]
    want = list(range(n, 0, -1))
    if n > 1 and seq == list(range(1, n + 1)):
        fail(f"I typed {n}. It counted up. Count DOWN from {n} to 1: `range(sleeps, 0, -1)`.")
    if seq and seq[-1] == 0 and n > 0:
        fail(f"I typed {n}. It counted all the way down to 0. Stop at 1: range stops BEFORE its second number, so use `range(sleeps, 0, -1)`.")
    if n > 0 and not seq:
        fail(f"I typed {n} but no countdown appeared. Check your range: to count down you need a step of -1, like `range(sleeps, 0, -1)`.")
    if len(merry) > 1:
        fail(f"I typed {n}. `Merry Christmas!` appeared {len(merry)} times. It should print once, after the countdown: take the indent off that line so it's outside the loop.")
    if not merry:
        fail(f"I typed {n}. After the countdown it should say `Merry Christmas!`")
    if seq != want:
        fail(f"I typed {n}. The countdown should be {', '.join(map(str, want)) or 'nothing at all (0 sleeps!)'}, but yours was {', '.join(map(str, seq)) or 'nothing'}.")
    if merry[0] != len(ls) - 1:
        fail(f"I typed {n}. `Merry Christmas!` should come last, after the countdown.")
'''},
    "ext": {
        "title": "One sleep, not one sleeps",
        "brief": "<p>Did you spot <code>1 sleeps to go...</code>? That's wrong! When there's 1 left it should say <code>1 sleep to go...</code>. Use an <code>if</code> <strong>inside</strong> the loop to pick the right word.</p>",
        "example": "How many sleeps until Christmas? 3\n3 sleeps to go...\n2 sleeps to go...\n1 sleep to go...\nMerry Christmas!",
        "check": {"inputs": ["3"], "win": "Grammar police satisfied. Lovely attention to detail.", "py": H + r'''
for n in [3, 2]:
    r = await C.rerun([str(n)])
    ls = lines_of(after_inputs(r, [str(n)]))
    ones = [l for l in ls if re.match(r"\D*\b1\b", l) and "merry" not in l.lower()]
    if not ones:
        fail(f"I typed {n}, but I couldn't find the line for 1 sleep. The countdown should still work.")
    if "sleeps" in ones[0].lower() or "sleep" not in ones[0].lower():
        fail(f"When there's 1 left it should say `1 sleep to go...` Yours said: {ones[0]}")
    twos = [l for l in ls if re.match(r"\D*\b2\b", l)]
    if not twos or "sleeps" not in twos[0].lower():
        fail("2 sleeps is still more than one, so that line should say `sleeps`. Only the 1 line changes.")
    if sum("merry christmas" in l.lower() for l in ls) != 1:
        fail("`Merry Christmas!` should still appear once, at the end.")
'''},
    },
})

CARDS.append({
    "id": "till", "shift": 2, "icon": "receipt", "title": "The Wonky Till",
    "summary": "The till is broken. Fix the code, then test it properly.",
    "skills": ["fix it", "indentation", "running total"],
    "brief": "<p>The till should ask for <strong>3 prices</strong>, add them up, then show the total <strong>once</strong> at the end and say thank you. Someone has made a mess of the indentation.</p>"
             "<p>Press <strong>Run</strong> to see what Python says. Fix it, then test it with 2, 3 and 4. Be careful: there are <strong>two</strong> bugs, and the second one only shows up when you test.</p>",
    "example_label": "What it should do",
    "example": "Price in pounds? 2\nPrice in pounds? 3\nPrice in pounds? 4\nTotal to pay: £9\nThank you, come again!",
    "starter": 'total = 0\nfor item in range(3):\nprice = int(input("Price in pounds? "))\n    total = total + price\n    print("Total to pay: £" + str(total))\nprint("Thank you, come again!")',
    "hints": [
        {"p": "Bug 1: the line after <code>for ... :</code> must be indented, like the other lines in the loop. Bug 2: should the total be shown every time round the loop, or once at the end?"},
        {"p": "Fixed version:", "code": 'total = 0\nfor item in range(3):\n    price = int(input("Price in pounds? "))\n    total = total + price\nprint("Total to pay: £" + str(total))\nprint("Thank you, come again!")'},
    ],
    "check": {"inputs": ["2", "3", "4"], "defs_only": True, "win": "Till fixed. Both bugs found: one by Python, one by your testing.", "py": H + r'''
for prices in [["2", "3", "4"], ["5", "0", "1"], ["10", "10", "10"]]:
    try:
        r = await C.rerun(prices)
    except CheckFail as e:
        if "more answers" in str(e):
            fail("I typed 3 prices, but it asked for more. It should ask exactly 3 times: leave the loop as `range(3)`.")
        raise
    if r.used < 3:
        fail(f"It should ask for 3 prices, but it only asked {r.used} time{'s' if r.used != 1 else ''}. The `input` line belongs inside the loop.")
    rest = after_inputs(r, prices)
    totals = [l for l in r.out.split("\n") if "total to pay" in l.lower()]
    want = sum(map(int, prices))
    if len(totals) > 1:
        fail(f"It showed `Total to pay` {len(totals)} times. It should show once, after all 3 prices. That line is inside the loop: take its indent off.")
    if not totals or "total to pay" not in rest.lower():
        fail("It should finish by showing `Total to pay`, after all 3 prices.")
    if str(want) not in nums(totals[0]):
        fail(f"I typed {', '.join(prices)}, so the total should be £{want}. Yours said: {totals[0].strip()}. Every price needs adding on, so `total = total + price` belongs inside the loop.")
    if sum("thank you" in l.lower() for l in r.out.split("\n")) != 1:
        fail("It should say `Thank you, come again!` once, at the very end.")
'''},
    "ext": {
        "title": "Any number of items",
        "brief": "<p>Not every customer buys 3 things. First ask <code>How many items?</code>, then ask for that many prices. Hint: put your new variable inside <code>range()</code>.</p>",
        "example": "How many items? 2\nPrice in pounds? 4\nPrice in pounds? 5\nTotal to pay: £9\nThank you, come again!",
        "check": {"inputs": ["2", "4", "5"], "defs_only": True, "win": "One item or twenty, the till copes.", "py": H + r'''
for typed in [["1", "7"], ["2", "4", "5"], ["4", "1", "1", "1", "1"], ["0"]]:
    try:
        r = await C.rerun(typed)
    except CheckFail as e:
        if "more answers" in str(e):
            fail(f"I typed {typed[0]} for how many items, but it kept asking for more prices. Put the number of items into range: `range(items)`.")
        raise
    if r.used < len(typed):
        fail(f"I typed {typed[0]} for how many items, but it didn't ask for the right number of prices. Ask `How many items?` first, then use that number in `range()`.")
    want = sum(map(int, typed[1:]))
    totals = [l for l in r.out.split("\n") if "total to pay" in l.lower()]
    if len(totals) != 1 or str(want) not in nums(totals[0]):
        fail(f"I said {typed[0]} items costing {', '.join(typed[1:]) or 'nothing'}. It should show `Total to pay: £{want}` once.")
'''},
    },
})

CARDS.append({
    "id": "orders", "shift": 2, "icon": "ticket", "title": "Order Up!",
    "summary": "Keep taking orders until they say done.",
    "skills": ["while loops", "counting"],
    "brief": "<p>You don't know how many things a customer will order. Keep asking for items until they type <code>done</code>. Count the items as you go, then say how many there are.</p>"
             "<div class=\"note\">A <code>while</code> loop keeps going as long as its test is True: <code>while item != \"done\":</code> means \"while the item is not done\".</div>",
    "example_label": "Example run",
    "example": "Add an item (or done): latte\nAdd an item (or done): mince pie\nAdd an item (or done): done\nThat's 2 items. Coming right up!",
    "starter": 'count = 0\nitem = input("Add an item (or done): ")\n# Keep going while item is not "done"\n#   add 1 to count\n#   ask for the next item\n\n# After the loop, say how many items\n',
    "hints": [
        {"p": "Inside the loop you need two lines: <code>count = count + 1</code>, then ask again with <code>item = input(...)</code>. If you forget to ask again, the loop never ends!"},
        {"p": "Like this:", "code": 'count = 0\nitem = input("Add an item (or done): ")\nwhile item != "done":\n    count = count + 1\n    item = input("Add an item (or done): ")\nprint("That\'s " + str(count) + " items. Coming right up!")'},
    ],
    "check": {"inputs": ["latte", "mince pie", "done"], "defs_only": True, "win": "Orders counted, and done isn't counted as food.", "py": H + r'''
for typed in [["latte", "mince pie", "done"], ["done"], ["tea", "cake", "soup", "cookie", "done"]]:
    n = len(typed) - 1
    try:
        r = await C.rerun(typed)
    except CheckFail as e:
        if "never ends" in str(e):
            fail(f"I ordered {n} things and typed done, but it got stuck in a loop that never ends. The line that asks for the next item has to be inside the loop, at the end.")
        if "more answers" in str(e):
            fail("I typed done, but it kept asking for more. Check your while test: `while item != \"done\":`")
        raise
    rest = after_inputs(r, typed)
    ns = nums(rest)
    if str(n + 1) in ns and str(n) not in ns:
        fail(f"I ordered {n} things then typed done, but it said {n + 1}. done isn't an item! Make sure you only count inside the loop.")
    if str(n) not in ns:
        fail(f"I ordered {n} things then typed done. It should say `That's {n} items.` Yours printed: {shown(rest)}")
'''},
    "ext": {
        "title": "Read it back",
        "brief": "<p>Customers like to hear their order. Store each item in a <strong>list</strong>, then read it back after the count, one item per line starting with a dash.</p>"
                 "<div class=\"note\">Start with an empty list, <code>order = []</code>. Add to it with <code>order.append(item)</code>. Then <code>for thing in order:</code> to print each one.</div>",
        "example": "Add an item (or done): latte\nAdd an item (or done): mince pie\nAdd an item (or done): done\nThat's 2 items. Coming right up!\n- latte\n- mince pie",
        "check": {"inputs": ["latte", "mince pie", "done"], "win": "Every order read back, in the right order.", "py": H + r'''
for typed in [["latte", "mince pie", "done"], ["tea", "cake", "soup", "done"]]:
    r = await C.rerun(typed)
    ls = [l.lower() for l in lines_of(after_inputs(r, typed))]
    items = typed[:-1]
    found = [next((i for i, l in enumerate(ls) if l.lstrip("- ").strip() == it), -1) for it in items]
    if -1 in found:
        miss = items[found.index(-1)]
        fail(f"I ordered {', '.join(items)}. After done, it should read each one back on its own line. I couldn't find `- {miss}`.")
    if found != sorted(found):
        fail("The items are there, but not in the order they were ordered.")
    if str(len(items)) not in nums(" ".join(ls)):
        fail(f"It should still say `That's {len(items)} items.`")
'''},
    },
})

# ====================================================================
# Shift 4: Christmas Eve
# ====================================================================
MENU = '["Mince pie", "Hot chocolate", "Gingerbread cat", "Yule log", "Candy cane latte"]'

CARDS.append({
    "id": "menu", "shift": 3, "icon": "menu", "title": "The Festive Menu",
    "summary": "Print the Christmas menu, numbered from 1.",
    "skills": ["lists", "for loops"],
    "predict": {"q": "What will this print?", "code": 'menu = ["Tea", "Cake", "Soup"]\nprint(menu[1])',
                "o": ["Tea", "Cake", "Soup", "An error"], "a": 1,
                "e": "Python counts list positions from 0. menu[0] is Tea, so menu[1] is Cake."},
    "brief": "<p>The menu is stored in a list. Print every dish on its own line, numbered from 1. Use a loop, so it still works if the chef changes the list.</p>",
    "example_label": "What it should print",
    "example": "1. Mince pie\n2. Hot chocolate\n3. Gingerbread cat\n4. Yule log\n5. Candy cane latte",
    "starter": "menu = " + MENU + "\n# Print each dish on its own line, numbered from 1\n",
    "hints": [
        {"p": "<code>for dish in menu:</code> gives you each dish in turn. For the number, start a counter at 1 before the loop, print it with the dish, then add 1 to it inside the loop."},
        {"p": "Like this:", "code": "menu = " + MENU + '\nnumber = 1\nfor dish in menu:\n    print(str(number) + ". " + dish)\n    number = number + 1'},
    ],
    "check": {"win": "The menu board is up, and it'll work whatever the chef adds.", "py": H + r'''
def expect(m):
    return [loose(f"{i}. {d}") for i, d in enumerate(m, 1)]
for m in [None, ["Yule log", "Eggnog"], ["Stollen", "Tea", "Toast", "Soup", "Pie", "Trifle"]]:
    r = await C.rerun([]) if m is None else await C.rerun_vars({"menu": m})
    m = m or ["Mince pie", "Hot chocolate", "Gingerbread cat", "Yule log", "Candy cane latte"]
    got = [loose(l) for l in lines_of(r.out)]
    if got == expect(m):
        continue
    if m[0] == "Yule log" and len(got) >= 5:
        fail("I changed the menu to just Yule log and Eggnog, but it still printed 5 dishes. Use a for loop over `menu` instead of printing each dish yourself.")
    plain = [loose(d) for d in m]
    if got == plain:
        fail("The dishes are all there, but they need numbers: `1. Mince pie`, `2. Hot chocolate` and so on.")
    if got and all(g.startswith("1") and not g.startswith("1" + "0") for g in got) and len(got) > 1:
        fail("Every dish is number 1. Add 1 to your counter inside the loop: `number = number + 1`.")
    if got and got[0].startswith("0"):
        fail("The numbers start at 0. Customers count from 1: start your counter at 1.")
    fail(f"It should print {len(m)} lines, starting `1. {m[0]}`. Yours printed: {shown(r.out)}")
'''},
    "ext": {
        "title": "How many treats?",
        "brief": "<p>After the menu, print <code>We have 5 festive treats today.</code> Don't type the 5 yourself: <code>len(menu)</code> tells you how many things are in the list.</p>",
        "example": "1. Mince pie\n...\n5. Candy cane latte\nWe have 5 festive treats today.",
        "check": {"win": "len() counts for you, whatever is on the menu.", "py": H + r'''
for m in [None, ["Yule log", "Eggnog"]]:
    r = await C.rerun([]) if m is None else await C.rerun_vars({"menu": m})
    n = 5 if m is None else 2
    ls = [l for l in lines_of(r.out) if "treat" in l.lower()]
    if not ls:
        fail("After the menu, print `We have 5 festive treats today.`")
    if str(n) not in nums(ls[-1]):
        if m:
            fail("I changed the menu to 2 dishes, but it still said 5. Use `len(menu)` instead of typing 5.")
        fail("It should say there are 5 treats. Use `str(len(menu))`.")
'''},
    },
})

CARDS.append({
    "id": "search", "shift": 3, "icon": "magnify", "title": "Is It On the Menu?",
    "summary": "A customer asks for a dish. Is it on tonight?",
    "skills": ["lists", "in", "if / else"],
    "brief": "<p>Ask which dish they'd like. If it's on the menu, say yes. If not, say sorry. Put what they asked for into both messages.</p>"
             "<div class=\"note\">Python can search a list for you: <code>if wanted in menu:</code> is True if the dish is anywhere in the list.</div>",
    "example_label": "Two example runs",
    "example": "Which dish would you like? Yule log\nYes! Yule log is on the menu.\n\nWhich dish would you like? Pizza\nSorry, we don't have Pizza today.",
    "starter": "menu = " + MENU + '\nwanted = input("Which dish would you like? ")\n# If wanted is in the menu, say yes. Otherwise, say sorry.\n',
    "hints": [
        {"p": "One <code>if</code> with <code>in</code>, and an <code>else</code>. No loop needed: <code>in</code> does the searching."},
        {"p": "Like this:", "code": "menu = " + MENU + '\nwanted = input("Which dish would you like? ")\nif wanted in menu:\n    print("Yes! " + wanted + " is on the menu.")\nelse:\n    print("Sorry, we don\'t have " + wanted + " today.")'},
    ],
    "check": {"inputs": ["Yule log"], "win": "Every dish found, and the pizza fans let down gently.", "py": H + r'''
for typed, on in [("Yule log", True), ("Pizza", False), ("Mince pie", True), ("Candy cane latte", True), ("Sprouts", False)]:
    r = await C.rerun([typed])
    rest = after_inputs(r, [typed])
    low = rest.lower()
    if low.count("sorry") > 1:
        fail(f"I asked for {typed} and it said sorry {low.count('sorry')} times. Use `if wanted in menu:` with one else, instead of a loop.")
    if on and "sorry" in low:
        fail(f"I asked for {typed}, which IS on the menu, but it said sorry. Check you're using `if wanted in menu:`")
    if not on and "sorry" not in low:
        fail(f"I asked for {typed}, which isn't on the menu, so it should say sorry.")
    if loose(typed) not in loose(rest):
        fail(f"I asked for {typed}. Put what they asked for into the message, like `Yes! {typed} is on the menu.`")
'''},
    "ext": {
        "title": "Lower case customers",
        "brief": "<p>A customer types <code>yule log</code> in lower case, and is told it's not on. Make the search ignore capitals. You'll need a loop: go through each dish, compare <code>dish.lower()</code> with <code>wanted.lower()</code>, and set <code>found = True</code> if they match. Then decide what to print <strong>after</strong> the loop.</p>",
        "example": "Which dish would you like? YULE LOG\nYes! YULE LOG is on the menu.",
        "check": {"inputs": ["yule log"], "win": "Capitals or not, every dish is found. That found flag is a classic.", "py": H + r'''
for typed, on in [("yule log", True), ("YULE LOG", True), ("Mince pie", True), ("hot CHOCOLATE", True), ("pizza", False)]:
    r = await C.rerun([typed])
    low = after_inputs(r, [typed]).lower()
    if low.count("sorry") > 1 or low.count("yes") > 1:
        fail(f"I asked for {typed} and it printed more than one answer. Print after the loop has finished, using your found flag.")
    if on and "sorry" in low:
        fail(f"I asked for {typed} and it said sorry. Compare `dish.lower() == wanted.lower()` inside your loop.")
    if not on and "sorry" not in low:
        fail(f"I asked for {typed}, which isn't on the menu, so it should say sorry.")
'''},
    },
})

CARDS.append({
    "id": "chef", "shift": 3, "icon": "star", "title": "Head Chef: Christmas Discount",
    "summary": "Write your own subroutine: £5 off bills of £20 or more.",
    "skills": ["subroutines", "return"],
    "predict": {"q": "What will this print?", "code": 'def double(n):\n    return n * 2\n\nx = double(4)\nprint(x)',
                "o": ["4", "8", "n * 2", "Nothing"], "a": 1,
                "e": "double(4) sends back 4 * 2, which is 8. The main program stores it in x and prints it."},
    "brief": "<p>Finish the subroutine <code>christmas_discount(total)</code>. If the total is <strong>£20 or more</strong>, take £5 off. Then <code>return</code> the total.</p>"
             "<p>Then finish the main program: send the bill in, save what comes back, and print it. It works just like <code>health = trap_room(health)</code> in Escape the Dungeon.</p>",
    "example_label": "Two example runs",
    "example": "What's the bill in pounds? 30\nYou pay £25\n\nWhat's the bill in pounds? 12\nYou pay £12",
    "starter": 'def christmas_discount(total):\n    # If total is 20 or more, take 5 off\n\n    return total\n\nbill = int(input("What\'s the bill in pounds? "))\n# Send bill into your subroutine and save what comes back\n\n# Print what they pay\n',
    "hints": [
        {"p": "Inside the subroutine: <code>if total &gt;= 20:</code> then <code>total = total - 5</code>, indented. In the main program: <code>bill = christmas_discount(bill)</code>."},
        {"p": "Like this:", "code": 'def christmas_discount(total):\n    if total >= 20:\n        total = total - 5\n    return total\n\nbill = int(input("What\'s the bill in pounds? "))\nbill = christmas_discount(bill)\nprint("You pay £" + str(bill))'},
    ],
    "check": {"inputs": ["30"], "win": "Head chef! Your subroutine takes a value in, and sends the answer back.", "py": H + r'''
C.need("christmas_discount", 1)
for t, want in [(30, 25), (20, 15), (19, 19), (0, 0), (100, 95)]:
    r = await C.call("christmas_discount", t)
    if r.ret is None:
        fail(f"I tested `christmas_discount({t})` and nothing came back. Keep `return total` as the last line of the subroutine, lined up with the if.")
    if t == 20 and r.ret == 20:
        fail("I tested `christmas_discount(20)`. £20 counts, so it should send back 15. That's a boundary: check `>` against `>=`.")
    if t == 19 and r.ret != 19:
        fail(f"I tested `christmas_discount(19)`. That's under £20, so no discount: it should send back 19, not {r.ret!r}.")
    if r.ret != want:
        fail(f"I tested `christmas_discount({t})`. It should send back {want}, but sent back {r.ret!r}.")
for typed, want in [("40", 35), ("12", 12)]:
    r = await C.rerun([typed])
    rest = after_inputs(r, [typed])
    if str(want) not in nums(rest):
        fail(f"Your subroutine works! But when I typed {typed} for the bill, the program should print `You pay £{want}`. It printed: {shown(rest)}. Did you save what came back, with `bill = christmas_discount(bill)`?")
'''},
    "ext": {
        "title": "Your own festive offer",
        "self": True,
        "brief": "<p>Invent your own Christmas offer as a second subroutine. Some ideas: a free mince pie for bills over £30, double loyalty stamps on the 24th, or a sprout surcharge (only joking). Send a value in, <code>return</code> the answer, and call it from your main program.</p>"
                 "<p>Test it with at least three values, including one right on your boundary. Tick it off when you're happy.</p>",
    },
})
