"""Build the menu pages for Key Stage 4, Key Stage 5 and Games.

    python3 build_menus.py

Each key stage page is a chooser of topic pages (Programming, Theory, Revision and games, and Algorithms
at A Level). Each topic page lists the resources for that topic. The resources themselves never move:
only these menu pages link to them, so every address pupils already have keeps working.

To add a resource: put its card text in menu_cards.json (key = its path from the site root; add
@section to the key for a second wording of a card shared between sections), add the key to the right
group in PAGES below, rebuild, and add the page to SECTIONS in tests/ui_smoke.py.
Single-file resources in ks4/ or ks5/ are published with add_static.py --back TOPIC so their default
back link goes to the same topic page.
"""
import html, json, os, posixpath

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
CARDS = json.load(open(os.path.join(HERE, "menu_cards.json"), encoding="utf-8"))
ICONS = {
 "code": "<svg viewBox=\"0 0 24 24\" aria-hidden=\"true\"><path d=\"M8 7l-5 5 5 5M16 7l5 5-5 5\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.4\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/></svg>",
 "board": "<svg viewBox=\"0 0 24 24\" aria-hidden=\"true\"><path d=\"M4 5h16v14H4zM4 10h16M10 10v9\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.2\" stroke-linejoin=\"round\"/></svg>",
 "bitmap": "<svg viewBox=\"0 0 24 24\" aria-hidden=\"true\"><path d=\"M4 4h16v16H4zM4 9.3h16M4 14.7h16M9.3 4v16M14.7 4v16\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linejoin=\"round\"/><path d=\"M9.3 4h5.4v5.3H9.3z\" fill=\"currentColor\"/></svg>",
 "flask": "<svg viewBox=\"0 0 24 24\" aria-hidden=\"true\"><path d=\"M9 3h6M10 3v6l-5.5 9.5A1.7 1.7 0 0 0 6 21h12a1.7 1.7 0 0 0 1.5-2.5L14 9V3\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.2\" stroke-linejoin=\"round\"/></svg>",
 "bars": "<svg viewBox=\"0 0 24 24\" aria-hidden=\"true\"><g fill=\"currentColor\"><rect x=\"3\" y=\"14\" width=\"3.6\" height=\"7\" rx=\"1\"/><rect x=\"8.2\" y=\"10\" width=\"3.6\" height=\"11\" rx=\"1\"/><rect x=\"13.4\" y=\"6\" width=\"3.6\" height=\"15\" rx=\"1\"/><rect x=\"18.6\" y=\"2.5\" width=\"3\" height=\"18.5\" rx=\"1\"/></g></svg>",
 "graph": "<svg viewBox=\"0 0 24 24\" aria-hidden=\"true\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.2\"><circle cx=\"5\" cy=\"12\" r=\"2.6\"/><circle cx=\"18\" cy=\"5.5\" r=\"2.6\"/><circle cx=\"18\" cy=\"18.5\" r=\"2.6\"/><path d=\"M7.4 10.8l8.2-4.1M7.4 13.2l8.2 4.1M18 8.1v7.8\"/></g></svg>",
 "logic": "&and;",
 "storage": "<svg viewBox=\"0 0 24 24\" aria-hidden=\"true\"><circle cx=\"12\" cy=\"12\" r=\"9\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.2\"/><circle cx=\"12\" cy=\"12\" r=\"2.6\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.2\"/></svg>",
 "tiles": "<svg viewBox=\"0 0 24 24\" aria-hidden=\"true\"><g fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.2\" stroke-linejoin=\"round\"><rect x=\"3\" y=\"3\" width=\"8\" height=\"8\" rx=\"2\"/><rect x=\"13\" y=\"3\" width=\"8\" height=\"8\" rx=\"2\"/><rect x=\"3\" y=\"13\" width=\"8\" height=\"8\" rx=\"2\"/></g><rect x=\"13\" y=\"13\" width=\"8\" height=\"8\" rx=\"2\" fill=\"currentColor\"/></svg>",
 "dice": "<svg viewBox=\"0 0 24 24\" aria-hidden=\"true\"><rect x=\"3.5\" y=\"3.5\" width=\"17\" height=\"17\" rx=\"4\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.2\"/><g fill=\"currentColor\"><circle cx=\"8.5\" cy=\"8.5\" r=\"1.6\"/><circle cx=\"15.5\" cy=\"15.5\" r=\"1.6\"/><circle cx=\"12\" cy=\"12\" r=\"1.6\"/></g></svg>",
 "book": "<svg viewBox=\"0 0 24 24\" aria-hidden=\"true\"><path d=\"M4 5.5C6.5 4 9.5 4 12 5.5 14.5 4 17.5 4 20 5.5V19c-2.5-1.5-5.5-1.5-8 0-2.5-1.5-5.5-1.5-8 0z M12 5.5V19\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.1\" stroke-linejoin=\"round\"/></svg>"
}

# key stage -> (title, intro, [(topic folder, title, colour, icon, chooser blurb, sub-intro, [(group heading, sub, [card keys])])])
PAGES = {
    "ks4": ("Key Stage 4: GCSE Computer Science", "Resources for OCR GCSE Computer Science (J277). Pick a topic.", "OCR J277", [
        ("programming", "Programming", "var(--green)", "code",
         "The pseudocode playground and Python challenge boards, from a cat café to a cave of crystals.",
         "Practise the pseudocode you will meet in the exam, then build real programs in Python.", [
            ("Pseudocode", "Write OCR Exam Reference Language and see it run.", ["ks4/pseudocode-playground.html"]),
            ("Python challenges", "Challenge boards to work through in your own Python editor. Each card has hints and a worked answer when you need it.",
             ["ks4/neko-cafe.html", "ks4/pocket-pet.html", "ks4/station-x.html", "ks4/crystal-caves.html", "ks4/dungeon-architect.html", "ks5/robot-game-procedural.html@ks4"]),
        ]),
        ("theory", "Theory", "var(--blue)", "bitmap",
         "Algorithms you can watch run, and data representation with questions you can check.",
         "Watch the algorithms run, then practise data representation with questions you can check.", [
            ("Algorithms", "Watch the algorithms you need to know run, step by step.", ["ks4/sorting-visualiser.html"]),
            ("Data representation", "Lessons with questions you can check, worked examples and practicals.", ["ks4/bitmap-images.html"]),
        ]),
        ("revision", "Revision and games", "var(--orange)", "dice",
         "Team revision games for class, and games that practise binary and hex.",
         "Games for revising together in class, and for practising the number work.", [
            ("Revision games", "Team games for revising together in class.", ["ks4/gcse-jeopardy.html"]),
            ("Number games", "Binary and hex practice that feels like a game.", ["games/2048-binary.html"]),
        ]),
    ]),
    "ks5": ("Key Stage 5: A Level Computer Science", "Resources for OCR A Level Computer Science (H446). Pick a topic.", "OCR H446", [
        ("algorithms", "Algorithms", "var(--purple)", "graph",
         "The algorithms lab, merge sort recursion, and Dijkstra and A* with the table method.",
         "Start with the lab for every algorithm on the specification, or go straight to the one you need.", [
            ("Algorithms", "", ["ks5/algorithms-lab.html", "ks5/merge-sort-recursion.html", "ks5/dijkstra-table-method.html", "ks5/a-star-table-method.html", "ks4/sorting-visualiser.html@ks5"]),
        ]),
        ("programming", "Programming", "var(--green)", "code",
         "The pseudocode playground with the A Level extras, and Python challenge boards from procedural to object-oriented.",
         "The same playground as GCSE with the A Level extras, then Python challenge boards to build real programs.", [
            ("Pseudocode", "byVal and byRef, classes and inheritance, on top of everything from GCSE.", ["ks4/pseudocode-playground.html@ks5"]),
            ("Learn it", "Start here if classes and objects are new, or if you need a refresher.", ["ks5/oop-monster-workshop.html"]),
            ("Python challenges", "Challenge boards to work through in your own Python editor. Each card has hints and a worked answer when you need it.",
             ["ks5/robot-game-procedural.html", "ks5/robot-game-oop.html", "ks5/shelter-project.html", "ks5/ashwood-manor.html", "ks4/crystal-caves.html@ks5", "ks5/noticeboard.html", "ks5/cheque-printer.html", "ks5/neko-christmas.html"]),
        ]),
        ("theory", "Theory", "var(--blue)", "logic",
         "Boolean algebra and the slips that cost the most marks, each with a tool to fix it.",
         "Theory topics with tools to practise them.", [
            ("Boolean algebra", "The slips that cost the most marks, each with a tool to fix it.", ["ks5/boolean-algebra-slips.html"]),
        ]),
        ("revision", "Revision and games", "var(--orange)", "dice",
         "Team revision games for class, and games that practise binary and hex.",
         "Games for revising together in class, and for practising the number work.", [
            ("Revision games", "Team games for revising together in class.", ["ks5/alevel-jeopardy.html"]),
            ("Number games", "Binary and hex practice that feels like a game.", ["games/2048-binary.html"]),
        ]),
    ]),
}

GAMES = ("Games", "Games that practise Computer Science, for all year groups.", [
    ("Programming puzzles", "Plan, trace and debug a program to solve each level.", ["games/watts-and-bots.html"]),
    ("Number games", "Binary and hex practice. Good for any year.", ["games/2048-binary.html"]),
    ("Revision games", "Team games for revising together in class.", ["ks4/gcse-jeopardy.html@games", "ks5/alevel-jeopardy.html@games"]),
])

BRAND = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 7l-5 5 5 5M16 7l5 5-5 5M14 4l-4 16" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def page(folder, title, desc, back, back_label, body, footer="Made for learning. Everything runs in your browser."):
    up = "../" * folder.count("/") if folder else ""
    return f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}: Mr Ramsden's Computer Science</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="stylesheet" href="{up}assets/site.css">
<link rel="icon" href="data:,">
</head>
<body>
<header>
  <div class="brand">
    <a href="{up}">{BRAND} Mr Ramsden's Computer Science</a>
    <a class="homelink" href="{back}">&larr; {back_label}</a>
  </div>
</header>
<main>
{body}
</main>
<footer>{footer}</footer>
</body>
</html>
"""


def card(key, folder):
    c = CARDS[key]
    target = key.split("@")[0]
    href = posixpath.relpath(target, folder)
    return (f'    <a class="card" href="{href}" style="--c:{c["c"]}">\n'
            f'      <span class="num">{ICONS.get(c["icon"], c["icon"])}</span>\n'
            f'      <span><span class="t">{c["t"]}</span><span class="d">{c["d"]}</span><span class="go">{c["go"]}</span></span>\n'
            f'    </a>')


def groups(gs, folder, tag):
    out = []
    for head, sub, keys in gs:
        out.append(f'  <h2>{head}' + (f' <span class="tag">{tag}</span>' if tag else "") + '</h2>')
        if sub:
            out.append(f'  <p class="sub">{sub}</p>')
        out.append('  <div class="grid">\n' + "\n".join(card(k, folder) for k in keys) + '\n  </div>')
    return "\n".join(out)


def intro(h1, p):
    return f'<section class="intro">\n    <h1>{h1}</h1>\n    <p>{p}</p>\n  </section>\n'


def write(folder, text):
    path = os.path.join(ROOT, folder, "index.html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(text)
    print("built", os.path.relpath(path, ROOT))


def build():
    seen = set()
    for ks, (title, blurb, tag, topics) in PAGES.items():
        short = "GCSE" if ks == "ks4" else "A Level"
        choose = []
        for slug, name, colour, icon, cblurb, sub, gs in topics:
            n = sum(len(g[2]) for g in gs)
            choose.append(f'    <a class="card" href="{slug}/" style="--c:{colour}">\n'
                          f'      <span class="num">{ICONS[icon]}</span>\n'
                          f'      <span><span class="t">{name}</span><span class="d">{cblurb}</span>'
                          f'<span class="go">{n} resource{"s" if n != 1 else ""} &rarr;</span></span>\n    </a>')
            folder = f"{ks}/{slug}"
            body = intro(f"{short} {name}", sub) + "\n" + groups(gs, folder, tag)
            write(folder, page(folder + "/", f"{short} {name}", f"{title.split(': ')[1]}: {name}.", "../", title.split(":")[0], body))
            seen.update(k for g in gs for k in g[2])
        body = intro(title, blurb) + '\n  <div class="grid">\n' + "\n".join(choose) + '\n  </div>'
        write(ks, page(ks + "/", title.split(":")[0], blurb, "../", "All key stages", body))
    gtitle, gblurb, gs = GAMES
    write("games", page("games/", gtitle, gblurb, "../", "Home", intro(gtitle, gblurb) + "\n" + groups(gs, "games", "")))
    seen.update(k for g in gs for k in g[2])
    unused = sorted(set(CARDS) - seen - {k for k in CARDS if k.startswith("ks3/")})
    assert not unused, "cards not on any menu: " + ", ".join(unused)
    for k in seen:
        assert os.path.exists(os.path.join(ROOT, k.split("@")[0])), "missing page: " + k


if __name__ == "__main__":
    build()
