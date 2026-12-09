"""Click-through test of Neko Neko Cafe: Christmas Rush, Year 12 edition, in headless Chrome.

From src/tests:  python3 xmas12_ui.py   -> expect "problems: 0"
Needs Playwright, Chrome at /usr/bin/google-chrome and `npm install pyodide@0.26.4` here.
"""
import asyncio, os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from playwright.async_api import async_playwright
from ui_smoke import serve, PYO
from solutions_xmas12 import GOOD, BAD
from xmas12_content import CARDS

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = "ks5/neko-christmas.html"


async def main(base):
    problems = 0
    def check(ok, what):
        nonlocal problems
        print(("ok   " if ok else "FAIL ") + what)
        problems += not ok

    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        ctx = await br.new_context(viewport={"width": 1280, "height": 900}, accept_downloads=True)
        pg = await ctx.new_page()
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)

        async def route(r):
            name = r.request.url.split("/full/")[-1].split("?")[0]
            path = PYO + name
            if os.path.exists(path):
                ct = "application/wasm" if name.endswith(".wasm") else "application/javascript" if name.endswith(".js") else "application/octet-stream"
                await r.fulfill(path=path, content_type=ct, headers={"Access-Control-Allow-Origin": "*"})
            else:
                await r.continue_()
        await pg.route("**/pyodide/v0.26.4/full/**", route)

        await pg.goto(base + PAGE)
        check(await pg.locator("button.job").count() == 12, "board shows 12 jobs")
        check(await pg.locator(".shift").count() == 4, "board shows 4 shifts")
        check("year 12 python" in (await pg.locator(".hero").inner_text()).lower(), "hero says Year 12")
        await pg.screenshot(path=os.path.join(HERE, "xmas12_board.png"), full_page=True)

        # Job 1: predict, hints, failing check, passing check, extension unlock and pass
        await pg.click('button.job[data-id="price"]')
        await pg.wait_for_selector(".jobhead")
        check(pg.url.endswith("#price"), "job 1 opens with its own address")
        check(await pg.locator(".extpanel.locked").count() == 1, "festive extra starts locked")
        await pg.locator(".predict .opt").nth(0).click()
        check(await pg.locator(".predict .msg.warn").count() == 1, "wrong prediction explained")
        await pg.locator(".predict .again").click()
        await pg.locator(".predict .opt").nth(1).click()
        check(await pg.locator(".predict .msg.pass").count() == 1, "right prediction praised")
        try_run = pg.locator(".predict .runner")
        await try_run.locator(".run").click()
        await try_run.locator(".msg").first.wait_for(timeout=90000)
        check("7 25" in await try_run.locator(".con").inner_text(), "predict code runs in real Python")
        await pg.locator('.hb[data-n="1"]').click()
        check(await pg.locator(".hint").count() == 1, "hint 1 shows")
        await pg.locator('.hb[data-n="2"]').click()
        check(await pg.locator(".hint").count() == 2, "hint 2 shows")
        main = pg.locator(".panel:not(.predict):not(.extpanel) .runner").first
        await main.locator("textarea").fill(BAD["price"][0][0])
        await main.locator(".check").click()
        await main.locator(".msg.warn, .msg.pass, .msg.error").first.wait_for(timeout=90000)
        msg = await main.locator(".msg").first.inner_text()
        check("two digits" in msg, "mistake gets a helpful message: " + msg.replace("\n", " ")[:90])
        await main.locator("textarea").fill(GOOD["price"][0])
        await main.locator(".check").click()
        await main.locator(".msg.pass").first.wait_for(timeout=30000)
        check(await pg.locator(".extpanel.locked").count() == 0, "passing unlocks the festive extra")
        ext = pg.locator(".extpanel .runner")
        check(await ext.locator("textarea").input_value() == GOOD["price"][0], "extra starts from the pupil's own code")
        await ext.locator("textarea").fill(GOOD["price+ext"][0])
        await ext.locator(".check").click()
        await ext.locator(".msg.pass").first.wait_for(timeout=30000)
        check(True, "festive extra passes")
        await pg.screenshot(path=os.path.join(HERE, "xmas12_job1.png"), full_page=True)

        # Job 2 via Next, then job 3: a real run with input typed into the console, bad answer first
        await pg.click(".endnav .next")
        await pg.wait_for_function("document.querySelector('.jobhead h1') && document.querySelector('.jobhead h1').textContent.includes('Gift Voucher')")
        check(pg.url.endswith("#code"), "Next goes to job 2")
        await pg.goto(base + PAGE + "#ask")
        await pg.wait_for_selector(".jobhead")
        main = pg.locator(".panel:not(.predict):not(.extpanel) .runner").first
        await main.locator("textarea").fill(GOOD["ask"][0])
        await main.locator(".run").click()
        box = main.locator(".inrow input")
        await box.wait_for(timeout=30000)
        await box.fill("abc"); await box.press("Enter")
        await pg.wait_for_timeout(300)
        await box.fill("7"); await box.press("Enter")
        await main.locator(".msg.ok").wait_for(timeout=30000)
        con = await main.locator(".con").inner_text()
        check("Whole numbers only" in con and "7" in con.split("Whole numbers only")[-1], "input works when run by hand, bad answer re-asked")

        # Job 12 has the self-ticked extra and the indentation helper
        await pg.goto(base + PAGE + "#report")
        await pg.wait_for_selector(".jobhead")
        main = pg.locator(".panel:not(.predict):not(.extpanel) .runner").first
        await main.locator("textarea").fill("def table_bills(orders):\n  return {}\n")
        check(await main.locator(".lint:not([hidden])").count() == 1, "amber indentation warning appears for 2 spaces")
        await main.locator("textarea").fill(GOOD["report"][0])
        await main.locator(".check").click()
        await main.locator(".msg.pass").first.wait_for(timeout=30000)
        await pg.locator(".selftick").click()
        check("Done and tested" in await pg.locator(".selftick").inner_text(), "self-tick extra can be ticked")

        # Board shows progress, and it survives a reload
        await pg.click(".crumbs .back")
        await pg.wait_for_selector(".hero")
        await pg.reload()
        check(await pg.locator("button.job.done").count() == 2, "2 jobs (price, report) show as done after reload")
        check(await pg.locator(".badge.starb").count() == 2, "2 festive extras show after reload")
        check(await pg.locator(".certwrap.locked").count() == 1, "certificate locked until all jobs done")

        # Save progress, wipe, load it back
        async with pg.expect_download() as dl:
            await pg.click("#saveprog")
        d = await dl.value
        saved = os.path.join(HERE, "xmas12_progress_test.json")
        await d.save_as(saved)
        data = json.load(open(saved))
        check(data["app"] == "neko-christmas-y12" and data["state"]["checked"].get("report") and "input" in data["state"]["code"].get("ask", ""), "progress file holds ticks and code")
        await pg.evaluate("localStorage.clear()"); await pg.reload()
        check(await pg.locator("button.job.done").count() == 0, "cleared browser shows no progress")
        await pg.set_input_files("#loadfile", saved)
        await pg.wait_for_timeout(400)
        check(await pg.locator("button.job.done").count() == 2, "loading the file brings progress back")
        os.remove(saved)

        # Everything done: certificate
        allids = {c["id"]: True for c in CARDS}
        await pg.evaluate("s => { const S = JSON.parse(localStorage.getItem('nekoChristmasY12.v1')); Object.assign(S.checked, s); localStorage.setItem('nekoChristmasY12.v1', JSON.stringify(S)); }", allids)
        await pg.reload()
        check(await pg.locator(".cert").count() == 1, "certificate appears when all 12 are done")
        await pg.fill(".certctl input", "Test Pupil")
        check("Test Pupil" in await pg.locator(".certname").inner_text(), "name goes on the certificate")
        await pg.locator(".cert").screenshot(path=os.path.join(HERE, "xmas12_cert.png"))
        await pg.set_viewport_size({"width": 400, "height": 800})
        await pg.screenshot(path=os.path.join(HERE, "xmas12_phone.png"), full_page=False)

        await pg.click("a.homelink"); await pg.wait_for_load_state("load")
        check(pg.url == base + "ks5/programming/", "A Level Programming link goes back to the A Level Programming page")
        check(not errs, "no page errors " + str(errs))
        await br.close()
    print("problems:", problems)
    return problems


if __name__ == "__main__":
    base = sys.argv[1] if len(sys.argv) > 1 else serve()
    sys.exit(1 if asyncio.run(main(base.rstrip("/") + "/")) else 0)
