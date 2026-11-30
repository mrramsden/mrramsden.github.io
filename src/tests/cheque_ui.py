"""Headless Chrome click-through of The Cheque Printer: python3 cheque_ui.py

Serves the site locally, loads Pyodide from node_modules, and checks the page
really runs pupil code, holds back the awkward cheques, spots a broken earlier
stage, signs stages off and remembers progress after a reload.
"""
import asyncio, os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "cheque"))
from playwright.async_api import async_playwright  # noqa: E402
from solutions_cheque import GOOD, FROM_ONE, BROKE_STAGE1  # noqa: E402
from ui_smoke import serve, PYO, HERE  # noqa: E402


async def main(base):
    problems = 0

    def check(name, ok):
        nonlocal problems
        print(f"  {'ok ' if ok else 'BAD'} {name}")
        problems += not ok

    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await br.new_page(viewport={"width": 1366, "height": 900})
        errs, outside = [], []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.on("dialog", lambda d: asyncio.ensure_future(d.accept()))

        async def route(r):
            url = r.request.url
            if "/pyodide/v0.26.4/full/" in url:
                name = url.split("/full/")[-1].split("?")[0]
                ct = "application/wasm" if name.endswith(".wasm") else "application/javascript" if name.endswith(".js") else "application/octet-stream"
                await r.fulfill(path=PYO + name, content_type=ct)
            elif url.startswith(base):
                await r.continue_()
            else:
                outside.append(url)
                await r.abort()
        await pg.route("**/*", route)

        await pg.goto(base + "ks5/cheque-printer.html")
        await pg.wait_for_selector("#testBtn:not([disabled])", state="attached", timeout=60000)
        check("Python loads and the printer says ready", await pg.text_content("#status") == "Printer ready")
        await pg.screenshot(path=os.path.join(HERE, "cheque_intro.png"), full_page=True)

        check("introduction hides the code panel", not await pg.is_visible(".bench"))
        check("introduction button says Start stage 1", "Start stage 1" in await pg.text_content("#next"))
        await pg.click("#next")
        check("code panel shows on stage 1", await pg.is_visible(".bench"))
        # Starter code runs
        await pg.click("#runBtn")
        check("Run on the starter code prints None", (await pg.text_content("#out")).strip() == "None")

        # Stage 1: a list that starts at one passes the visible cheques but not the post tray
        await pg.click('.dot[data-i="1"]')
        await pg.fill("#code", FROM_ONE)
        await pg.click("#testBtn")
        res = await pg.text_content("#results")
        check("visible cheques pass, post tray opens", "Awkward cheques from the post tray" in res)
        check("zero trap explained", "Zero is a number too" in res)
        check("first tray failure: no seal message", "No seal on this stage" in res)
        await pg.screenshot(path=os.path.join(HERE, "cheque_stage1_trap.png"), full_page=True)

        # Stage 1 with a stage 1 only answer that fails visible: tray stays sealed
        await pg.fill("#code", "def under_twenty(n):\n    return 'three'\n")
        await pg.click("#testBtn")
        res = await pg.text_content("#results")
        check("post tray stays sealed until visible pass", "awkward cheques are waiting" in res)

        # Model answer signs off every stage
        await pg.fill("#code", GOOD)
        for i, n in enumerate([1, 2, 3, 4, 5], start=1):
            await pg.click(f'.dot[data-i="{i}"]')
            await pg.click("#testBtn")
            res = await pg.text_content("#results")
            label = "Extension" if n == 5 else f"Stage {n}"
            check(f"{label} signed off with the model answer", f"{label} signed off" in res)
            if n > 1:
                check(f"{label} earns Mr Pike's seal first time", "Mr Pike's seal!" in res)
        await pg.screenshot(path=os.path.join(HERE, "cheque_signed_off.png"), full_page=True)
        dones = await pg.locator(".dot.done").count()
        check("five stage tabs ticked", dones == 5)
        check("four tabs sealed (stage 1 was caught out)", await pg.locator(".dot.sealed").count() == 4)
        await pg.click('.dot[data-i="1"]'); await pg.click("#testBtn")
        check("stage 1 seal can't be won on a second try", await pg.locator('.dot.sealed[data-i="1"]').count() == 0 and "Mr Pike's seal!" not in await pg.text_content("#results"))

        # Breaking stage 1 to fix stage 3 is caught
        await pg.click('.dot[data-i="3"]')
        await pg.fill("#code", BROKE_STAGE1)
        await pg.click("#testBtn")
        res = await pg.text_content("#results")
        check("broken earlier stage reported", "This stage passed before" in res and "under_twenty(0)" in res)
        check("alarm banner at the top", (await pg.text_content("#results .alarm")).startswith("Careful: stage 1"))
        await pg.screenshot(path=os.path.join(HERE, "cheque_broke_stage1.png"), full_page=True)

        # Tab key indents, Enter keeps indentation after a colon
        await pg.fill("#code", "")
        await pg.click("#code")
        await pg.keyboard.type("def f(n):")
        await pg.keyboard.press("Enter")
        await pg.keyboard.type("return n")
        v = await pg.input_value("#code")
        check("Enter indents after a colon", v == "def f(n):\n    return n")

        # Progress and code survive a reload
        await pg.fill("#code", GOOD)
        await pg.reload()
        await pg.wait_for_selector("#testBtn:not([disabled])", state="attached", timeout=60000)
        saved = json.loads(await pg.evaluate("localStorage.getItem('mr-cheque-printer-v1')"))
        check("code and progress kept after reload", (await pg.input_value("#code")) == GOOD and saved["done"].get("4"))

        # Finish page
        await pg.click('.dot[data-i="6"]')
        check("finish page shows PAID", "PAID" in await pg.text_content("#card"))
        check("finish badge has a label", "UNDEFINED" not in (await pg.text_content("#card")).upper())
        check("finish page counts 4 of 5 seals", "Mr Pike's seals: 4 of 5" in await pg.text_content("#card"))
        await pg.screenshot(path=os.path.join(HERE, "cheque_finish.png"), full_page=True)

        # Phone width
        await pg.set_viewport_size({"width": 390, "height": 844})
        await pg.click('.dot[data-i="2"]')
        await pg.screenshot(path=os.path.join(HERE, "cheque_phone.png"), full_page=True)
        wide = await pg.evaluate("document.documentElement.scrollWidth <= window.innerWidth + 1")
        check("no sideways scroll on a phone", wide)

        check("no page errors " + str(errs), not errs)
        check("no requests outside the site " + str(outside[:3]), not outside)
        await br.close()
    print("problems:", problems)
    return problems


if __name__ == "__main__":
    sys.exit(1 if asyncio.run(main(serve())) else 0)
