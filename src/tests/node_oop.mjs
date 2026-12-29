// Runs every Monster Workshop check, example and answer in real Pyodide 0.26.4, the same Python the page uses.
// From src/tests: npm install pyodide@0.26.4 && node node_oop.mjs   -> expect "problems: 0"
import { loadPyodide } from "pyodide";
import fs from "fs";
import path from "path";
const SRC = path.join(path.dirname(new URL(import.meta.url).pathname), "..");
const py = await loadPyodide();
py.registerJsModule("rt_js", { get_input: () => Promise.reject(new Error("real input in test")) });
py.FS.mkdir("/home/pyodide/fake");
for (const f of ["runtime_v2.py", "oop_runtime.py", "oop_content.py", "oop_exam.py", "solutions_oop.py", "test_oop.py"])
  py.FS.writeFile("/home/pyodide/" + f, fs.readFileSync(path.join(SRC, f), "utf8"));
await py.runPythonAsync(`
import sys
sys.path.insert(0, "/home/pyodide")
print(sys.version)
import oop_runtime, test_oop
await test_oop.run_all(oop_runtime.load())
`);
