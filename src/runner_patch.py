"""The shared code runner, with indentation guides, live indentation warnings and paste clean-up.
Used by build_pack.py (Python Rescue) and build_xmas.py (Neko Neko Cafe: Christmas Rush).
Import it and use runner_patch.runner (a string of JavaScript)."""
import os
W = os.path.join(os.path.dirname(os.path.abspath(__file__)), "base") + "/"

runner = open(W + "runner_base.js", encoding="utf-8").read()


def rep(old, new):
    global runner
    assert runner.count(old) == 1, old[:70]
    runner = runner.replace(old, new)


rep("""    <div class="ed"><div class="gut" aria-hidden="true"></div><textarea spellcheck="false" autocapitalize="off" autocomplete="off" wrap="off" aria-label="Python code"></textarea></div>""",
    """    <div class="ed"><div class="gut" aria-hidden="true"></div><div class="edwrap"><pre class="guides" aria-hidden="true"></pre><textarea spellcheck="false" autocapitalize="off" autocomplete="off" wrap="off" aria-label="Python code"></textarea></div></div>
    <div class="lint" hidden aria-live="polite"></div>""")
rep("""  const ta = wrap.querySelector("textarea"), gut = wrap.querySelector(".gut"), con = wrap.querySelector(".con"), out = con.querySelector("pre");""",
    """  const ta = wrap.querySelector("textarea"), gut = wrap.querySelector(".gut"), con = wrap.querySelector(".con"), out = con.querySelector("pre");
  const guides = wrap.querySelector(".guides"), lintBox = wrap.querySelector(".lint");""")
rep("""  function layout(){
    const n = ta.value.split("\\n").length;
    gut.innerHTML = Array.from({length: n}, (_, i) => `<div class="${marks[i+1] || ""}">${i+1}</div>`).join("");
    ta.style.height = (Math.max(n, 4) * 22 + 20 + (ta.scrollWidth > ta.clientWidth ? 16 : 0)) + "px";
  }""", """  function layout(){
    const n = ta.value.split("\\n").length;
    const lint = lintIndent(ta.value);
    gut.innerHTML = Array.from({length: n}, (_, i) => `<div class="${marks[i+1] || (lint[i+1] ? "lintmark" : "")}" ${lint[i+1] ? `title="${esc(lint[i+1])}"` : ""}>${i+1}</div>`).join("");
    ta.style.height = (Math.max(n, 4) * 22 + 20 + (ta.scrollWidth > ta.clientWidth ? 16 : 0)) + "px";
    guides.innerHTML = shadeCode(ta.value) + "\\n";
    guides.scrollLeft = ta.scrollLeft;
    const first = Object.keys(lint)[0];
    lintBox.hidden = !first;
    if (first) lintBox.innerHTML = `${IC.indent} <span><b>Indentation check:</b> ${esc(lint[first])}${Object.keys(lint).length > 1 ? ` (and ${Object.keys(lint).length - 1} more amber line${Object.keys(lint).length > 2 ? "s" : ""})` : ""}</span>`;
  }
  ta.addEventListener("scroll", () => { guides.scrollLeft = ta.scrollLeft; });
  ta.addEventListener("paste", e => {
    const text = (e.clipboardData || window.clipboardData).getData("text");
    if (/\\t|[\\u201c\\u201d\\u2018\\u2019]/.test(text)) {
      e.preventDefault();
      insert(text.replace(/\\t/g, "    ").replace(/[\\u201c\\u201d]/g, '"').replace(/[\\u2018\\u2019]/g, "'"));
    }
  });""")
rep("""path through your game. Play again and try to reach""", """path through your program. Run it again and try to reach""")
rep("""You've tried every path in your game. That's proper testing!""", """You've tried every path. That's proper testing!""")

