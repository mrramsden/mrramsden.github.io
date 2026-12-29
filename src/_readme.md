# Source for mrramsden.github.io

Pupils only ever see the site. Everything in `src/` is how its pages are made and tested. Never hand-edit the pages in `ks3/` (and its year folders), `ks4/`, `ks5/`, `games/` or `digital-futures/`: change the source here, rebuild, test, then commit both. The KS4, KS5 and Games menu pages are built by `build_menus.py`; the welcome, KS3, Digital Futures and Christmas menu pages are still edited by hand.

## Site layout

| Path | What it is |
|---|---|
| `index.html` | Welcome page with five cards: Games across the top, then Key Stage 3, 4 and 5, and Digital Futures. In December a sixth, Christmas, sits beside Games (see "Christmas card" below). |
| `games/` | Games page (built by `build_menus.py`): Watts and Bots (marked IN BETA; Worlds 1 and 2 of an original robot programming puzzle: pupils program an energy-saving robot with Forward, Turn left, Turn right, Power off and Repeat blocks, Repeats can sit inside Repeats; World 2 (Live Wires, unlocked by solving World 1 level 8) adds wall switches, live wires that zap the robot, wired appliances that can only be switched off at their switch, and fans whose breeze carries the robot to the far end of the air column (driving against the breeze is too windy and stops the run); every World 2 gold was proved with the C solver kept outside the repo; World 2 progress is stored under keys like `1-3` in the same save; the Workshop (from the home and level screens) sells robots, paint jobs, accessories and victory dances for watts, which are worked out from the best medals (bronze 10, silver 20, gold 30) minus `spent`; robots chosen before the Workshop existed are kept; the crown is awarded for gold on every level of a world; everything is cosmetic; gold = the fewest blocks with no wasted Power off, silver = up to gold + 3, bronze = solved; every gold count was proved by an exhaustive search of all programs up to that size and played through the page; choice of four robots; lives in `games/watts-and-bots.html`, source `static/watts-and-bots.html`, progress key `watts-and-bots-v2` (v1 was the first, loop-free version), also linked from Year 8; design notes in Ian's Drive handover note), 2048 Binary Edition (lives in `games/2048-binary.html`, source `static/2048-binary.html`, progress key `binary2048-v1`) and both Revision Jeopardy games. Only real games go here (Storage Through Time is a research activity, so it stays on Year 8 only). Apart from 2048, the games live in their own key stage folders and are only linked from here. |
| `christmas/` | Seasonal page (added December 2026): Christmas activities by year group. Its cards link to pages that live in their own year or key stage folders (Year 7 Operation Present Vault, Year 9 and Year 12 Christmas Rush), so nothing moves. Arriving from here, those pages' back links return to `christmas/` (the `XMAS_BACK` script in `add_static.py`, also used by `build_xmas.py`). Its welcome-page card is hidden out of season (see "Christmas card" below); the page itself and the activities on their year pages stay live all year. |
| `ks3/` | Key Stage 3. `ks3/index.html` links to three year pages, each with its own `index.html`: `year-7/` the HTML setup guide, HTML reference sheet, micro:bit Mission Control (a self-guided one-hour lesson with trophies, two PowerPoint extension tasks and a certificate to hand in) and Operation Present Vault (the Christmas mission: six recap puzzles each give a code letter with a binary position, the letters open a vault, then a Christmas quiz, Morse extras and a certificate; progress key `mr-y7-present-vault-v1`; all single-file); `year-8/` Storage Through Time, the storage and capacity game, BitBot Lesson 1 Robot Brain Challenges (four MakeCode challenges with tick-off trophies) and BitBot Mission Control (a self-guided 50-minute version of Lesson 1 for cover, with trophies, a PowerPoint extension and a certificate showing the pupil's robot rules; all single-file); `year-9/` Escape the Dungeon 1 to 3, The Heroes Dictionary (a one-lesson add-on after Part 3), Python Rescue and Neko Neko Café: Christmas Rush (built by `build.py`, `build_pack.py` and `build_xmas.py`). The old `ks3/*.html` addresses are redirect stubs to the year folders. |
| `ks4/` | GCSE (OCR J277). `ks4/index.html` is a chooser of three topic pages, `programming/`, `theory/` and `revision/` (Revision and games), built by `build_menus.py`; the resources stay as files directly in `ks4/`. Resources: the pseudocode playground, Python challenge boards (Neko Neko Café, Pocket Pet, Station X, Crystal Caves, The Dungeon Architect), the sorting visualiser, the Bitmap images unit (adapted from a colleague's resource, with permission, and rebuilt in the site style: teacher notes and mark scheme removed, metadata added, vector graphics and RLE marked beyond J277, every question has its own key ideas for Check answer) and Revision Jeopardy. Programming also links to the procedural Robot Game in `ks5/`, and Revision and games to 2048 in `games/`. |
| `ks5/` | A Level (OCR H446). `ks5/index.html` is a chooser of four topic pages, `algorithms/`, `programming/`, `theory/` and `revision/`, built by `build_menus.py`; the resources stay as files directly in `ks5/`. Resources: algorithms lab, merge sort recursion, Dijkstra and A* table methods, Boolean algebra slips, Python challenge boards (The Robot Game procedural and object-oriented, The Shelter Project, Ashwood Manor, Little Ashford Noticeboard), The Cheque Printer (built from `cheque/`, see below), The Monster Workshop (OOP from scratch, for OCR and AQA, see below) and Revision Jeopardy. Also links to the playground, sorting visualiser and Crystal Caves in `ks4/`, and to 2048 in `games/`. |
| `digital-futures/` | Year 8 and Year 9 Digital Futures. `digital-futures/index.html` links to the two year pages, `year-8/index.html` and `year-9/index.html`, which hold the lesson cards. Year 8: Lesson 6 Fact-Check Challenge and Lesson 8 Design Basics Mission Control (a self-guided 60-minute cover lesson: four design principles, a PowerPoint poster (Canva is blocked in school), a design check, peer feedback, a before-and-after improvement, written design choices on the certificate, and three extension tasks including hidden logos; single-file). Year 9: Lesson 4 AI and Society missions (single-file; unlock codes for Missions 2 and 3 are given out in class). |
| `python/` | Redirect stubs only. The Escape the Dungeon pages used to live here, so old links forward to `ks3/year-9/`. |
| `assets/site.css` | Styles for the welcome and section pages. |
| `assets/fonts/` | Fonts hosted on the site (Fontsource, SIL Open Font Licence), so pages never call Google Fonts. |

To add a resource: put the page in the right section (see below). For KS4, KS5 and Games, add its card text to `menu_cards.json`, add it to the right group in `PAGES` or `GAMES` in `build_menus.py` and run `python3 build_menus.py`; elsewhere add a card to that section's `index.html` by hand. Then add it to `SECTIONS` in `tests/ui_smoke.py`, test, commit.

**Back links.** Every single-file resource carries one script (`BACK_SCRIPT` in `add_static.py`, also used by `build_xmas.py`): when a pupil arrives from a menu page on the site (a topic page, Games, Christmas, a year page), the back link returns them to it. Otherwise (opened from Teams, a bookmark) it goes to the page's default: its topic page for KS4 and KS5 (`--back`), or its own year page. New menu pages need adding to `LABELS` in `add_static.py`, then every page republished.

## Christmas card

The welcome-page card is commented out, not deleted (last hidden 26 December 2026).

To bring it back in December:

1. In `index.html`, delete the comment line starting `<!-- CHRISTMAS CARD` and the line `END OF CHRISTMAS CARD -->`, keeping the card between them.
2. On the Games card just below, remove `;grid-column:1/-1` so the two cards sit side by side again.
3. In `tests/ui_smoke.py`, uncomment the `"christmas/"` line in `SECTIONS` and change the welcome card count from 5 to 6.
4. Check that the year groups in the card text and on `christmas/index.html` are still right, then run `ui_smoke.py`, commit and push.

To hide it again in January, do the reverse.

## What's here

| File | What it is |
|---|---|
| `runtime_v2.py` | The Python engine every page embeds: runs pupil code (async input, loop guard, path tracking), friendly error hints, and the Check my code engine. |
| `base/orig1.html`, `orig2.html`, `orig3.html` | The original Escape the Dungeon pages. `build.py` upgrades them. |
| `checks1.py`, `checks2.py`, `checks.py`, `checks4.py` | Check my code tests for Escape the Dungeon Parts 1, 2 and 3, and The Heroes Dictionary. |
| `solutions1.py`, `solutions2.py`, `solutions.py`, `solutions4.py` | Model answers (must pass) and typical mistakes (must fail with the stated message) for every check. |
| `predict1.py`, `predict2.py`, `predict.py`, `predict4.py` | Predict first questions for each stage. |
| `stages4.py`, `make_orig4.py` | The Heroes Dictionary: all its stage content lives in `stages4.py`. After editing it, run `python3 make_orig4.py` (writes `base/orig4.html` from the Part 3 page), then `python3 build.py 4`. |
| `build.py` | Builds one Escape the Dungeon part: `python3 build.py 1` (or 2, 3). Writes `../ks3/year-9/escape-the-dungeon-N.html`. `python3 build.py 4` builds `../ks3/year-9/heroes-dictionary.html`. |
| `pack_content.py` | All the Python Rescue content: topics, puzzles, Fix it and Test it tasks with their checks, quizzes, Error doctor. |
| `build_pack.py` | Builds `../ks3/year-9/python-rescue.html`. Uses the runner and styles in `base/`. |
| `build_menus.py`, `menu_cards.json` | Build the KS4 and KS5 choosers, their topic pages and the Games page: `python3 build_menus.py`. Card text lives in `menu_cards.json` (key = path from the site root, with `@section` for a second wording of a shared card); page layout and groups live in `PAGES` and `GAMES`. It refuses to build if a card is on no menu or a linked page is missing. |
| `add_static.py` | Publishes a single-file HTML resource: `python3 add_static.py SOURCE.html ks4 name.html --back programming` (the section can also be `ks5`, `games`, `ks3/year-7`, `ks3/year-8`, `ks3/year-9`, `digital-futures/year-8` or `digital-futures/year-9`; KS4 and KS5 pages name their topic page with `--back`: `programming`, `theory`, `revision`, or `algorithms` in KS5). Keeps the source in `static/`, swaps Google Fonts for `assets/fonts`, adds a back link and refuses pages that still load from other sites. If a page needs a font that is not in `assets/fonts/fonts.css`, add it from Fontsource first. |
| `cheque/` | The Cheque Printer (KS5): numbers to words in four stages plus a pounds-and-pence extension, with a real-Python workbench. `cheque_engine.py` holds every test case and is embedded in the page as is. Hidden "awkward cheques" only run once a stage's visible cases pass, and every test re-runs all earlier stages so a pupil who breaks stage 1 to fix stage 3 is told. Edit `cheque_engine.py` or `template.html`, then `python3 build_cheque.py` (writes `static/cheque-printer.html` and publishes `ks5/cheque-printer.html`). `test_cheque.py` checks every expected answer against an independent routine, the model answer and 21 typical mistakes (`solutions_cheque.py`). |
| `static/` | Sources of the single-file pages (all three key stages). Edit these, then rerun `add_static.py` with the same arguments (including `--back` for KS4 and KS5). |
| `xmas12_content.py`, `solutions_xmas12.py` | Christmas Rush, Year 12 edition (OCR H446, two lessons, no OOP), published as `../ks5/neko-christmas.html`, progress key `nekoChristmasY12.v1`. Same board and engine, but every job is a function that Check my code calls with its own test data: price tags with `//` and `%`, voucher validation, `ask_int` with try/except, dictionary bills, tally, 2D seating plan, bubble sort (no `sorted`), binary search (a counting list fails any search that looks at more than about 40 of 1000 items), a three-bug fix-it, recursion, a Caesar cipher and table bills from a list of dictionaries. 11 checked extras, the last self-ticked. Predict first on jobs 1, 4, 7, 10 and 12. Click-through: `tests/xmas12_ui.py`. |
| `xmas_content.py` | Neko Neko Café: Christmas Rush (Year 9, two lessons): the four shifts and 12 jobs, each with a brief, starter code, two hints, a Check my code test and a festive extra (11 checked, the last one self-ticked). Predict first questions on jobs 1, 4, 7, 10 and 12. |
| `solutions_xmas.py` | Model answers and typical mistakes for every Christmas Rush check, main job and extra. |
| `build_xmas.py` | Builds both Christmas Rush editions (`python3 build_xmas.py`, or `9` / `12` for one): `../ks3/year-9/neko-christmas.html` from `xmas_content.py` and `../ks5/neko-christmas.html` from `xmas12_content.py`. Each edition's wording, progress key and file name are in its `VARIANTS` entry; the shared page code is `base/xmas_app.js` (board, job pages, hints, certificate, save and load progress) and `base/xmas_art.js` (the pictures). Progress key `nekoChristmasY9.v1`. |
| `test_xmas.py` | Tests the Christmas Rush in normal Python (`python3 test_xmas.py` for Year 9, `python3 test_xmas.py 12` for Year 12; `node node_xmas.mjs 12` likewise): model answers pass, mistakes fail with the right message, the hint answer passes, the starter doesn't, no extra passes on the main answer alone, and every Predict first answer is right. Real Pyodide: `tests/node_xmas.mjs`. Click-through: `tests/xmas_ui.py`. |
| `runner_patch.py` | The code box both `build_pack.py` and `build_xmas.py` use: the runner from `base/runner_base.js` plus indentation guides, amber indentation warnings and paste clean-up. |
| `oop_content.py`, `oop_exam.py` | The Monster Workshop (KS5): object-oriented programming from scratch, for OCR H446 and AQA 7517. `oop_content.py` holds the ten topics (one running example, Monster to Room), the finished program and the matching challenge; `oop_exam.py` holds the exam-style questions (original, 50 marks), the OCR and AQA comparison and the glossary. |
| `oop_runtime.py` | Adds class support to `runtime_v2.py` without changing it: hints for missing self, private attributes, super() and OCR pseudocode habits, and the check helpers `C.need_class`, `C.make`, `C.do`, `C.uses_super`. Use it for any future OOP page. |
| `solutions_oop.py`, `test_oop.py` | Model answers and typical mistakes, and the test that runs every check, example, prediction and exam answer. |
| `build_oop.py` | Builds `../ks5/oop-monster-workshop.html` (`python3 build_oop.py`), or a copy with no site links to share privately (`--preview FILE`). Page code: `base/oop_app.js`, `base/oop_art.js`. Progress key `monsterWorkshop.v1`. |
| `harness.py` | Runs every check against its model answers and mistakes in normal Python: `python3 harness.py 1` (or 2, 3). |
| `test_pack.py` | Tests all Python Rescue content: examples, puzzles, checks, quiz answers, Error doctor. |
| `tests/node_harness.mjs` | Runs every Escape the Dungeon check in real Pyodide 0.26.4, the same Python the pages use. |
| `tests/ui_smoke.py` | Headless Chrome test of the whole site: welcome and section pages, every card and back link, old-link redirects, local fonts, no outside requests except Pyodide, and real Python checks. |

## Making a change

1. Edit the source (content, checks or engine).
2. Rebuild: `python3 build_menus.py; python3 make_orig4.py; python3 build.py 1; python3 build.py 2; python3 build.py 3; python3 build.py 4; python3 build_pack.py; python3 build_xmas.py` (builds both Christmas Rush editions)
3. Test, and expect `problems: 0` from each:
   - `python3 harness.py 1`, `2`, `3` and `4`, then `python3 test_pack.py`, `python3 test_xmas.py` and `python3 test_xmas.py 12`
   - `cd tests && npm install pyodide@0.26.4 && node node_harness.mjs && node node_xmas.mjs && node node_xmas.mjs 12`
   - `cd tests && python3 ui_smoke.py`, `python3 xmas_ui.py` and `python3 xmas12_ui.py` (need Playwright and Chrome)
   - The Monster Workshop: `python3 build_oop.py && python3 test_oop.py`, then in `tests/`: `node node_oop.mjs` (real Pyodide) and `python3 oop_ui.py` (click-through, including the glossary printing on one page)
   - The Cheque Printer: `cd cheque && python3 test_cheque.py`, `cd tests && node node_cheque.mjs` (real Pyodide) and `cd tests && python3 cheque_ui.py` (click-through)
4. Commit `src/` and the built pages together, with the author set to Mr Ramsden and a no-reply address, never a personal or business email. GitHub Pages updates the live site within a minute or two.

## House rules

- Real Python only (Pyodide 0.26.4 from the jsDelivr CDN). No imitation interpreters.
- Pupil-facing text: UK spelling, no em dashes, warm and plain. Emoji used as small icons in pupil resources are fine.
- Every check needs a model answer and at least one typical mistake, tested in real Pyodide before it goes live.
- Each page keeps its own `localStorage` key, so progress never clashes between pages on the same site.
- No business links, personal email addresses or contact details anywhere in the site or the commit history.
- Single-file pages (KS4, KS5) carry their own self-tests where they have them. Before publishing a changed one, verify every answer it marks against an independent implementation (for example networkx for Dijkstra and A*, real CPython for the playground's Python translations), not only its built-in self-test.
- OCR house rules: Exam Reference Language for pseudocode, the table method for Dijkstra and A*, logic gates limited to AND, OR, NOT and XOR.
- Nothing tied to a specific class test: no question numbers, worked test answers or mark schemes from bought-in assessments.
