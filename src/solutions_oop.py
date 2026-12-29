"""Model answers (must pass) and typical mistakes (must fail, with the stated words in the message) for The Monster Workshop.
ANSWER[id] is the worked answer shown on the page after both hints."""
from oop_content import BASE, DRAGON, FULL, FULL_KIDS, TOPICS
from oop_exam import BOAT_PY, SKELETON, QUESTIONS

ST = {t["id"]: t["task"]["starter"] for t in TOPICS}


def sub(text, *pairs):
    for a, b in pairs:
        assert text.count(a) >= 1, a
        text = text.replace(a, b, 1)
    return text


ANSWER = {
    "class": "class Monster:\n    pass\n\nclass Room:\n    pass",
    "object": sub(ST["object"], ("fang = grub", "fang = Monster()")),
    "inst": sub(ST["inst"], ("# boss, lair and pack\n", "boss = Monster()\nlair = Room()\n\npack = []\nfor i in range(5):\n    pack.append(Monster())")),
    "attr": sub(ST["attr"], ("# Give Fang a name and health\n", 'fang.name = "Fang"\nfang.health = 45\n'), ("# Take 12 off Grub's health\n", "grub.health = grub.health - 12\n")),
    "method": sub(ST["method"], ("    # Write take_damage here\n", "    def take_damage(self, amount):\n        self.health = self.health - amount\n")),
    "init": sub(ST["init"], ("name, health):\n        self.name = name\n        self.health = health\n", "name, health, damage):\n        self.name = name\n        self.health = health\n        self.damage = damage\n        self.max_health = health\n"),
                ('("Grub", 30)', '("Grub", 30, 5)'), ('("Fang", 45)', '("Fang", 45, 8)')),
    "encap": sub(ST["encap"], ("self.health = health\n        self.max_health = health\n        self.damage = damage", "self.__health = health\n        self.__max_health = health\n        self.__damage = damage"),
                 ("    # get_health and set_health go here\n", "    def get_health(self):\n        return self.__health\n\n    def set_health(self, health):\n        if health < 0:\n            health = 0\n        elif health > self.__max_health:\n            health = self.__max_health\n        self.__health = health\n"),
                 ("        self.health = self.health - amount", "        self.set_health(self.__health - amount)")),
    "inherit": sub(ST["inherit"], ("\n# Write the Dragon class here\n\n", DRAGON)),
    "override": sub(ST["override"], (DRAGON + "\n    # Override attack here\n\n# Write the Ghost class here\n\n", FULL_KIDS)),
    "poly": FULL.rstrip("\n"),
}

LOCKER = '''class Locker:
    def __init__(self, givenNumber, givenCode):
        self.__number = givenNumber
        self.__code = givenCode
        self.__inUse = False'''
MOTOR = '''class MotorBoat(Boat):
    def __init__(self, givenName, givenSeats, givenPower):
        super().__init__(givenName, givenSeats)
        self.__power = givenPower'''
HOUSE = '''class HouseBoat(Boat):
    def __init__(self, Name, Seats, Cabins):
        super().__init__(Name, Seats)
        self._Cabins = Cabins

    def CalculateCost(self, Hours):
        return super().CalculateCost(Hours) + 20 * self._Cabins
'''
q6 = sub(BOAT_PY, ("# Write the MotorBoat class here\n\n", MOTOR + "\n"))
q10 = sub(SKELETON, ("def AddBoats():", HOUSE + "\ndef AddBoats():"), ('    Boats.append(Boat("Heron", 4))\n', '    Boats.append(Boat("Heron", 4))\n    Boats.append(HouseBoat("Kingfisher", 8, 3))\n'))
# shown in the mark scheme
PY = {"q3": LOCKER, "q6": MOTOR, "q10": HOUSE + '\n# and in AddBoats:\n    Boats.append(HouseBoat("Kingfisher", 8, 3))'}

GOOD = {k: [v] for k, v in ANSWER.items()}
GOOD.update({"q3": [LOCKER, LOCKER.replace("__", "").replace("init(", "__init__(").replace("Number\n", "Number  # private\n")], "q6": [q6], "q10": [q10]})
GOOD["inst"].append(ST["inst"] + "boss, lair = Monster(), Room()\npack = [Monster() for i in range(5)]")
GOOD["attr"].append(sub(ANSWER["attr"], ("grub.health = grub.health - 12", "grub.health -= 12")))
GOOD["override"].append(sub(ANSWER["override"], ("super().take_damage(amount // 2)", "self.set_health(self.get_health() - amount // 2)")))
GOOD["encap"].append(sub(ANSWER["encap"], ("""        if health < 0:
            health = 0
        elif health > self.__max_health:
            health = self.__max_health
        self.__health = health""", "        self.__health = max(0, min(health, self.__max_health))")))

A = ANSWER
BAD = {
    "class": [("class Monster:\n    pass\n\nclass room:\n    pass", "I can see `room`"), ("class Monster:\n    pass\n\ndef Room():\n    pass", "made with def"),
              ("class Monster:\n    pass\n\nclass Room:\n", "indented"), ("class Monster:\n    pass\nclass Room:\n    pass\nendclass", "endclass")],
    "object": [(sub(ST["object"], ("fang = grub", "fang = Monster")), "brackets are what build"), (sub(ST["object"], ("fang = grub", 'fang = "Fang"')), "should be a Monster object"),
               (sub(ST["object"], ("fang = grub", "fang = new Monster()")), "doesn't use new")],
    "inst": [(ST["inst"] + "boss = Monster()\nlair = Room()\npack = [Monster()] * 5", "listed again"), (ST["inst"] + "boss = Monster\nlair = Room()\npack = []", "Add brackets"),
             (ST["inst"] + "boss = Monster()\nlair = Monster()\npack = []", "should be a Room object"), (ST["inst"] + "boss = Monster()\nlair = Room()\npack = []\nfor i in range(5):\n    pack.append(Monster)", "holds the class itself"),
             (ST["inst"] + "boss = Monster()\nlair = Room()\npack = []\nfor i in range(1, 5):\n    pack.append(Monster())", "holds 4")],
    "attr": [(sub(A["attr"], ("grub.health - 12", "18")), "worked out 18 yourself"), (sub(A["attr"], ("fang.health = 45", "fang.helth = 45")), "doesn't have a `health`"),
             (sub(A["attr"], ("grub.health = grub.health - 12", "fang.health = fang.health - 12")), "should be `45`"), (sub(A["attr"], ("grub.health = grub.health - 12", "health = grub.health - 12")), "still has 30")],
    "method": [(sub(A["method"], ("(self, amount)", "(amount)")), "missing self"), (sub(A["method"], ("self.health = self.health - amount", "health = health - amount")), "self.health"),
               (sub(A["method"], ("- amount", "- 10")), "not a fixed number"), (sub(A["method"], ("self.health = self.health - amount", "health = self.health - amount")), "store the answer back"),
               (sub(A["method"], ("    def take_damage(self, amount):\n        self.health = self.health - amount\n", "def take_damage(self, amount):\n    self.health = self.health - amount\n")), "indented inside the class"),
               (sub(A["method"], ("take_damage(self", "takedamage(self")), "Did you mean takedamage")],
    "init": [(sub(A["init"], ("health, damage):", "health, damage, max_health):"), ("30, 5", "30, 5, 30"), ("45, 8", "45, 8, 45"), ("self.max_health = health", "self.max_health = max_health")), "shouldn't be in the brackets"),
             (sub(A["init"], ("30, 5", "30")), "needs a value for 'damage'"), (sub(A["init"], ("self.name = name", "name = self.name")), "back to front"),
             (sub(A["init"], ("__init__", "_init_")), "two underscores on each side"), (sub(A["init"], ("self.damage = damage", "damage = damage")), "has no `damage`"),
             (sub(A["init"], ("45, 8", "45, 5")), "8 damage")],
    "encap": [(sub(A["encap"], ("        return self.__health", "        print(self.__health)")), "must `return`"), (sub(A["encap"], ("def get_health(self)", "def get_health(self, health)")), "needs a value for 'health'"),
              (sub(A["encap"], ("        elif health > self.__max_health:\n            health = self.__max_health\n", "")), "over the maximum"), (sub(A["encap"], ("        if health < 0:\n            health = 0\n        elif", "        if")), "below 0"),
              (sub(A["encap"], ("self.__damage", "self.damage")), "reach `damage` from outside"), (sub(A["encap"], ("self.set_health(self.__health - amount)", "self.__health = self.__health - amount")), "should stop at 0"),
              (sub(A["encap"], ("self.set_health(self.__health - amount)", "self.health = self.health - amount")), "self.__health"),
              (sub(A["encap"], ("self.set_health(self.__health - amount)", "self.__health = self.__health - amount\n        if self.__health < 0:\n            self.__health = 0")), "rule lives in one place")],
    "inherit": [(sub(A["inherit"], ("class Dragon(Monster)", "class Dragon")), "Name the parent in brackets"), (sub(A["inherit"], ("        super().__init__(name, health, damage)\n", "")), "constructor never ran"),
                (sub(A["inherit"], ("super().__init__(name,", "super().__init__(self, name,")), "Don't pass self"), (sub(A["inherit"], ("(name, health, damage)\n        self.__fire", "(name, damage, health)\n        self.__fire")), "Check the order"),
                (sub(A["inherit"], ("super().__init__(name, health, damage)", "super.new(name, health, damage)")), "super needs brackets"), (sub(A["inherit"], ("class Dragon(Monster):", "class Dragon inherits Monster:")), "in brackets"),
                (sub(A["inherit"], ("self.__fire = fire", "self.fire = fire"), ("return self.__fire", "return self.fire")), "Make it private"),
                (sub(A["inherit"], ("class Dragon(Monster):\n", "class Dragon(Monster):\n    def get_name(self):\n        return self._Monster__name\n\n")), "you can delete it")],
    "override": [(sub(A["override"], ("super().take_damage(amount // 2)", "self.__health = self.__health - amount // 2")), "private to Monster"), (sub(A["override"], ("super().take_damage(amount // 2)", "self.take_damage(amount // 2)")), "keeps calling itself"),
                 (sub(A["override"], ('fire!")\n        return super().attack() + self.__fire', 'fire!")\n        return self.__fire')), "only the fire"), (sub(A["override"], ('    def attack(self):\n        print(self.get_name()', '    def fire_attack(self):\n        print(self.get_name()')), "still uses Monster's `attack`"),
                 (sub(A["override"], ('print(self.get_name(), "breathes', 'print("Ember", "breathes')), "own name"), (sub(A["override"], ("amount // 2", "amount")), "only lose half"), (sub(A["override"], ("amount // 2", "amount / 2")), "rounded down"),
                 (sub(A["override"], ("return super().attack() + self.__fire", "super().attack() + self.__fire")), "return")],
    "poly": [(sub(A["poly"], ("            total = total + monster.attack()\n        return total", "            total = total + monster.attack()\n            return total\n        return 0")), "inside the loop"),
             (sub(A["poly"], ("class Room:\n", "class Room:\n    shared = []\n\n"), ("self.__monsters = []", "self.__monsters = Room.shared")), "every room is sharing one list"),
             (sub(A["poly"], ("            total = total + monster.attack()", "            if isinstance(monster, Dragon):\n                total = total + 25\n                print('breathes fire')\n            elif isinstance(monster, Ghost):\n                total = total + 6\n            else:\n                total = total + 5")), "trust the object"),
             (sub(A["poly"], ("monster.attack()\n        return", "monster.attack\n        return")), "brackets are missing"), (sub(A["poly"], ("self.__monsters.append(monster)", "__monsters.append(monster)")), "self."),
             (A["poly"].replace("self.__monsters", "self.monsters"), "make the list private")],
    "q3": [(sub(LOCKER, ("givenCode)", "givenCode, inUse)"), ("False", "inUse")), "shouldn't be a parameter"), (LOCKER.replace("self.__", "self."), "isn't marked as private"), (sub(LOCKER, ("self.__code = givenCode", "givenCode = self.__code")), "back to front"),
           (sub(LOCKER, ("        self.__inUse = False", "")), "attribute called `inUse`")],
    "q6": [(sub(q6, ("MotorBoat(Boat)", "MotorBoat")), "Name the parent in brackets"), (sub(q6, ("super().__init__(givenName, givenSeats)", "super().__init__(givenSeats, givenName)")), "order of the values"),
           (sub(q6, ("self.__power", "self.power")), "isn't marked as private"), (sub(q6, ("super().__init__(givenName, givenSeats)", "self._Boat__name = givenName\n        self._Boat__seats = givenSeats")), "a mark just for that")],
    "q10": [(sub(q10, ('    Boats.append(HouseBoat("Kingfisher", 8, 3))\n', "")), "doesn't add one yet"), (sub(q10, ("+ 20 * self._Cabins", "+ 20")), "2 x 20"), (sub(q10, ("8, 3", "3, 8")), "values and their order"),
            (sub(q10, ("    def CalculateCost(self, Hours):\n        return super()", "    def CalculateCosts(self, Hours):\n        return super()")), "still uses Boat's")],
}
