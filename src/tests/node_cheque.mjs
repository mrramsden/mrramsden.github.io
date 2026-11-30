// Runs the Cheque Printer tests in real Pyodide 0.26.4, the same Python the page uses.
//   cd src/tests && node node_cheque.mjs
import { loadPyodide } from "pyodide";
import { readFileSync } from "fs";

const dir = new URL("../cheque/", import.meta.url);
const py = await loadPyodide();
for (const f of ["cheque_engine.py", "solutions_cheque.py", "test_cheque.py"]) {
  py.FS.writeFile("/home/pyodide/" + f, readFileSync(new URL(f, dir), "utf8"));
}
let out = "";
py.setStdout({ batched: (s) => { out += s + "\n"; } });
try {
  await py.runPythonAsync(`
import sys
sys.path.insert(0, "/home/pyodide")
__file__ = "/home/pyodide/test_cheque.py"
try:
    exec(open(__file__).read(), {"__name__": "__main__", "__file__": __file__})
except SystemExit:
    pass
`);
} catch (e) { out += "CRASH " + e; }
console.log("Pyodide", py.version);
console.log(out.trim());
process.exit(/problems: 0$/m.test(out) ? 0 : 1);
