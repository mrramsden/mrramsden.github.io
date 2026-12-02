// Runs every Neko Neko Cafe: Christmas Rush check in real Pyodide 0.26.4, the same Python the page uses.
// From src/tests: npm install pyodide@0.26.4 && node node_xmas.mjs   -> expect "problems: 0"
import { loadPyodide } from "pyodide";
import fs from "fs";
import path from "path";
const SRC = path.join(path.dirname(new URL(import.meta.url).pathname), "..");
const py = await loadPyodide();
py.registerJsModule("rt_js", { get_input: () => Promise.reject(new Error("real input in test")) });
for (const f of ["runtime_v2.py", "xmas_content.py", "solutions_xmas.py"])
  py.FS.writeFile("/home/pyodide/" + f, fs.readFileSync(path.join(SRC, f), "utf8"));
const t0 = Date.now();
await py.runPythonAsync(`
import sys, json, time
sys.path.insert(0, "/home/pyodide")
print(sys.version)
import runtime_v2 as rt
from xmas_content import CARDS
from solutions_xmas import GOOD, BAD
problems, ran, slowest = 0, 0, (0, "")
for c in CARDS:
    specs = [(c["id"], c["check"])]
    if "check" in c["ext"]:
        specs.append((c["id"] + "+ext", c["ext"]["check"]))
    for key, spec in specs:
        for code in GOOD[key] + [c["hints"][-1]["code"]] * (key == c["id"]):
            t = time.time()
            r = json.loads(await rt.check(code, json.dumps(spec))); ran += 1
            slowest = max(slowest, (time.time() - t, key))
            if r["type"] != "pass": problems += 1; print("FAIL GOOD", key, r)
        for code, want in BAD[key]:
            r = json.loads(await rt.check(code, json.dumps(spec))); ran += 1
            if r["type"] == "pass" or want not in r["msg"]: problems += 1; print("FAIL BAD", key, want, r)
print("checks:", sum(1 + ("check" in c["ext"]) for c in CARDS), "cases run:", ran, f"slowest: {slowest[1]} {slowest[0]:.2f}s")
print("problems:", problems)
`);
console.log("total seconds", (Date.now() - t0) / 1000);
