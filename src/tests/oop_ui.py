"""Click-through test of The Monster Workshop in headless Chrome.
From src/tests:  python3 oop_ui.py   -> expect "problems: 0"
Needs Playwright, Chrome at /usr/bin/google-chrome and `npm install pyodide@0.26.4` here. Pictures go to tests/shots/."""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from playwright.async_api import async_playwright
from ui_smoke import serve, PYO
from solutions_oop import GOOD, BAD
from oop_content import TOPICS, SPOT
from oop_exam import QUESTIONS

HERE = os.path.dirname(os.path.abspath(__file__))
SHOTS = os.path.join(HERE, "shots")
PAGE = "ks5/oop-monster-workshop.html"


async def main(base):
    os.makedirs(SHOTS, exist_ok=True)
    problems = 0
    def check(ok, what):
        nonlocal problems
        print(("ok   " if ok else "FAIL ") + what); problems += not ok

    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        ctx = await br.new_context(viewport={"width": 1280, "height": 900})
        pg = await ctx.new_page()
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)

        async def route(r):
            path = PYO + r.request.url.split("/full/")[-1].split("?")[0]
            ct = "application/wasm" if path.endswith(".wasm") else "application/javascript" if path.endswith(".js") else "application/octet-stream"
            await r.fulfill(path=path, content_type=ct, headers={"Access-Control-Allow-Origin": "*"})
        await ctx.route("**/pyodide/v0.26.4/full/**", route)
        shot = lambda n, full=True: pg.screenshot(path=os.path.join(SHOTS, n + ".png"), full_page=full)

        await pg.goto(base + PAGE)
        check(await pg.locator("button.topic").count() == 14, "home shows 10 topics and 4 sections")
        await shot("home")
        # every topic: run the example, predict, one mistake, then the model answer
        for i, t in enumerate(TOPICS):
            await pg.goto(base + PAGE + "#" + t["id"])
            await pg.wait_for_selector("#taskslot .runner")
            ex = pg.locator("#exslot .runner")
            await ex.locator(".run").click(); await ex.locator(".msg").first.wait_for(timeout=90000)
            ran = await ex.locator(".msg.ok").count() == 1
            await pg.locator("#pred .opt").nth(t["predict"]["a"]).click()
            pred = await pg.locator("#pred .msg.pass").count() == 1
            run = pg.locator("#taskslot .runner")
            await run.locator("textarea").fill(BAD[t["id"]][0][0]); await run.locator(".check").click()
            await run.locator(".msg").first.wait_for(timeout=60000)
            no = await run.locator(".msg.warn").count() == 1
            if t["id"] in ("encap", "poly", "class"): await shot("topic_" + t["id"])
            await run.locator("textarea").fill(GOOD[t["id"]][0]); await run.locator(".check").click()
            await run.locator(".msg.pass").first.wait_for(timeout=60000)
            for _ in range(3): await pg.locator(".hintbtn").click()
            hints = await pg.locator(".hint").count() == 3
            check(ran and pred and no and hints and await pg.locator("#tdone .passed").count() == 1 and await pg.locator(".dot.done-B").count() == i + 1, f"topic {i + 1} {t['title']}: example, predict, mistake, pass, hints")
        # a hint in the console after Run
        await pg.goto(base + PAGE + "#encap"); ex = pg.locator("#exslot .runner")
        await ex.locator("textarea").fill(TOPICS[6]["example"] + "\nprint(grub.__health)"); await ex.locator(".run").click()
        await ex.locator(".msg.error").wait_for(timeout=30000)
        check("encapsulation doing its job" in await ex.locator(".msg.error").inner_text(), "private attribute error is explained")
        await ex.screenshot(path=os.path.join(SHOTS, "hint.png"))
        # finished program and matching
        await pg.goto(base + PAGE + "#finished"); f = pg.locator("#full .runner")
        await f.locator(".run").click(); await f.locator(".msg.ok").wait_for(timeout=30000)
        check("Total damage: 36" in await f.locator(".con").inner_text(), "finished program runs")
        await pg.select_option("#spot-0", "Class"); await pg.click("#spotcheck")
        check(await pg.locator(".spot tr.no").count() == 1, "wrong match shows red")
        for i, s in enumerate(SPOT): await pg.select_option(f"#spot-{i}", s[2])
        await pg.click("#spotcheck"); check("All ten" in await pg.inner_text("#spotmsg"), "all ten matched")
        await shot("finished")
        await pg.goto(base + PAGE + "#boards"); await pg.locator(".runner .run").click(); await pg.locator(".runner .msg.ok").wait_for(timeout=30000)
        check(True, "AQA extras run"); await shot("boards")
        # exam
        await pg.goto(base + PAGE + "#exam")
        check(await pg.locator(".examq").count() == len(QUESTIONS), "all exam questions show")
        await pg.fill("#ans-q1", "A template that defines attributes and methods")
        for q in QUESTIONS:
            c = pg.locator("#card-" + q["id"])
            if "check" in q:
                await c.locator(".runner textarea").fill(GOOD[q["id"]][0]); await c.locator(".check").click(); await c.locator(".msg.pass").first.wait_for(timeout=60000)
            await c.locator(".show").click()
            if q.get("levels"): await c.locator("select").select_option("8")
            else:
                for b in await c.locator("[data-m]").all(): await b.check()
        check("49 of 50" in await pg.inner_text("#total"), "marks add up and are capped: " + await pg.inner_text("#total")); await shot("exam")
        await pg.click('[data-f="AQA"]')
        n = sum("AQA" in q["boards"] for q in QUESTIONS); check(await pg.locator(".examq").count() == n, f"AQA filter shows {n}")
        await pg.click('[data-f="All"]')
        await pg.reload(); await pg.wait_for_selector("#ans-q1")
        check((await pg.input_value("#ans-q1")).startswith("A template") and "49 of 50" in await pg.inner_text("#total"), "answers and marks survive a reload")
        # glossary prints on one page
        await pg.goto(base + PAGE + "#glossary"); await pg.wait_for_selector(".glos"); await shot("glossary")
        pdf = await pg.pdf(path=os.path.join(SHOTS, "glossary.pdf"), prefer_css_page_size=True, print_background=False)
        check(pdf.count(b"/Type /Page\n") + pdf.count(b"/Type /Page ") + pdf.count(b"/Type /Page/") == 1, "glossary prints on one page")
        # every internal link and small screens
        for w in (390, 700):
            await pg.set_viewport_size({"width": w, "height": 844})
            for h in ["home", "encap", "poly", "finished", "boards", "exam", "glossary"]:
                await pg.goto(base + PAGE + "#" + h); await pg.wait_for_timeout(150)
                over = await pg.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
                if over > 0: check(False, f"{h} is {over}px too wide at {w}")
            await pg.goto(base + PAGE + "#home"); await shot(f"home_{w}"); await pg.goto(base + PAGE + "#encap"); await shot(f"encap_{w}"); await pg.goto(base + PAGE + "#boards"); await shot(f"boards_{w}")
        await pg.set_viewport_size({"width": 1280, "height": 900})
        await pg.goto(base + PAGE); check("10 of 10" in await pg.inner_text("main"), "home shows 10 of 10")
        await pg.click("#resetall"); await pg.click("#resetall"); await pg.wait_for_timeout(200)
        check("0 of 10" in await pg.inner_text("main"), "Start again clears progress")
        if not await pg.locator("a.homelink").count(): check(False, "no back link")
        else:
            await pg.click("a.homelink"); await pg.wait_for_load_state("load"); check(pg.url == base + "ks5/programming/", "back link goes to A Level Programming")
        check(not errs, "no page errors " + str(errs[:3]))
        await br.close()
    print("problems:", problems)
    return problems


if __name__ == "__main__":
    base = sys.argv[1] if len(sys.argv) > 1 else serve()
    sys.exit(1 if asyncio.run(main(base.rstrip("/") + "/")) else 0)
