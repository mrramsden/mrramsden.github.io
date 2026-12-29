"""The shared Python engine (runtime_v2.py) plus what an object-oriented page needs.
Used by build_oop.py and its tests. runtime_v2.py itself is not changed, so no other page is affected.

    oop_runtime.source()  -> the patched runtime as text (what the page embeds)
    oop_runtime.load()    -> the same thing as a module, for tests

Adds: friendly hints for the usual class mistakes (missing self, private attributes, super() slips, OCR
pseudocode habits), a clear message if input() is used inside a class, and check helpers on C:
  C.need_class("Dragon", parent="Monster")    the class, or a helpful fail
  await C.make("Monster", "Grub", 30)         makes an object
  await C.do(obj, "attack", label="grub")     calls a method: .ret and .out
  C.class_node("Dragon"), C.method_node("Dragon", "attack"), C.uses_super("Dragon", "attack")
"""
import os, sys, types

HERE = os.path.dirname(os.path.abspath(__file__))

ERL = r'''
    (r"^\s*endclass\b", "Python doesn't need endclass. The indentation shows where the class ends, so delete this line."),
    (r"\binherits\b", "inherits is OCR pseudocode. In Python the parent class goes in brackets, like: class Dragon(Monster):"),
    (r"^\s*(public|private)\b", "public and private are OCR pseudocode. In Python, methods just start with def, and a private attribute starts with two underscores, like: self.__health"),
    (r"=\s*new\s+\w+", "Python doesn't use new. The class name and brackets make the object, like: grub = Monster()"),
'''

HINTS = r'''
def _first_param_not_self(src):
    """Finds a method whose first parameter isn't self. Returns (class, method) or None."""
    try:
        tree = ast.parse(src)
    except SyntaxError:
        return None
    for c in ast.walk(tree):
        if isinstance(c, ast.ClassDef):
            for f in c.body:
                if isinstance(f, ast.FunctionDef) and not f.decorator_list and (not f.args.args or f.args.args[0].arg != "self"):
                    return c.name, f.name
    return None


def _oop_hint(e, text, lines):
    kind, msg, src = type(e).__name__, str(e), "\n".join(lines)
    if kind == "TypeError":
        if "super().__init__(self" in text.replace(" ", ""):
            return "Don't pass self to super().__init__. Python passes it for you, so start with the first real value, like: super().__init__(name, health)"
        if msg.startswith("object.__init__() takes exactly one"):
            return "super() has no parent class to call here. Name the parent in brackets on the class line, like: class Dragon(Monster):"
        m = re.search(r"(\w+)\.(\w+)\(\) takes (\d+) positional arguments? but (\d+)", msg)
        if m:
            odd = _first_param_not_self(src)
            if odd:
                return (f"The method {odd[1]} in {odd[0]} is missing self. Every method needs self as the first "
                        f"thing in its brackets, because Python always passes the object in first.")
            want, got = int(m.group(3)) - 1, int(m.group(4)) - 1
            what = f"The constructor of {m.group(1)}" if m.group(2) == "__init__" else m.group(2)
            return (f"{what} needs {want} value{'' if want == 1 else 's'} in the brackets, but this line passes {got}. "
                    "(Python's own message counts self as well, so its numbers are one higher.)")
        m = re.search(r"(\w+)\.(\w+)\(\) missing \d+ required positional arguments?: (.*)", msg)
        if m:
            if "'self'" in m.group(3):
                return (f"You called {m.group(2)} on the class {m.group(1)} itself. Make an object first, then call the method on "
                        "the object. (Or are the brackets missing where you made it?)")
            if m.group(2) == "__init__":
                return f"Making a {m.group(1)} needs a value for {m.group(3)}. Add it inside the brackets, in the same order as the constructor."
            return f"The method {m.group(2)} also needs a value for {m.group(3)}. Add it inside the brackets where you call it."
        m = re.search(r"(\w+)\(\) takes no arguments", msg)
        if m:
            return (f"{m.group(1)} has no constructor that Python can find. Check it's spelt __init__, with two "
                    "underscores on each side, and that it's indented inside the class.")
        if "'method'" in msg or "'function'" in msg:
            return "The brackets are missing from a method call. For example, grub.attack is the method itself. grub.attack() runs it and gives you the answer."
    if kind == "AttributeError":
        m = re.match(r"\s*(\w+)\s*=\s*self\.(\w+)\s*$", text)
        if m and "object has no attribute" in msg:
            return (f"This line is back to front. The attribute goes on the left and the value it should store goes on the right: "
                    f"self.{m.group(2)} = {m.group(1)}")
        m = re.search(r"'(\w+)' object has no attribute '(\w+)'", msg)
        if m and m.group(1) not in ("NoneType", "str", "int", "float", "list", "dict", "tuple", "bool"):
            cls, attr = m.groups()
            mangled = re.match(r"_(\w+?)__(\w+)$", attr)
            obj = getattr(e, "obj", None)
            names = [n for n in dir(obj) if not n.startswith("__")] if obj is not None else []
            if mangled:
                owner, bare = mangled.groups()
                holder = next((n[1:-len(bare) - 2] for n in names if n.endswith("__" + bare) and n != attr), "")
                if holder:
                    return (f"__{bare} is private to {holder}, so even its subclass {owner} can't touch it directly. "
                            f"Use one of {holder}'s methods instead, such as a getter, a setter or super().")
                if obj is not None and owner != type(obj).__name__:
                    return (f"{owner}'s constructor never ran, so this {cls} has no __{bare}. {cls} has its own constructor, "
                            "so check it calls super().__init__(...) with the values the parent needs.")
                return f"This object has no __{bare} yet. Check that the constructor sets self.__{bare}, spelt exactly the same."
            if attr.startswith("__"):
                if any(n.endswith(attr) for n in names):
                    return (f"{attr} is private, so code outside the class can't use it. That's encapsulation doing its job. "
                            "Call a getter method instead.")
                return f"This object has no {attr}. Check that the constructor sets self.{attr}, spelt exactly the same."
            hidden = next((n for n in names if n.endswith("__" + attr)), "")
            if hidden:
                return f"There's no {attr}, but there is a private __{attr}. Inside the class use self.__{attr}. Outside it, call a getter method."
            close = difflib.get_close_matches(attr, names, n=1, cutoff=0.75)
            if close:
                return f"Did you mean {close[0]}? Attribute and method names must match exactly, including capital letters."
            extra = ""
            if obj is not None and type(obj).__mro__[1] is not object and "__init__" in type(obj).__dict__:
                extra = f" {cls} has its own constructor, so check it calls super().__init__(...) to set up the parent's attributes."
            if re.search(r"\." + re.escape(attr) + r"\s*\(", text):
                return f"{cls} doesn't have a method called {attr}. Check the spelling of the def line, and that it's indented inside the class."
            return f"This {cls} object has no attribute called {attr} yet. It has to be given a value first, usually with self.{attr} = ... in the constructor." + extra
        if "type object 'super'" in msg:
            return "super needs brackets in Python: super().__init__(...). (super.new is OCR pseudocode.)"
        m = re.search(r"'super' object has no attribute '(\w+)'", msg)
        if m:
            return f"The parent class doesn't have {m.group(1)}. Check its spelling. A parent's constructor is super().__init__(...)."
        m = re.search(r"type object '(\w+)' has no attribute '(\w+)'", msg)
        if m:
            return f"{m.group(1)} is the class, not an object. Make an object with {m.group(1)}() and use that. Are the brackets missing?"
    if kind in ("NameError", "UnboundLocalError"):
        bad = msg.split("'")[1] if msg.count("'") >= 2 else ""
        if bad == "self":
            return "self only exists inside a method. Check that self is the first thing in the method's brackets, and that this line is indented inside the method."
        m = re.match(r"_[A-Za-z]\w*?(__\w+)$", bad)
        if m:
            return f"Inside a method, reach an attribute with self and a dot: self.{m.group(1)}."
        if bad and re.search(r"\bself\." + re.escape(bad) + r"\b", src):
            return f"Inside a method, reach an attribute with self and a dot: self.{bad}. On its own, {bad} is just an ordinary variable."
    if kind == "RecursionError":
        return "A method keeps calling itself and never stops. To use the parent's version from an overriding method, call super(), like: super().attack()"
    return ""


def _input_in_class(tree):
    names = _async_names(tree)
    for c in ast.walk(tree):
        if isinstance(c, ast.ClassDef):
            for f in ast.walk(c):
                if isinstance(f, ast.FunctionDef) and _calls_any(f, names):
                    for n in ast.walk(f):
                        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in names:
                            raise SyntaxError("input() inside a class", (FILENAME, n.lineno, 1, ""))


def _full_hint('''

HELPERS = r'''
    # ----- classes and objects -----
    def _say(self, a):
        return f"a {type(a).__name__}" if type(a).__module__ == "__main__" else repr(a)

    def need_class(self, name, parent=None):
        c = self.ns.get(name)
        if c is None:
            other = _did_you_mean(name, [k for k, v in self.ns.items() if isinstance(v, type)])
            extra = f" I can see `{other}`. Is that meant to be `{name}`?" if other else ""
            raise CheckFail(f"I couldn't find a class called `{name}`. Start it with `class {name}{'(' + parent + ')' if parent else ''}:`.{extra}")
        if not isinstance(c, type):
            made = "a subroutine made with def" if inspect.isfunction(c) else "a variable or an object"
            raise CheckFail(f"`{name}` should be a class, but it's {made}. Start it with `class {name}:`.")
        if parent and not issubclass(c, self.need_class(parent)):
            raise CheckFail(f"`{name}` doesn't inherit from `{parent}` yet. Put the parent in brackets: `class {name}({parent}):`.")
        return c

    async def _attempt(self, thunk, ctx):
        async def go():
            return thunk()
        out, err, used, value = await _exec_captured(go, [], 1)
        if err is not None:
            if not isinstance(err, LoopLimit):
                self.fail_line = _error_line(err)
            raise CheckFail(f"{ctx}, and " + _crash_text(err, self.lines, self.ns))
        return Result(out, self.ns, used, value)

    async def make(self, name, *args):
        c = self.need_class(name)
        shown = ", ".join(self._say(a) for a in args)
        return (await self._attempt(lambda: c(*args), f"I made an object with `{name}({shown})`")).ret

    async def do(self, obj, method, *args, label="it"):
        c = type(obj)
        if not callable(getattr(obj, method, None)):
            other = _did_you_mean(method, [k for k in dir(obj) if not k.startswith("_") and callable(getattr(obj, k))])
            extra = f" I can see `{other}`. Is that meant to be `{method}`?" if other else ""
            raise CheckFail(f"`{c.__name__}` doesn't have a method called `{method}`. Check its spelling, and that its def line is indented inside the class.{extra}")
        shown = ", ".join(self._say(a) for a in args)
        return await self._attempt(lambda: getattr(obj, method)(*args), f"I tested `{label}.{method}({shown})`")

    def class_node(self, name):
        return next((n for n in self.tree().body if isinstance(n, ast.ClassDef) and n.name == name), None)

    def method_node(self, cls, name):
        c = self.class_node(cls)
        return next((n for n in c.body if isinstance(n, ast.FunctionDef) and n.name == name), None) if c else None

    def uses_super(self, cls, name):
        m = self.method_node(cls, name)
        return m is not None and any(isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "super" for n in ast.walk(m))

    # ----- helpers for the checks -----
'''


def source():
    s = open(os.path.join(HERE, "runtime_v2.py"), encoding="utf-8").read()

    def rep(old, new):
        nonlocal s
        assert s.count(old) == 1, (s.count(old), old[:70])
        s = s.replace(old, new)

    rep("ERL_LINES = [\n", "ERL_LINES = [" + ERL)
    rep("\ndef _full_hint(", "\n" + HINTS.lstrip("\n"))
    rep("    ind = _indent_hint(e, line, lines, text)\n    if ind:\n        return ind\n",
        "    ind = _indent_hint(e, line, lines, text) or _oop_hint(e, text, list(lines))\n    if ind:\n        return ind\n")
    rep("    tree = ast.parse(src, FILENAME)\n    if defs_only:\n",
        "    tree = ast.parse(src, FILENAME)\n    _input_in_class(tree)\n    if defs_only:\n")
    rep("""        if "'await'" in low:""", """        if "input() inside a class" in low:
            return ("This page's runner can't use input() inside a class. Ask the question in the main program and "
                    "pass the answer in as a parameter. That's better design too: the class then works anywhere.")
        if "'await'" in low:""")
    rep("    # ----- helpers for the checks -----\n", HELPERS.lstrip("\n"))
    return s


def load():
    sys.path.insert(0, os.path.join(HERE, "fake"))
    m = types.ModuleType("runtime_oop")
    exec(compile(source(), "runtime_oop.py", "exec"), m.__dict__)
    return m


if __name__ == "__main__":
    load(); print("runtime ok", len(source()))
