"""Exam-style questions, OCR/AQA comparison and glossary for The Monster Workshop.
The questions are original (a boat hire company), not taken from any paper. Mark points follow the style of the published
OCR H446 and AQA 7517 mark schemes. Model answers and typical mistakes for the coded ones are in solutions_oop.py."""

BOAT_PSEUDO = '''class Boat
    private name
    private seats
    private onHire

    public procedure new(givenName, givenSeats)
        name = givenName
        seats = givenSeats
        onHire = false
    endprocedure

    public function getSeats()
        return seats
    endfunction

    public procedure hireOut()
        onHire = true
    endprocedure
endclass'''

BOAT_PY = '''class Boat:
    def __init__(self, givenName, givenSeats):
        self.__name = givenName
        self.__seats = givenSeats
        self.__onHire = False

    def getName(self):
        return self.__name

    def getSeats(self):
        return self.__seats

# Write the MotorBoat class here


kite = MotorBoat("Kite", 4, 90)
print(kite.getName(), "seats", kite.getSeats())'''

TRACE = '''class Boat:
    def cost(self, hours):
        return hours * 10

class MotorBoat(Boat):
    def cost(self, hours):
        return super().cost(hours) + 15

class RowingBoat(Boat):
    pass

for boat in [Boat(), MotorBoat(), RowingBoat()]:
    print(boat.cost(2))'''

SKELETON = '''class Boat:
    def __init__(self, Name, Seats):
        self._Name = Name
        self._Seats = Seats

    def GetName(self):
        return self._Name

    def CalculateCost(self, Hours):
        return Hours * 5 * self._Seats

def AddBoats():
    Boats = []
    Boats.append(Boat("Heron", 4))
    return Boats

for B in AddBoats():
    print(B.GetName(), "costs", B.CalculateCost(2))'''

PRIV = r'''
def attr(obj, cls, name):
    """The value of an attribute, private or public. Fails if it isn't there."""
    d = vars(obj)
    for k in (f"_{cls}__{name}", "_" + name, name):
        if k in d: return d[k]
    fail(f"I can't find an attribute called `{name}`. Set `self.__{name}` in the constructor.")
def check_private(obj, cls, names):
    noted = any("private" in c.lower() for c in C.comments())
    for n in names:
        if f"_{cls}__{n}" not in vars(obj) and not noted:
            fail(f"`{n}` isn't marked as private. In Python you have to show it: use `self.__{n}`, or add the comment `# private`.")
'''

QUESTIONS = [
    {"id": "q1", "boards": ["OCR", "AQA"], "marks": 2, "q": "<p>Describe what is meant by a <strong>class</strong> in object-oriented programming.</p>",
     "ms": ["It is a template/blueprint...", "...that defines attributes and methods", "...from which objects are made (instantiated)"],
     "tip": "Three ways to score, and you need two. \"A blueprint\" on its own gets one."},
    {"id": "q2", "boards": ["OCR"], "marks": 5, "q": "<p>A boat hire company stores its boats as objects. Part of the design is shown.</p>", "code": BOAT_PSEUDO,
     "after": "<ol type=\"a\"><li>Identify <strong>one</strong> attribute of the class. [1]</li><li>Identify <strong>one</strong> method that is not the constructor. [1]</li><li>Write a line of code to instantiate a Boat with the name \"Heron\" and 6 seats, and store it in <code>boat1</code>. [3]</li></ol>",
     "ms": ["(a) name / seats / onHire", "(b) getSeats / hireOut", "(c) A new instance of Boat...", "...with \"Heron\" and 6 passed in that order, \"Heron\" as a string and 6 as a number", "...assigned to boat1"],
     "model": 'boat1 = new Boat("Heron", 6)', "tip": "In Python: boat1 = Boat(\"Heron\", 6). Don't pass in onHire. The constructor always starts it at false."},
    {"id": "q3", "boards": ["OCR"], "marks": 5, "q": "<p>The company also has lockers. Each Locker has three private attributes: <code>number</code>, <code>code</code> and <code>inUse</code>.</p><p>The number and code are passed to the constructor, in that order. <code>inUse</code> always starts as False.</p><p>Write the class definition, including the constructor.</p>",
     "starter": "# Write the Locker class in Python\n",
     "check": {"win": "That would score all 5. Compare it with the pseudocode version in the mark scheme.", "py": PRIV + r'''
C.need_class("Locker")
init = C.method_node("Locker", "__init__")
if init is None: fail("I can't find a constructor. In Python it's `def __init__(self, ...):`, indented inside the class.")
n = len(init.args.args) - 1
if n == 3: fail("Your constructor takes 3 values. `inUse` always starts as False, so it shouldn't be a parameter: just set it inside.")
if n != 2: fail(f"The constructor should take 2 values, number and code, but yours takes {n} (not counting self).")
k = await C.make("Locker", 12, "4821")
for a, want in (("number", 12), ("code", "4821"), ("inUse", False)):
    got = attr(k, "Locker", a)
    if got is not want and got != want: fail(f"I made `Locker(12, \"4821\")`. Its `{a}` should be `{want!r}`, but it's `{got!r}`.")
check_private(k, "Locker", ["number", "code", "inUse"])
'''},
     "ms": ["Class Locker declared", "number, code and inUse identified as private", "Constructor with only two parameters", "number and code set from the parameters", "inUse set to false, not passed in"],
     "model": '''class Locker
    private number
    private code
    private inUse

    public procedure new(givenNumber, givenCode)
        number = givenNumber
        code = givenCode
        inUse = false
    endprocedure
endclass''', "tip": "OCR accepts pseudocode or a real language. Make the parameter names different from the attribute names, so it's clear which is which."},
    {"id": "q4", "boards": ["OCR"], "marks": 2, "q": "<p>Write a <code>get</code> method for the Locker's <code>number</code> attribute. Use pseudocode or program code.</p>",
     "ms": ["A public function/method called getNumber with no parameters (self is fine in Python)", "Returns the number attribute"],
     "model": "public function getNumber()\n    return number\nendfunction", "tip": "It returns a value, so it's a function, not a procedure. Printing instead of returning loses the second mark."},
    {"id": "q5", "boards": ["OCR", "AQA"], "marks": 3, "q": "<p>The Locker's <code>code</code> attribute is private, and can only be changed by calling <code>setCode()</code>.</p><p>Name the object-oriented technique being used, and explain why it is useful here.</p>",
     "ms": ["Encapsulation", "The attribute can only be accessed/changed through a method of the class", "So the new code can be checked first (e.g. it must be 4 digits) // it can't be changed by accident from elsewhere in the program"],
     "tip": "Marks for \"explain why\" need the context. Say something about locker codes, not just about data in general."},
    {"id": "q6", "boards": ["OCR"], "marks": 6, "q": "<p>A MotorBoat is a Boat with one extra private attribute, <code>power</code>. Its constructor takes the name, the number of seats and the power, in that order.</p><p>Write the MotorBoat class. The Boat class is given.</p>",
     "starter": BOAT_PY,
     "check": {"win": "That would score all 6.", "py": PRIV + r'''
C.need_class("MotorBoat", parent="Boat")
init = C.method_node("MotorBoat", "__init__")
if init is None: fail("MotorBoat needs its own constructor, because it has an extra attribute to set.")
if len(init.args.args) != 4: fail(f"The constructor should take 3 values: name, seats and power. Yours takes {len(init.args.args) - 1} (not counting self).")
if not C.uses_super("MotorBoat", "__init__"): fail("Call the parent's constructor with `super().__init__(...)`. There's a mark just for that.")
b = await C.make("MotorBoat", "Otter", 7, 60)
for m, want in (("getName", "Otter"), ("getSeats", 7)):
    got = (await C.do(b, m, label="otter")).ret
    if got != want: fail(f"I made `MotorBoat(\"Otter\", 7, 60)`, but `{m}()` returned `{got!r}`. Check the order of the values passed to `super().__init__`.")
got = attr(b, "MotorBoat", "power")
if got != 60: fail(f"I made a boat with 60 power, but `power` is `{got!r}`.")
check_private(b, "MotorBoat", ["power"])
'''},
     "ms": ["Class MotorBoat declared, inheriting from Boat", "power declared as private", "Constructor defined...", "...with all three parameters", "Calls the parent's constructor with name and seats", "Sets power from the parameter"],
     "model": '''class MotorBoat inherits Boat
    private power

    public procedure new(givenName, givenSeats, givenPower)
        super.new(givenName, givenSeats)
        power = givenPower
    endprocedure
endclass''', "tip": "In OCR pseudocode there are no brackets after super. In Python there are: super().__init__(...)"},
    {"id": "q7", "boards": ["AQA"], "marks": 3, "q": "<ol type=\"a\"><li>What is meant by <strong>overriding</strong>? [1]</li><li>Explain the difference between a <strong>private</strong> attribute and a <strong>protected</strong> attribute. [2]</li></ol>",
     "ms": ["(a) A subclass has a different implementation of a method that it inherits from its base class", "(b) A private attribute can only be accessed within the class it is in", "(b) A protected attribute can also be accessed by classes that inherit from that class"],
     "tip": "For (a), the link to inheritance is what earns the mark. For (b), describe both, since describing only one doesn't explain a difference."},
    {"id": "q8", "boards": ["AQA"], "marks": 4, "figure": "uml", "q": "<p>The class diagram shows part of the company's system.</p>",
     "after": "<ol type=\"a\"><li>State the relationship between <strong>Marina</strong> and <strong>Boat</strong>. [1]</li><li>What does the <code>#</code> in front of <code>Seats</code> show? [1]</li><li>The company also has a Quote class. Each Quote creates its own QuoteLine objects, which are deleted with it. Explain why this is composition, but the relationship between Marina and Boat is not. [2]</li></ol>",
     "ms": ["(a) Aggregation", "(b) Seats is protected / can be accessed by Boat and by its subclasses", "(c) Composition: the QuoteLines only exist as part of the Quote, so they are destroyed when it is", "(c) A Boat still exists if the Marina object is destroyed"],
     "tip": "White diamond: aggregation. Black diamond: composition. The diamond sits next to the class that does the containing."},
    {"id": "q9", "boards": ["OCR", "AQA"], "marks": 5, "q": "<p>Look at this program.</p>", "code": TRACE,
     "after": "<ol type=\"a\"><li>State what the program outputs. [3]</li><li>Explain how the program demonstrates <strong>polymorphism</strong>. [2]</li></ol>",
     "ms": ["(a) 20", "(a) 35", "(a) 20", "(b) The same method call, boat.cost(2), is used for objects of different classes", "(b) MotorBoat has its own version of cost, so it behaves differently / the version used depends on the object's class"],
     "tip": "RowingBoat is the one to watch. It doesn't override cost, so it uses the inherited version."},
    {"id": "q10", "boards": ["AQA"], "marks": 6, "q": "<p>This is written like a Paper 1 Skeleton Program question. The code below is given. Change it as follows:</p><ul><li>Create a new class called <code>HouseBoat</code> that inherits from <code>Boat</code>. Its constructor takes a name, a number of seats and a number of cabins.</li><li>A houseboat costs the usual amount for a boat <strong>plus 20 for each cabin</strong>. Override <code>CalculateCost</code>.</li><li>Change <code>AddBoats</code> so that it also adds a houseboat called \"Kingfisher\" with 8 seats and 3 cabins.</li></ul>",
     "starter": SKELETON,
     "check": {"win": "Full marks. Kingfisher costs 140 for two hours.", "py": r'''
C.need_class("HouseBoat", parent="Boat")
b = await C.make("HouseBoat", "Test", 4, 2)
if (await C.do(b, "GetName", label="test")).ret != "Test": fail("`GetName()` gives the wrong name for a HouseBoat. Pass the name and seats to `super().__init__`, in that order.")
if C.method_node("HouseBoat", "CalculateCost") is None: fail("HouseBoat still uses Boat's `CalculateCost`. Write its own version, with exactly the same name.")
for h, want in ((1, 60), (3, 100)):
    got = (await C.do(b, "CalculateCost", h, label="test")).ret
    if got != want: fail(f"I made a houseboat with 4 seats and 2 cabins. For {h} hour{'s' * (h > 1)} it should cost {h} x 5 x 4, plus 2 x 20, which is {want}. `CalculateCost({h})` returned `{got!r}`.")
if (await C.do(await C.make("Boat", "Plain", 4), "CalculateCost", 1, label="plain")).ret != 20: fail("The cost of an ordinary Boat has changed. Leave the Boat class as it was.")
boats = (await C.call("AddBoats")).ret
if not isinstance(boats, list) or not boats: fail("`AddBoats` should still return the list of boats.")
hb = [x for x in boats if isinstance(x, ns["HouseBoat"])]
if not hb: fail("HouseBoat works, but `AddBoats` doesn't add one yet. Append Kingfisher to the list. It's an easy mark to miss.")
if len(boats) != 2: fail(f"`AddBoats` should return 2 boats, Heron and Kingfisher, but it returns {len(boats)}.")
if hb[0].GetName() != "Kingfisher" or hb[0].CalculateCost(2) != 140: fail("The new houseboat should be called Kingfisher, with 8 seats and 3 cabins. Check the values and their order.")
'''},
     "ms": ["New class called HouseBoat that inherits from Boat", "Constructor calls the base class constructor with name and seats", "Constructor stores the number of cabins", "CalculateCost overrides the base class method", "Returns the usual cost plus 20 for each cabin", "AddBoats creates the HouseBoat with the right values and adds it to the list"],
     "tip": "In the real exam you'd also screenshot your test. Reports say that many students leave this kind of question blank, but the first mark is only for <code>class HouseBoat(Boat):</code>."},
    {"id": "q11", "boards": ["OCR"], "marks": 9, "levels": True, "q": "<p>The company is deciding whether to write its new booking system using a procedural or an object-oriented approach.</p><p>Discuss the two approaches and recommend one for this system.</p>",
     "ms": ["<strong>Knowledge:</strong> procedural code is a sequence of instructions split into subroutines, with data passed between them. OOP groups data and methods into objects made from classes.",
            "<strong>Application:</strong> boats, lockers, customers and bookings are natural classes. MotorBoat and HouseBoat can inherit from Boat. Private attributes stop a booking being changed by accident.",
            "<strong>Evaluation:</strong> OOP code is easier to reuse, extend and share across a team, but takes more planning and can be overkill for something small. Procedural is quicker to write and simpler to follow for a short program.",
            "<strong>Conclusion:</strong> a justified recommendation that follows from the points above."],
     "bands": ["7 to 9: thorough knowledge, applied to the boat company throughout, both sides weighed up, with a justified conclusion", "4 to 6: reasonable knowledge, some application, and some evaluation", "1 to 3: basic points, mostly generic, little or no evaluation"],
     "tip": "Name an actual class from the scenario in every paragraph. That's what moves an answer up from generic."},
]

EXTRA_CODE = '''from abc import ABC, abstractmethod

class Monster(ABC):
    def __init__(self, name):
        self._name = name          # one underscore: treat as protected

    @abstractmethod
    def attack(self):              # abstract: no code here, children must write it
        pass

    def greet(self):               # virtual: children may override it, or not
        print("I am", self._name)

    @staticmethod
    def rules():                   # static: belongs to the class, so no self
        print("Monsters may not leave the dungeon.")

class Slime(Monster):
    def attack(self):
        print(self._name, "splats.")

Monster.rules()
gloop = Slime("Gloop")
gloop.greet()
gloop.attack()
# Monster("Nobody")'''

# (idea, OCR, AQA)
COMPARE = [
    ("How it's examined", "Two written papers. You write code by hand, in OCR-style pseudocode or a real language. OOP can come up in both, and recent Paper 2s build Section B around an OOP scenario.", "Paper 1, on screen, in the language your school chose. Short theory questions, then you change a Skeleton Program that is itself object-oriented."),
    ("Terms named in the specification", "Classes, objects, methods, attributes, inheritance, encapsulation, polymorphism.", "Class, object, instantiation, encapsulation, inheritance, aggregation, composition, polymorphism, overriding."),
    ("Data in an object", "Attribute", "Property/attribute"),
    ("Making an object", "<code>grub = new Monster(\"Grub\", 30)</code>", "<code>grub = Monster(\"Grub\", 30)</code> in Python. AQA adds that a <strong>reference</strong> to the object is stored in the variable."),
    ("Constructor", "A procedure called <code>new</code>", "<code>__init__</code> in Python. May be implicit or explicit."),
    ("Parent's constructor", "<code>super.new(...)</code>", "<code>super().__init__(...)</code> in Python"),
    ("Access levels", "public and private. If it isn't stated, assume public.", "public <code>+</code>, private <code>-</code> and protected <code>#</code>"),
    ("Encapsulation", "Focus on private attributes reached only through get and set methods.", "Also the idea that the rest of the program doesn't know how the data is stored."),
    ("Overriding", "Not named, but earns credit when you describe inheritance.", "Named, and asked for directly."),
    ("Class diagrams", "Not in the specification. A question may still show a class's attributes and methods in a table or box.", "You must be able to draw and interpret them."),
    ("Static methods", "The specification says you aren't expected to know them.", "Expected, along with abstract and virtual methods."),
    ("Design principles", "Not listed.", "Encapsulate what varies. Favour composition over inheritance. Program to interfaces, not implementation (you won't have to code an interface)."),
]

AQA_ONLY = [
    ("Protected", "Can be used inside the class and inside its subclasses, but nowhere else. Shown as <code>#</code>."),
    ("Aggregation", "One object <em>has</em> others, but they can exist without it. Your Room has monsters. Knock the room down and the monsters carry on. White diamond."),
    ("Composition", "One object is <em>made of</em> others, and they're destroyed with it. A Room that builds its own Door objects would be composition. Black diamond."),
    ("Abstract method", "Declared in the parent with no code. Every (non-abstract) subclass <strong>must</strong> override it."),
    ("Virtual method", "Has code in the parent, and a subclass <strong>may</strong> override it. In Python, every ordinary method already works like this."),
    ("Static method", "Belongs to the class, not to an object, so you can call it without making one. It has no <code>self</code>."),
]

SLIPS = [
    ("Constructor parameters", "Passing in values that always start the same. Set them inside instead.", "OCR 2024"),
    ("Getters", "Giving the getter a parameter, printing instead of returning, or making it private.", "OCR 2023 and 2024"),
    ("Python and private", "Writing <code>self.level</code> without showing that it's private. Use <code>self.__level</code> or a comment.", "OCR 2023"),
    ("Encapsulation", "Naming polymorphism by mistake, or not saying that access is controlled by a method.", "OCR 2023"),
    ("Instantiation", "Not being able to write one line that makes the object, or passing <code>\"25\"</code> when it should be <code>25</code>.", "OCR 2024 and 2025"),
    ("Overriding", "Leaving out the link to inheritance.", "AQA 2022"),
    ("Protected", "Describing private instead.", "AQA 2022"),
    ("Virtual and abstract", "Getting them the wrong way round. Abstract <em>must</em> be overridden. Virtual <em>can</em> be.", "AQA 2023"),
    ("The \"write a subclass\" task", "Leaving it blank, or inheriting from the wrong parent class.", "AQA 2022, 2023 and 2024"),
]

# (term, meaning, Python, OCR pseudocode)
GLOSSARY = [
    ("Class", "A template that defines the attributes and methods its objects will have.", "class Monster:", "class Monster ... endclass"),
    ("Object", "An instance of a class, with its own attribute values.", "grub", "grub"),
    ("Instantiation", "Creating an object from a class.", 'grub = Monster("Grub", 30)', 'grub = new Monster("Grub", 30)'),
    ("Attribute", "A variable that belongs to an object. AQA: property/attribute.", "self.health", "private health"),
    ("Method", "A subroutine that belongs to a class.", "def attack(self):", "public procedure attack()"),
    ("Constructor", "A method that runs automatically when an object is made and sets its starting attributes.", "def __init__(self, name):", "public procedure new(gName)"),
    ("self", "The object a method was called on.", "self.name = name", "not used"),
    ("Encapsulation", "Bundling data with its methods, and keeping it private so it's only accessed or changed through them.", "self.__health", "private health"),
    ("Getter", "A public method that returns a private attribute.", "def get_health(self):", "public function getHealth()"),
    ("Setter", "A public method that changes a private attribute, often checking the value first.", "def set_health(self, h):", "public procedure setHealth(h)"),
    ("Inheritance", "A subclass takes on the attributes and methods of its parent, and can add or override.", "class Dragon(Monster):", "class Dragon inherits Monster"),
    ("Superclass", "The class being inherited from. Also parent or base class.", "super().__init__(name)", "super.new(gName)"),
    ("Subclass", "The class that inherits. Also child or derived class.", "Dragon", "Dragon"),
    ("Overriding", "A subclass provides its own version of a method it inherits.", "same method name in Dragon", "same method name in Dragon"),
    ("Polymorphism", "The same method call behaves differently depending on the object's class.", "for m in room: m.attack()", "m.attack()"),
]
GLOSSARY_AQA = [
    ("Protected (#)", "Usable in the class and its subclasses only."), ("Aggregation", "Has-a: the parts can exist alone. White diamond."), ("Composition", "Made-of: the parts are destroyed with the whole. Black diamond."),
    ("Abstract method", "No code in the parent. Must be overridden."), ("Virtual method", "Has code in the parent. May be overridden."), ("Static method", "Belongs to the class. Needs no object."),
]
