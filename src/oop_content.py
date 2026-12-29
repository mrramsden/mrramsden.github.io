"""All the content for The Monster Workshop: object-oriented programming from scratch (A Level, OCR H446 and AQA 7517).
Every code sample, predict answer and check in here is run by test_oop.py before the page goes anywhere.

One running example grows from an empty class to a whole program: Monster, then Dragon and Ghost, then a Room full of them.
Each task's starter carries on from the previous topic's model answer (solutions_oop.py)."""

TOPICS = []

# ==================================================================== 1
TOPICS.append({
    "id": "class", "title": "Class", "colour": "blue", "tag": "The blueprint.",
    "plain": """<p>A <strong>class</strong> is a blueprint. It describes what every monster will <em>have</em> and what every monster will be able to <em>do</em>. It isn't a monster itself.</p>
<p>Think of an architect's plan for a house. You can't live in the plan, but you can build as many houses from it as you like.</p>""",
    "also": "Also called a template. You'll also hear that a class is a type you've made yourself, alongside built-in ones like <code>int</code> and <code>str</code>.",
    "diagram": {"classes": [{"name": "Monster", "attrs": [], "methods": []}], "objs": [], "cap": "One blueprint. No monsters yet."},
    "example": '''class Monster:
    pass

print(Monster)''',
    "note": "pass means \"nothing in here yet\". Python won't allow an empty block, so pass fills the gap. The output is Python's way of saying \"Monster is a class\".",
    "change": ["Change the name to <code>Goblin</code> in both places and run it.", "Delete the <code>pass</code> line and run it. Read the error, then put it back.",
               "Class names start with a capital letter by convention. Try <code>monster</code>: it still runs, but other programmers will grumble."],
    "predict": {"q": "This program runs without errors. How many monsters does it make?", "code": '''class Monster:
    pass

class Room:
    pass''', "o": ["None", "One", "Two"], "a": 0, "concept": True,
        "e": "None. It defines two blueprints, but nothing has been built from either of them."},
    "task": {"html": "<p>The dungeon needs rooms as well as monsters. Under <code>Monster</code>, write an empty class called <code>Room</code>, with a capital R.</p>",
        "starter": '''class Monster:
    pass

# Write the Room class here
''',
        "hints": ["It has the same shape as <code>Monster</code>: the word class, the name, a colon, then an indented line.", "The indented line can just be <code>pass</code>."],
        "check": {"win": "You've got two blueprints. Next, let's build something from them.", "py": r'''
C.need_class("Monster")
C.need_class("Room")
'''}},
    "define": "A class is a template that defines the attributes and methods its objects will have.",
    "ocr": "<p>\"Describe what is meant by a class\" is a 2-mark question. Go beyond \"a blueprint\": say it's a <strong>template</strong>, that it defines <strong>attributes and methods</strong>, and that it's <strong>used to make objects</strong>.</p><p>In OCR pseudocode a class ends with <code>endclass</code>.</p>",
    "aqa": "<p>AQA's wording is that a class defines <strong>methods and property/attribute fields</strong> that capture the common behaviours and characteristics of objects. Behaviours are the methods. Characteristics are the attributes.</p>",
})

# ==================================================================== 2
TOPICS.append({
    "id": "object", "title": "Object", "colour": "green", "tag": "One real thing, built from the blueprint.",
    "plain": """<p>An <strong>object</strong> is one actual monster, built from the class. You can have hundreds of objects from a single class, and each one is separate: it has its own place in memory and will hold its own values.</p>
<p>The variable name isn't the object. It's a label that points at one. So two names can point at two monsters, or both point at the same monster.</p>""",
    "also": "Also called an <strong>instance</strong>. \"An object of the Monster class\" and \"an instance of Monster\" mean exactly the same thing.",
    "diagram": {"classes": [{"name": "Monster", "attrs": [], "methods": []}], "objs": [["grub", "Monster", {}], ["fang", "Monster", {}]], "cap": "One class, two separate objects."},
    "example": '''class Monster:
    pass

grub = Monster()
fang = Monster()

print(type(grub))
print("Same monster?", grub is fang)''',
    "note": "type() tells you which class an object was built from. The word is asks whether two names point at the very same object, so here it's False.",
    "change": ["Add a third monster called <code>mog</code>.", "Add the line <code>fang = grub</code> just before the last line. What does it print now, and why?",
               "Add <code>print(grub)</code>. The long number is where that object lives in memory."],
    "predict": {"q": "What does this print?", "code": '''class Monster:
    pass

grub = Monster()
fang = Monster()
mog = fang
print(mog is grub, mog is fang)''', "o": ["True True", "False True", "False False"], "a": 1,
        "e": "mog = fang doesn't build a new monster. It sticks a second label on Fang's object. There are three names here, but only two objects."},
    "task": {"html": "<p>This program should have two monsters, but it only has one with two names. Change <strong>one line</strong> so that <code>grub</code> and <code>fang</code> are two different Monster objects.</p>",
        "starter": '''class Monster:
    pass

class Room:
    pass

grub = Monster()
fang = grub

print("Same monster?", grub is fang)''',
        "hints": ["Which line sticks a second label on Grub instead of building something new?", "Copy the way <code>grub</code> was made. Don't forget the brackets."],
        "check": {"win": "Two names, two objects.", "py": r'''
M = C.need_class("Monster")
for n in ("grub", "fang"):
    if n not in ns: fail(f"I can't find a variable called `{n}`. Keep both names.")
    if ns[n] is M: fail(f"`{n}` is the class itself, not a monster. The brackets are what build the object: `{n} = Monster()`.")
    if not isinstance(ns[n], M): fail(f"`{n}` should be a Monster object, but it's {type(ns[n]).__name__}. Build it with `Monster()`.")
if ns["grub"] is ns["fang"]:
    fail("`grub` and `fang` still point at the same monster. `fang = grub` copies the label, not the monster. Build a new one with `Monster()`.")
'''}},
    "define": "An object is an instance of a class, with its own values for the attributes.",
    "ocr": "<p>A question can ask you to tell class, object, method and attribute apart. For an object, say it is <strong>instantiated from a class</strong>, or that it is an instance of a class.</p>",
    "aqa": "<p>AQA talks about a <strong>reference</strong> to the object being stored in a <strong>reference variable</strong> of the class type. That's the \"label that points at it\" idea, in exam words.</p>",
})

# ==================================================================== 3
TOPICS.append({
    "id": "inst", "title": "Instantiation", "colour": "amber", "tag": "The act of building one.",
    "plain": """<p><strong>Instantiation</strong> is the word for making an object from a class. The class is the plan, the object is the house, and instantiation is the building work.</p>
<p>In Python you do it by writing the class name followed by brackets: <code>Monster()</code>. Every time that line runs, a brand new object appears.</p>""",
    "also": "\"Instantiate a Monster\", \"create an instance of Monster\" and \"make a Monster object\" all mean this.",
    "diagram": {"classes": [{"name": "Monster", "attrs": [], "methods": []}], "objs": [["pack[0]", "Monster", {}], ["pack[1]", "Monster", {}], ["pack[2]", "Monster", {}]], "cap": "Monster() ran three times, so there are three objects."},
    "example": '''class Monster:
    pass

pack = []
for i in range(3):
    pack.append(Monster())

print(len(pack), "monsters in the pack")
print("Same monster?", pack[0] is pack[1])''',
    "note": "Monster() is inside the loop, so it runs three times and builds three separate monsters. They don't each need their own variable name: a list can hold them.",
    "change": ["Make the pack 10 strong.", "Move the building work outside the loop: put <code>one = Monster()</code> above it and append <code>one</code> each time. How many monsters are there really?"],
    "predict": {"q": "Look closely at how fang is made. What does this print?", "code": '''class Monster:
    pass

grub = Monster()
fang = Monster
print(type(grub) is Monster, fang is Monster)''', "o": ["True True", "True False", "False True"], "a": 0,
        "e": "There are no brackets after the second Monster, so nothing was built. fang is just another name for the class. No brackets, no object."},
    "task": {"html": "<p>Instantiate three things:</p><ul><li>a Monster called <code>boss</code></li><li>a Room called <code>lair</code></li><li>a list called <code>pack</code> holding <strong>five separate</strong> Monster objects, using a loop</li></ul>",
        "starter": '''class Monster:
    pass

class Room:
    pass

# boss, lair and pack
''',
        "hints": ["Start with <code>pack = []</code>, then a loop that runs 5 times.", "Inside the loop: <code>pack.append(Monster())</code>. The brackets after Monster do the building."],
        "check": {"win": "Seven objects from two classes.", "py": r'''
M, R = C.need_class("Monster"), C.need_class("Room")
for n, cls in (("boss", M), ("lair", R)):
    if n not in ns: fail(f"I can't find a variable called `{n}`. Make it with `{n} = {cls.__name__}()`.")
    if ns[n] is cls: fail(f"`{n}` is the class itself. Add brackets to build the object: `{n} = {cls.__name__}()`.")
    if not isinstance(ns[n], cls): fail(f"`{n}` should be a {cls.__name__} object.")
p = ns.get("pack")
if not isinstance(p, list): fail("`pack` should be a list. Start with `pack = []`, then append to it in a loop.")
if any(x is M for x in p): fail("`pack` holds the class itself, not monsters. Append `Monster()`, with the brackets.")
if len(p) != 5: fail(f"`pack` should hold 5 monsters, but it holds {len(p)}.")
if not all(isinstance(x, M) for x in p): fail("Everything in `pack` should be a Monster object.")
if len({id(x) for x in p}) != 5:
    fail("`pack` has 5 entries, but some of them are the same monster listed again. `Monster()` has to run once for each one, so put it inside the loop.")
'''}},
    "define": "Instantiation is creating an object (an instance) from a class.",
    "ocr": "<p>OCR pseudocode uses the word <code>new</code>: <code>boss = new Monster()</code>. Python doesn't. Python style is accepted too.</p><p>Instantiation isn't named in the OCR specification, but it is used and tested. Examiners report that writing this one line, with the right values in the brackets, is often a weak spot.</p>",
    "aqa": "<p><strong>Named in the specification.</strong> Objects are created using a <strong>constructor</strong> (that's topic 6), and a reference to the new object is assigned to a variable.</p>",
})

# ==================================================================== 4
TOPICS.append({
    "id": "attr", "title": "Attribute", "colour": "purple", "tag": "What an object knows.",
    "plain": """<p>An <strong>attribute</strong> is a variable that belongs to an object. It holds one piece of data about that object, such as a monster's name or its health.</p>
<p>You reach it with a dot: <code>grub.health</code> means \"the health that belongs to grub\". Every object has its own copy, so changing Grub's health does nothing to Fang's.</p>""",
    "also": "Also called a <strong>property</strong>, a <strong>field</strong> or an <strong>instance variable</strong>. AQA writes \"property/attribute\". OCR writes \"attribute\".",
    "diagram": {"classes": [{"name": "Monster", "attrs": ["name", "health"], "methods": []}], "objs": [["grub", "Monster", {"name": '"Grub"', "health": "30"}], ["fang", "Monster", {"name": '"Fang"', "health": "45"}]], "cap": "Same attributes, different values."},
    "example": '''class Monster:
    pass

grub = Monster()
grub.name = "Grub"
grub.health = 30

fang = Monster()
fang.name = "Fang"
fang.health = 45

print(grub.name, "has", grub.health, "health")
print(fang.name, "has", fang.health, "health")''',
    "note": "Setting attributes one at a time like this is slow, and it's easy to forget one. It's only to show what attributes are. The constructor in topic 6 does it properly.",
    "change": ["Take 10 off Fang's health with <code>fang.health = fang.health - 10</code> before the prints. Does Grub's change?", "Delete the line that gives Grub his health. What error do you get?"],
    "predict": {"q": "What does this print?", "code": '''class Monster:
    pass

grub = Monster()
fang = Monster()
grub.health = 30
fang.health = 45
fang.health = fang.health - 20
print(grub.health, fang.health)''', "o": ["10 25", "30 25", "30 45"], "a": 1,
        "e": "Only Fang's health changed. Each object keeps its own values, even though the attribute has the same name."},
    "task": {"html": "<p>Grub is set up. Now:</p><ul><li>give <code>fang</code> the name <code>\"Fang\"</code> and 45 health</li><li>hit Grub: take 12 off his health with a calculation (don't work out the answer yourself)</li></ul>",
        "starter": '''class Monster:
    pass

grub = Monster()
grub.name = "Grub"
grub.health = 30

fang = Monster()
# Give Fang a name and health

# Take 12 off Grub's health

print(grub.name, grub.health)''',
        "hints": ["Copy Grub's two lines and change the part before the dot.", "<code>grub.health = grub.health - 12</code>, or the shorter <code>grub.health -= 12</code>"],
        "check": {"win": "Each monster is keeping its own data.", "py": r'''
C.need_class("Monster")
g, f = ns.get("grub"), ns.get("fang")
if g is None or f is None: fail("Keep both variables, `grub` and `fang`.")
for a, want in (("name", "Fang"), ("health", 45)):
    if not hasattr(f, a): fail(f"Fang doesn't have a `{a}` yet. Set it with `fang.{a} = ...`")
    if getattr(f, a) != want: fail(f"`fang.{a}` should be `{want!r}`, but it's `{getattr(f, a)!r}`.")
if g.health == 30: fail("Grub still has 30 health. Take 12 off with a line that starts `grub.health =`.")
if g.health != 18: fail(f"Grub started with 30 and lost 12, so he should have 18, but he has {g.health}.")
for n in ast.walk(C.tree()):
    if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Attribute) and n.targets[0].attr == "health" and isinstance(n.value, ast.Constant) and n.value.value == 18:
        fail("You worked out 18 yourself. Let Python do it, so it still works if Grub starts with a different health: `grub.health = grub.health - 12`.")
'''}},
    "define": "An attribute is a variable that belongs to an object and holds data about it.",
    "ocr": "<p>You may be asked to <strong>identify an attribute</strong> in a class for 1 mark. Copy the name exactly as it's printed, and don't include <code>private</code>.</p>",
    "aqa": "<p>Same idea, but Paper 1 asks for the exact identifier from the Skeleton Program. Mark schemes ignore capitals, but reject misspellings and any extra code copied along with it.</p>",
})

# ==================================================================== 5
TOPICS.append({
    "id": "method", "title": "Method", "colour": "blue", "tag": "What an object can do.",
    "plain": """<p>A <strong>method</strong> is a function that lives inside a class. If attributes are what a monster <em>knows</em>, methods are what a monster can <em>do</em>.</p>
<p>You call it on an object, with a dot: <code>grub.describe()</code>. The method needs to know <em>which</em> monster it's working with, so Python passes the object in for you. It arrives as the first parameter, which we always call <code>self</code>.</p>""",
    "also": "A method is still a function or a procedure. It's only called a method because it belongs to a class.",
    "diagram": {"classes": [{"name": "Monster", "attrs": ["name", "health"], "methods": ["describe()"]}], "objs": [["grub", "Monster", {"name": '"Grub"', "health": "30"}]], "cap": "grub.describe() runs describe with self pointing at grub."},
    "example": '''class Monster:
    def describe(self):
        print(self.name, "has", self.health, "health")

grub = Monster()
grub.name = "Grub"
grub.health = 30

grub.describe()''',
    "note": "The def has one parameter, self, but the call has empty brackets. That's not a mistake. grub.describe() means \"run describe with self set to grub\".",
    "change": ["Make a second monster and call <code>describe()</code> on it. The same code now talks about a different monster.", "Delete <code>self</code> from the def's brackets and run it. This is the most common OOP error in Python, so it's worth meeting now."],
    "predict": {"q": "What does this print?", "code": '''class Monster:
    def describe(self):
        print(self.name, self.health)

grub = Monster()
grub.name = "Grub"
grub.health = 30
fang = Monster()
fang.name = "Fang"
fang.health = 45
fang.describe()''', "o": ["Grub 30", "Fang 45", "Grub 30, then Fang 45"], "a": 1,
        "e": "The object before the dot becomes self. fang.describe() sets self to fang, so self.name is \"Fang\"."},
    "task": {"html": "<p>Give <code>Monster</code> a second method, <code>take_damage(self, amount)</code>. It should take <code>amount</code> off this monster's health. It doesn't need to print or return anything.</p>",
        "starter": '''class Monster:
    def describe(self):
        print(self.name, "has", self.health, "health")

    # Write take_damage here

grub = Monster()
grub.name = "Grub"
grub.health = 30

grub.take_damage(10)
grub.describe()''',
        "hints": ["The def line needs both <code>self</code> and <code>amount</code> in its brackets. Line it up with the other def.", "Inside: <code>self.health = self.health - amount</code>. Both healths need <code>self.</code> in front."],
        "check": {"what": "When I ran your program", "win": "One method, and it works for every monster.", "py": r'''
a, b = await C.make("Monster"), await C.make("Monster")
a.name, a.health, b.name, b.health = "Test", 50, "Other", 80
r = await C.do(a, "take_damage", 20, label="test")
if a.health == 50: fail("I made a monster with 50 health and called `take_damage(20)`, but its health is still 50. Did you store the answer back in `self.health`?")
if a.health == 40: fail("I called `take_damage(20)` on a monster with 50 health, and it only lost 10. Use the parameter `amount`, not a fixed number.")
if a.health != 30: fail(f"I called `take_damage(20)` on a monster with 50 health. It should have 30 left, but it has {a.health}.")
if b.health != 80: fail("Hitting one monster changed a different monster too. Use `self.health`, so it only changes the one the method was called on.")
await C.do(a, "take_damage", 5, label="test")
if a.health != 25: fail(f"A second hit of 5 should take it from 30 to 25, but it's {a.health}.")
'''}},
    "define": "A method is a subroutine that belongs to a class and defines something its objects can do.",
    "ocr": "<p>OCR pseudocode methods are written as a <strong>procedure</strong> (does a job) or a <strong>function</strong> (returns a value), with <code>public</code> or <code>private</code> in front. Picking the wrong one can lose the mark. There's no <code>self</code>, but it's accepted if you answer in Python.</p>",
    "aqa": "<p>On Paper 1 you write real Python, so <code>self</code> must be there. AQA also expects you to know about <strong>abstract, virtual and static</strong> methods. OCR says learners aren't expected to know static methods. See <a href=\"#boards\">OCR and AQA</a>.</p>",
})

# ==================================================================== 6
TOPICS.append({
    "id": "init", "title": "Constructor and self", "colour": "green", "tag": "Every monster arrives ready to use.",
    "plain": """<p>The <strong>constructor</strong> is a special method that runs automatically when an object is made. Its job is to give the new object its starting attributes, so nothing gets forgotten.</p>
<p>In Python it's always called <code>__init__</code>, with two underscores on each side. The values you put in the brackets, <code>Monster(\"Grub\", 30)</code>, are passed to it.</p>
<p><strong>self</strong> is \"this object, the one being worked on right now\". Look at <code>self.name = name</code>. The two names aren't the same thing: <code>name</code> on the right is the parameter, which vanishes when the constructor ends. <code>self.name</code> on the left is the attribute, which stays with the monster.</p>""",
    "also": "Said out loud as \"dunder init\" (double underscore). \"Initialise\" just means \"give a starting value\".",
    "diagram": {"classes": [{"name": "Monster", "attrs": ["name", "health"], "methods": ["__init__(name, health)", "describe()"]}], "objs": [["grub", "Monster", {"name": '"Grub"', "health": "30"}]], "cap": "Monster(\"Grub\", 30) builds the object, then __init__ fills it in."},
    "example": '''class Monster:
    def __init__(self, name, health):
        self.name = name
        self.health = health

    def describe(self):
        print(self.name, "has", self.health, "health")

grub = Monster("Grub", 30)
fang = Monster("Fang", 45)
grub.describe()
fang.describe()''',
    "note": "Two lines now do what six did before. You never call __init__ yourself: making the object calls it for you.",
    "change": ["Add <code>print(\"A monster is born!\")</code> as the first line of <code>__init__</code>. When does it appear?", "Try <code>Monster(\"Mog\")</code> with no health. Read what the error says is missing.",
               "Swap a line round to <code>name = self.name</code>. Why does that break?"],
    "predict": {"q": "The constructor sets one attribute that isn't a parameter. What does this print?", "code": '''class Monster:
    def __init__(self, name):
        self.name = name
        self.level = 1

grub = Monster("Grub")
fang = Monster("Fang")
grub.level = grub.level + 2
print(grub.level, fang.level)''', "o": ["3 1", "3 3", "Error: level is missing from the brackets"], "a": 0,
        "e": "Every monster starts at level 1, so there's no need to pass it in. Then only Grub levels up. If a value is always the same at the start, set it inside the constructor."},
    "task": {"html": "<p>Give the constructor two more attributes:</p><ul><li><code>damage</code>, passed in as a <strong>third parameter</strong> after health</li><li><code>max_health</code>, which always starts equal to health. It is <strong>not</strong> a parameter</li></ul><p>Then fix the two lines that make the monsters: Grub does 5 damage and Fang does 8.</p>",
        "starter": '''class Monster:
    def __init__(self, name, health):
        self.name = name
        self.health = health

    def describe(self):
        print(self.name, "has", self.health, "health")

    def take_damage(self, amount):
        self.health = self.health - amount

grub = Monster("Grub", 30)
fang = Monster("Fang", 45)
grub.describe()
fang.describe()''',
        "hints": ["Add <code>damage</code> to the def's brackets, then store it: <code>self.damage = damage</code>.", "<code>self.max_health = health</code> uses a value you already have, so the brackets stay at four things: self, name, health, damage."],
        "check": {"what": "When I ran your program", "win": "Every new monster now arrives with all four attributes set.", "py": r'''
C.need_class("Monster")
init = C.method_node("Monster", "__init__")
if init is None: fail("I can't find `__init__` inside `Monster`. It needs two underscores on each side.")
ps = [a.arg for a in init.args.args]
if "max_health" in ps: fail("`max_health` shouldn't be in the brackets. It always starts equal to `health`, so set it inside the constructor: `self.max_health = health`.")
if len(ps) != 4: fail(f"The constructor's brackets should hold self, name, health and damage. Yours hold: `{', '.join(ps)}`.")
t = await C.make("Monster", "Test", 60, 7)
for a, want in (("name", "Test"), ("health", 60), ("damage", 7), ("max_health", 60)):
    if not hasattr(t, a): fail(f"I made `Monster(\"Test\", 60, 7)`, but it has no `{a}` attribute. Store it with `self.{a} = ...` inside `__init__`.")
    if getattr(t, a) != want: fail(f"I made `Monster(\"Test\", 60, 7)`. Its `{a}` should be `{want!r}`, but it's `{getattr(t, a)!r}`.")
await C.do(t, "take_damage", 10, label="test")
if t.max_health != 60: fail("Taking damage should change `health` but leave `max_health` alone.")
for n, d in (("grub", 5), ("fang", 8)):
    if getattr(ns.get(n), "damage", None) != d: fail(f"`{n}` should be made with {d} damage as the third value in the brackets.")
'''}},
    "define": "A constructor is a method that runs automatically when an object is instantiated and sets the starting values of its attributes.",
    "ocr": "<p>In OCR pseudocode the constructor is a procedure called <code>new</code>: <code>public procedure new(givenName, givenHealth)</code>. You'll often be asked to write one.</p><p>Two slips examiners keep reporting: adding parameters for values that are <strong>always the same</strong> (just what you avoided with <code>max_health</code>), and assigning <strong>backwards</strong>, attribute into parameter.</p>",
    "aqa": "<p>AQA says a constructor can be <strong>explicit</strong> (you wrote one) or <strong>implicit</strong> (you didn't, so the language supplies a default). Topics 1 to 5 used the implicit one. On Paper 1 you write <code>__init__</code> for real.</p>",
})

# ==================================================================== 7
TOPICS.append({
    "id": "encap", "title": "Encapsulation", "colour": "amber", "tag": "Keep the data safe. Getters and setters.",
    "plain": """<p>At the moment, any line of code can write <code>grub.health = -500</code>. Nothing stops it, and now the game is broken.</p>
<p><strong>Encapsulation</strong> means bundling data together with the methods that use it, and only letting other code reach that data <em>through</em> those methods. It takes three parts:</p>
<ul><li>make the attribute <strong>private</strong>, so code outside the class can't touch it. In Python, start its name with two underscores: <code>self.__health</code></li>
<li>a <strong>getter</strong>: a method that returns the value</li>
<li>a <strong>setter</strong>: a method that changes the value, and can refuse or fix a bad one</li></ul>
<p>It's like a cash machine. You can take money out, but only by asking the machine, and the machine checks first.</p>""",
    "also": "Getters are also called accessors, and setters mutators. Not every attribute needs a setter: if nothing should change it, don't write one.",
    "diagram": {"classes": [{"name": "Monster", "attrs": ["- name", "- health"], "methods": ["+ get_health()", "+ set_health(h)"]}], "objs": [["grub", "Monster", {"__name": '"Grub"', "__health": "30"}]], "cap": "- means private and + means public. The only way to the data is through the methods."},
    "example": '''class Monster:
    def __init__(self, name, health):
        self.__name = name
        self.__health = health

    def get_health(self):
        return self.__health

    def set_health(self, health):
        if health < 0:
            health = 0
        self.__health = health

grub = Monster("Grub", 30)
grub.set_health(-500)
print(grub.get_health())''',
    "note": "The setter spotted the bad value and stored 0 instead. Inside the class you write self.__health. Outside, you have to use the methods.",
    "change": ["Add <code>print(grub.__health)</code> at the end. That error is encapsulation working.", "Change the getter to <code>print</code> the health instead of returning it. Why does the output now have <code>None</code> in it?",
               "<strong>Being honest about Python:</strong> it doesn't truly lock the attribute. It quietly renames it to <code>_Monster__health</code>. Try printing <code>grub._Monster__health</code>. Languages like Java and C# do enforce it."],
    "predict": {"q": "A sneaky one. Code outside the class tries to cheat. What does it print?", "code": '''class Monster:
    def __init__(self, health):
        self.__health = health

    def get_health(self):
        return self.__health

grub = Monster(30)
grub.__health = 999
print(grub.get_health())''', "o": ["999", "30", "An error message"], "a": 1,
        "e": "The real health is safe. The cheat line made a brand new, separate attribute on the outside, and the getter still returns the private one. There's no error, which makes this bug hard to spot."},
    "task": {"html": """<p>Lock the monster down. <code>name</code> has been done for you as a model.</p><ol><li>Make <code>health</code>, <code>max_health</code> and <code>damage</code> private too.</li><li>Write a getter, <code>get_health</code>.</li>
<li>Write a setter, <code>set_health(self, health)</code>. Below 0 it stores 0. Above the maximum it stores the maximum.</li><li>Change <code>take_damage</code> so it uses <code>set_health</code>. Then health can never go below 0.</li></ol>""",
        "starter": '''class Monster:
    def __init__(self, name, health, damage):
        self.__name = name
        self.health = health
        self.max_health = health
        self.damage = damage

    def get_name(self):
        return self.__name

    # get_health and set_health go here

    def take_damage(self, amount):
        self.health = self.health - amount

grub = Monster("Grub", 30, 5)
grub.take_damage(100)
print(grub.get_name(), "has", grub.get_health(), "health")''',
        "hints": ["The getter is two lines and looks just like <code>get_name</code>: a def with only self in the brackets, then a return.", "In the setter, use <code>if</code> and <code>elif</code> to fix the value first, then store it once at the end. <code>take_damage</code> becomes one line: <code>self.set_health(self.__health - amount)</code>"],
        "check": {"what": "When I ran your program", "win": "Health is private, and nothing can push it out of range.", "py": r'''
t = await C.make("Monster", "Test", 50, 5)
for a in ("name", "health", "max_health", "damage"):
    if hasattr(t, a): fail(f"I can still reach `{a}` from outside the class. Make it private by writing `self.__{a}` everywhere it's used.")
    if not hasattr(t, "_Monster__" + a): fail(f"I can't find a private `__{a}`. Set `self.__{a}` in the constructor, spelt exactly like that.")
r = await C.do(t, "get_health", label="test")
if r.ret is None: fail("`get_health()` didn't give me anything back. A getter must `return` the value" + (", not print it." if r.out.strip() else "."))
if r.ret != 50: fail(f"I made a monster with 50 health, but `get_health()` returned `{r.ret!r}`.")
async def try_set(v, want, why):
    await C.do(t, "set_health", v, label="test")
    got = (await C.do(t, "get_health", label="test")).ret
    if got != want: fail(f"The most health this monster can have is 50. I called `set_health({v})`, and {why}, so health should be {want}. It's {got}.")
await try_set(20, 20, "20 is allowed")
await try_set(-1, 0, "-1 is below 0")
await try_set(51, 50, "51 is over the maximum")
await try_set(0, 0, "0 is allowed")
await try_set(50, 50, "50 is allowed")
await C.do(t, "take_damage", 8, label="test")
got = (await C.do(t, "get_health", label="test")).ret
if got != 42: fail(f"With 50 health, `take_damage(8)` should leave 42, but it left {got}.")
await C.do(t, "take_damage", 100, label="test")
got = (await C.do(t, "get_health", label="test")).ret
if got != 0: fail(f"I hit a monster with 42 health for 100. It should stop at 0, but it went to {got}. Use `set_health` inside `take_damage`, so the same rule protects it.")
if not C.calls("set_health", inside="take_damage"): fail("It works, but `take_damage` has its own copy of the rule. Call `self.set_health(...)` instead, so the rule lives in one place.")
'''}},
    "define": "Encapsulation is bundling attributes with the methods that use them, and keeping the attributes private so they can only be accessed or changed through those methods.",
    "ocr": "<p>The key phrase is that a private attribute can only be <strong>accessed or changed via a method</strong>. In 2023 there was one mark for naming encapsulation and one for saying that.</p><p>If you answer in Python, you must <strong>show</strong> that attributes are private: use <code>self.__health</code>, or add the comment <code># private</code>. A getter is a <strong>public function</strong> with <strong>no parameters</strong>, and it <strong>returns</strong> (never prints).</p>",
    "aqa": "<p>AQA has a third level, <strong>protected</strong>: the class <em>and its subclasses</em> can use it. Class diagrams show <code>+</code> public, <code>-</code> private and <code>#</code> protected. Python has no protected keyword, but one underscore, <code>_health</code>, is the usual signal.</p><p>Also know the design principle <strong>\"encapsulate what varies\"</strong>. The rest of the program shouldn't know how the data is stored, so you can change it without breaking anything else.</p>",
})

BASE = '''class Monster:
    def __init__(self, name, health, damage):
        self.__name = name
        self.__health = health
        self.__max_health = health
        self.__damage = damage

    def get_name(self):
        return self.__name

    def get_health(self):
        return self.__health

    def set_health(self, health):
        if health < 0:
            health = 0
        elif health > self.__max_health:
            health = self.__max_health
        self.__health = health

    def take_damage(self, amount):
        self.set_health(self.__health - amount)

    def attack(self):
        print(self.__name, "swings a club.")
        return self.__damage
'''

# ==================================================================== 8
TOPICS.append({
    "id": "inherit", "title": "Inheritance", "colour": "purple", "tag": "A dragon is a monster, with extras.",
    "plain": """<p>Dragons need everything a monster has, plus fire. You could copy and paste the whole class, but then every bug needs fixing twice.</p>
<p><strong>Inheritance</strong> lets a new class start with all the attributes and methods of an existing one, then add its own. The existing class is the <strong>parent</strong>. The new one is the <strong>child</strong>.</p>
<p>Use it when you can say \"is a\": a dragon <em>is a</em> monster. A room is <em>not</em> a monster, so <code>Room</code> shouldn't inherit from <code>Monster</code>.</p>
<p>If the child needs its own constructor, its first job is to run the parent's, using <code>super().__init__(...)</code>. <strong>super()</strong> means \"my parent's version\".</p>""",
    "also": "Parent = <strong>superclass</strong> = <strong>base class</strong>. Child = <strong>subclass</strong> = <strong>derived class</strong>. Exam papers mix all of these.",
    "diagram": {"classes": [{"name": "Monster", "attrs": ["name", "health"], "methods": ["describe()"]}, {"name": "Dragon", "parent": "Monster", "attrs": ["fire"], "methods": ["breathe_fire()"]}], "objs": [["ember", "Dragon", {"name": '"Ember"', "health": "120", "fire": "15"}]], "cap": "The arrow points from the child to its parent. Ember gets attributes from both."},
    "example": '''class Monster:
    def __init__(self, name, health):
        self.name = name
        self.health = health

    def describe(self):
        print(self.name, "has", self.health, "health")

class Dragon(Monster):
    def __init__(self, name, health, fire):
        super().__init__(name, health)
        self.fire = fire

    def breathe_fire(self):
        print(self.name, "breathes fire for", self.fire, "damage!")

ember = Dragon("Ember", 120, 15)
ember.describe()
ember.breathe_fire()''',
    "note": "Dragon has no describe method of its own, but ember.describe() still works. It came from Monster. (The attributes are public here to keep the example short.)",
    "change": ["Make a plain Monster and call <code>breathe_fire()</code> on it. Inheritance only goes one way.", "Delete the <code>super().__init__</code> line. Which attribute goes missing, and why?",
               "Add <code>print(isinstance(ember, Monster))</code>. Is a dragon a monster?"],
    "predict": {"q": "Ghost is empty, and Mist is made from it. What happens?", "code": '''class Monster:
    def __init__(self, name):
        self.name = name

    def greet(self):
        print("I am", self.name)

class Ghost(Monster):
    pass

mist = Ghost("Mist")
mist.greet()''', "o": ["An error: Ghost has no constructor", "It prints: I am Mist", "Nothing, because Ghost is empty"], "a": 1, "out": "I am Mist",
        "e": "Ghost inherits everything, including the constructor. You only write a new constructor when the child needs extra attributes."},
    "task": {"html": """<p>Write a class called <code>Dragon</code> that inherits from <code>Monster</code>.</p><ul><li>Its constructor takes <code>name</code>, <code>health</code>, <code>damage</code> and <code>fire</code>.</li><li>It passes the first three to the parent's constructor with <code>super()</code>.</li>
<li>It stores <code>fire</code> in a private attribute, with a getter called <code>get_fire</code>.</li></ul><p>Don't copy any code from Monster. (Monster has gained an <code>attack</code> method, ready for the next topic.)</p>""",
        "starter": BASE + '''
# Write the Dragon class here


ember = Dragon("Ember", 120, 10, 15)
ember.take_damage(30)
print(ember.get_name(), ember.get_health(), ember.get_fire())''',
        "hints": ["First line: <code>class Dragon(Monster):</code>. The constructor's brackets hold self and four more things.", "<code>super().__init__(name, health, damage)</code>, with no self in those brackets. Then <code>self.__fire = fire</code>."],
        "check": {"what": "When I ran your program", "win": "Dragon gets five working methods from Monster, and you didn't repeat a line of code.", "py": r'''
C.need_class("Dragon", parent="Monster")
d = await C.make("Dragon", "Test", 80, 10, 25)
if not C.uses_super("Dragon", "__init__"): fail("The dragon works, but its constructor doesn't call the parent's. Use `super().__init__(name, health, damage)`, so that Monster looks after its own attributes.")
for m, want in (("get_name", "Test"), ("get_health", 80)):
    got = (await C.do(d, m, label="test")).ret
    if got != want: fail(f"I made `Dragon(\"Test\", 80, 10, 25)`, but `{m}()` returned `{got!r}`. Check the order of the values you pass to `super().__init__`.")
dm = getattr(d, "_Monster__damage", None)
if dm != 10: fail(f"I made a dragon with 10 damage, but Monster's constructor was given `{dm!r}` for damage. Check the order: name, health, damage.")
if hasattr(d, "fire"): fail("`fire` can be reached from outside. Make it private: `self.__fire`.")
r = await C.do(d, "get_fire", label="test")
if r.ret != 25: fail(f"I made a dragon with 25 fire, but `get_fire()` returned `{r.ret!r}`. A getter should `return` the attribute.")
node = C.class_node("Dragon")
copied = [n.name for n in node.body if isinstance(n, ast.FunctionDef) and n.name in ("get_name", "get_health", "set_health", "take_damage")]
if copied: fail(f"`{copied[0]}` is written out again inside Dragon. It's inherited, so you can delete it.")
'''}},
    "define": "Inheritance is when a subclass takes on the attributes and methods of its parent class, and can add its own or override them.",
    "ocr": "<p>OCR pseudocode uses the word <code>inherits</code>, and <code>super.new</code> for the parent's constructor:</p><pre class=\"mini\">class Dragon inherits Monster\n  private fire\n  public procedure new(gName, gHealth, gDamage, gFire)\n    super.new(gName, gHealth, gDamage)\n    fire = gFire\n  endprocedure\nendclass</pre><p>To describe inheritance, say a class takes on the <strong>attributes</strong> and <strong>methods</strong> of a <strong>parent class</strong>, then that it can add or override.</p>",
    "aqa": "<p>You'll draw and read <strong>class diagrams</strong>, with single inheritance only. The arrow points at the parent.</p><p>Paper 1 regularly ends with a task to <strong>write a new subclass</strong> of a class in the Skeleton Program. Just creating a class that inherits from the right parent earns a mark, and reports say many students never try it. Also know the principle <strong>\"favour composition over inheritance\"</strong>.</p>",
})

DRAGON = '''
class Dragon(Monster):
    def __init__(self, name, health, damage, fire):
        super().__init__(name, health, damage)
        self.__fire = fire

    def get_fire(self):
        return self.__fire
'''

# ==================================================================== 9
TOPICS.append({
    "id": "override", "title": "Overriding", "colour": "blue", "tag": "Same method name, the child's own version.",
    "plain": """<p>Ember the dragon can attack, but she swings a club, because that's what she inherited from <code>Monster</code>. That won't do.</p>
<p><strong>Overriding</strong> means writing a method in the child class with the <em>same name</em> as one in the parent. For objects of the child class, the child's version is used instead. The parent isn't changed at all.</p>
<p>Often you want the parent's version <em>plus a bit more</em>. Then call it from inside your new one with <code>super().attack()</code>.</p>""",
    "also": "Not the same as <strong>overwriting</strong>, which is replacing a value. And not <strong>overloading</strong>, which is several versions of a method with different parameters.",
    "diagram": {"classes": [{"name": "Monster", "attrs": ["name"], "methods": ["attack()"]}, {"name": "Dragon", "parent": "Monster", "attrs": [], "methods": ["attack()  (overrides)"]}], "objs": [], "cap": "Python looks in Dragon first. It only looks in Monster if Dragon hasn't got one."},
    "example": '''class Monster:
    def __init__(self, name):
        self.name = name

    def attack(self):
        print(self.name, "swings a club.")

class Dragon(Monster):
    def attack(self):
        print(self.name, "breathes fire!")

grub = Monster("Grub")
ember = Dragon("Ember")
grub.attack()
ember.attack()''',
    "note": "Both lines call attack(). Grub uses Monster's version and Ember uses Dragon's.",
    "change": ["Add <code>super().attack()</code> as the first line of Dragon's <code>attack</code>. What happens?", "Rename Dragon's method to <code>attak</code>. There's no error, but she goes back to the club. Overriding only works if the name matches exactly."],
    "predict": {"q": "What does this print?", "code": '''class Monster:
    def attack(self):
        return 10

class Dragon(Monster):
    def attack(self):
        return super().attack() + 15

grub = Monster()
ember = Dragon()
print(grub.attack(), ember.attack())''', "o": ["10 15", "10 25", "25 25"], "a": 1,
        "e": "Dragon's attack asks the parent's version for its answer (10), then adds 15. Monster's own attack still gives 10."},
    "task": {"html": """<p>Override two methods:</p><ol><li>In <code>Dragon</code>, override <code>attack</code>. It should print <code>Ember breathes fire!</code> (with this dragon's own name) and return its normal damage plus its fire. Use <code>super().attack()</code> to get the normal damage.</li>
<li>Write a new class <code>Ghost</code> that inherits from <code>Monster</code>. It's see-through, so override <code>take_damage</code> to take only <strong>half</strong> the damage, rounded down with <code>//</code>. It doesn't need a constructor.</li></ol>""",
        "starter": BASE + DRAGON + '''
    # Override attack here

# Write the Ghost class here


ember = Dragon("Ember", 120, 10, 15)
print("Damage done:", ember.attack())
mist = Ghost("Mist", 40, 6)
mist.take_damage(20)
print("Mist has", mist.get_health())''',
        "hints": ["Health is private to Monster, so Ghost can't change <code>self.__health</code>. Let the parent do the work: <code>super().take_damage(...)</code>.", "Dragon: <code>return super().attack() + self.__fire</code>. Ghost: <code>super().take_damage(amount // 2)</code>."],
        "check": {"what": "When I ran your program", "win": "Three kinds of monster, and each one only spells out what makes it different.", "py": r'''
C.need_class("Dragon", parent="Monster")
if C.method_node("Dragon", "attack") is None: fail("Dragon still uses Monster's `attack`. Write a method with exactly the same name, `attack`, indented inside `Dragon`.")
d = await C.make("Dragon", "Zog", 100, 10, 25)
r = await C.do(d, "attack", label="zog")
if r.ret is None: fail("Dragon's `attack()` didn't give anything back. Finish it with a `return`.")
if r.ret == 25: fail("I made a dragon with 10 damage and 25 fire. `attack()` returned 25, which is only the fire. Add the normal damage from `super().attack()`.")
if r.ret != 35: fail(f"I made a dragon with 10 damage and 25 fire. `attack()` should return 35, but it returned `{r.ret!r}`.")
if not has(r.out, "Zog breathes fire"): fail("When my dragon Zog attacked, I expected to see `Zog breathes fire!` Use the dragon's own name, from `self.get_name()`.")
m = await C.make("Monster", "Plain", 30, 10)
r = await C.do(m, "attack", label="plain")
if r.ret != 10 or has(r.out, "fire"): fail("An ordinary Monster's `attack()` has changed. Leave Monster alone: the new version belongs in Dragon.")
C.need_class("Ghost", parent="Monster")
if C.method_node("Ghost", "take_damage") is None: fail("Ghost still uses Monster's `take_damage`. Write its own version, with exactly the same name.")
g = await C.make("Ghost", "Boo", 40, 6)
await C.do(g, "take_damage", 20, label="boo")
got = (await C.do(g, "get_health", label="boo")).ret
if got == 20: fail("I hit a ghost for 20 and it lost all 20. It should only lose half.")
if got != 30: fail(f"I hit a ghost with 40 health for 20. It should lose half, leaving 30, but it has {got}.")
await C.do(g, "take_damage", 15, label="boo")
got = (await C.do(g, "get_health", label="boo")).ret
if got != 23: fail(f"I hit a ghost with 30 health for 15. Half of 15, rounded down with `//`, is 7, so 23 should be left. It has {got}.")
await C.do(m, "take_damage", 20, label="plain")
if (await C.do(m, "get_health", label="plain")).ret != 10: fail("An ordinary Monster should still take full damage. The halving belongs only in Ghost.")
'''}},
    "define": "Overriding is when a subclass provides its own implementation of a method it inherits from its parent class.",
    "ocr": "<p>The word isn't in OCR's specification, but the idea is. OCR's own sample mark scheme gives credit for saying that an inheriting class <strong>may override</strong> methods. Use it as an extra point when you describe inheritance.</p>",
    "aqa": "<p><strong>Named in the specification.</strong> Always mention <strong>inheritance</strong> in your definition: examiners say answers without that link miss the mark. The \"write a subclass\" task on Paper 1 usually includes overriding a method.</p>",
})

FULL_KIDS = DRAGON + '''
    def attack(self):
        print(self.get_name(), "breathes fire!")
        return super().attack() + self.__fire

class Ghost(Monster):
    def take_damage(self, amount):
        super().take_damage(amount // 2)
'''

# ==================================================================== 10
TOPICS.append({
    "id": "poly", "title": "Polymorphism", "colour": "green", "tag": "One call, many behaviours.",
    "plain": """<p>\"Poly\" means many and \"morph\" means form. <strong>Polymorphism</strong> is when the <em>same method call</em> does different things depending on which class the object belongs to.</p>
<p>You tell every monster in the room to <code>attack()</code>. The dragon breathes fire and the rest swing clubs. Your loop doesn't check who's who. It gives the same order, and each object does it in its own way.</p>
<p>That's the payoff for everything so far. Invent a new monster next year, and this loop will still work without changing a line.</p>""",
    "also": "Overriding is what you <em>write</em> in the child class. Polymorphism is what you <em>get</em> when you call the method. They're partners, not the same thing.",
    "diagram": {"classes": [{"name": "Monster", "attrs": [], "methods": ["attack()"]}, {"name": "Dragon", "parent": "Monster", "attrs": [], "methods": ["attack()"]}, {"name": "Ghost", "parent": "Monster", "attrs": [], "methods": ["attack()"]}], "objs": [], "cap": "One order, attack(). Three different results."},
    "example": '''class Monster:
    def attack(self):
        print("swings a club")

class Dragon(Monster):
    def attack(self):
        print("breathes fire")

class Ghost(Monster):
    def attack(self):
        print("wails horribly")

room = [Monster(), Dragon(), Ghost()]
for monster in room:
    monster.attack()''',
    "note": "The loop has one line in it, and no if statements. Each object already knows which version of attack is its own.",
    "change": ["Add a <code>Slime</code> class with its own <code>attack</code>, and put one in the list. Did the loop need to change?", "Give Slime no <code>attack</code> at all, just <code>pass</code>. What does it do now?"],
    "predict": {"q": "What does this print?", "code": '''class Monster:
    def speed(self):
        return 1

class Dragon(Monster):
    def speed(self):
        return 5

class Troll(Monster):
    pass

total = 0
for m in [Monster(), Dragon(), Troll()]:
    total = total + m.speed()
print(total)''', "o": ["3", "6", "7"], "a": 2,
        "e": "1 from Monster, 5 from Dragon, and 1 from Troll. Troll didn't override speed, so it uses the version it inherited. 1 + 5 + 1 = 7."},
    "task": {"html": """<p>Time to fill in <code>Room</code>, which has been empty since topic 1.</p><ul><li>The constructor takes a <code>name</code> and starts with an empty private list, <code>__monsters</code>.</li><li><code>add_monster(self, monster)</code> puts a monster in the list.</li>
<li><code>total_attack(self)</code> calls <code>attack()</code> on every monster in the room and returns the total damage.</li></ul><p>Don't check what kind of monster it is. My test adds a monster you've never seen.</p>""",
        "starter": BASE + FULL_KIDS + '''
# Write the Room class here


lair = Room("Dragon's Lair")
lair.add_monster(Monster("Grub", 30, 5))
lair.add_monster(Dragon("Ember", 120, 10, 15))
lair.add_monster(Ghost("Mist", 40, 6))
print("Total damage:", lair.total_attack())''',
        "hints": ["The constructor needs <code>self.__name = name</code> and <code>self.__monsters = []</code>.", "<code>total_attack</code> is a running total: start at 0, loop through <code>self.__monsters</code>, add <code>monster.attack()</code> each time, and return the total after the loop."],
        "check": {"what": "When I ran your program", "win": "It even worked on the monster I made up. That's polymorphism.", "py": r'''
C.need_class("Room")
r1, r2 = await C.make("Room", "Hall"), await C.make("Room", "Cellar")
r = await C.do(r1, "total_attack", label="hall")
if r.ret: fail(f"I made a brand new room with no monsters in it, but `total_attack()` returned `{r.ret!r}`. It looks as if every room is sharing one list. Make the list inside the constructor, `self.__monsters = []`, so each room gets its own.")
if r.ret != 0: fail(f"With no monsters in the room, `total_attack()` should return 0, but it returned `{r.ret!r}`.")
M, D, G = C.need_class("Monster"), C.need_class("Dragon"), C.need_class("Ghost")
await C.do(r1, "add_monster", M("A", 30, 5), label="hall")
r = await C.do(r1, "total_attack", label="hall")
if r.ret != 5: fail(f"I put one monster with 5 damage in the room. `total_attack()` should return 5, but it returned `{r.ret!r}`.")
await C.do(r1, "add_monster", D("B", 100, 10, 15), label="hall")
await C.do(r1, "add_monster", G("C", 40, 6), label="hall")
r = await C.do(r1, "total_attack", label="hall")
if r.ret == 5: fail("With three monsters in the room, `total_attack()` only counted the first. Is the `return` inside the loop? Move it back out, so that it runs after the loop.")
if r.ret != 36: fail(f"I put in a Monster (5 damage), a Dragon (10 damage and 15 fire) and a Ghost (6 damage). The total should be 36, but `total_attack()` returned `{r.ret!r}`.")
if not has(r.out, "breathes fire"): fail("The dragon didn't breathe fire. Call `attack()` on each monster, rather than adding up numbers yourself.")
r = await C.do(r2, "total_attack", label="cellar")
if r.ret != 0: fail("I made two rooms and only put monsters in the first, but they turned up in the second as well. Make the list inside the constructor, `self.__monsters = []`, so each room gets its own.")
class Slime(M):
    def attack(self):
        return 1
await C.do(r2, "add_monster", Slime("S", 5, 99), label="cellar")
r = await C.do(r2, "total_attack", label="cellar")
if r.ret != 1: fail(f"I invented a new monster, Slime, whose `attack()` returns 1. `total_attack()` gave `{r.ret!r}`. Don't check the type of monster: just call `attack()` and trust the object.")
node = C.class_node("Room")
if any(isinstance(n, ast.Name) and n.id in ("isinstance", "type") for n in ast.walk(node)): fail("The answer is right, but Room is checking what type each monster is. With polymorphism you don't need to: call `attack()` on every one.")
if any(not k.startswith("_") for k in vars(r1) if isinstance(vars(r1)[k], list)): fail("It all works. One last thing: make the list private, `self.__monsters`.")
'''}},
    "define": "Polymorphism is when the same method call behaves differently depending on the class of the object it is called on.",
    "ocr": "<p>Named in the specification. When you explain it, bring in an example from the question: \"<code>attack()</code> can be called on any Monster, but a Dragon uses its own version.\" Don't reach for it when the answer is encapsulation. Examiners have reported students doing exactly that.</p>",
    "aqa": "<p>Named in the specification. A mark-worthy version: a method is <strong>shared up and down the inheritance hierarchy</strong>, with <strong>each class implementing it differently</strong>.</p><p>Your Room is also an example of <strong>aggregation</strong>, which only AQA asks about. A room <em>has</em> monsters. See <a href=\"#boards\">OCR and AQA</a>.</p>",
})

# ==================================================================== the finished program
FULL = BASE + FULL_KIDS + '''
class Room:
    def __init__(self, name):
        self.__name = name
        self.__monsters = []

    def add_monster(self, monster):
        self.__monsters.append(monster)

    def total_attack(self):
        total = 0
        for monster in self.__monsters:
            total = total + monster.attack()
        return total

lair = Room("Dragon's Lair")
lair.add_monster(Monster("Grub", 30, 5))
lair.add_monster(Dragon("Ember", 120, 10, 15))
lair.add_monster(Ghost("Mist", 40, 6))
print("Total damage:", lair.total_attack())
'''

# Spot the term: (code or description from the finished program, answer)
TERMS = ["Class", "Object", "Instantiation", "Attribute", "Method", "Constructor", "Encapsulation", "Inheritance", "Overriding", "Polymorphism"]
SPOT = [
    ("def __init__(self, name):", "in Room", "Constructor", "__init__ runs by itself when a Room is made."),
    ("self.__monsters", "in Room", "Attribute", "It's a variable that belongs to the object. It happens to be private and to hold a list."),
    ('Dragon("Ember", 120, 10, 15)', "in the main program", "Instantiation", "Class name plus brackets: this expression builds a new Dragon."),
    ("total = total + monster.attack()", "in total_attack", "Polymorphism", "One call, and the version that runs depends on the object. The loop never asks what kind of monster it is."),
    ("class Room:", "", "Class", "The blueprint for every room."),
    ("def add_monster(self, monster):", "in Room", "Method", "Something a Room can do."),
    ("class Ghost(Monster):", "", "Inheritance", "The brackets name the parent class."),
    ("def take_damage(self, amount):", "in Ghost", "Overriding", "Monster already has a take_damage. Ghost replaces it with its own."),
    ("lair", "in the main program", "Object", "lair points at one actual Room."),
    ("private __health, changed only by set_health()", "in Monster", "Encapsulation", "The data is private, and a method controls access to it."),
]
