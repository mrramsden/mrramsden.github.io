/* ---- The Monster Workshop: pages. State, runner and pictures come from pack_app.js, runner_patch.py and oop_art.js */
const page = document.getElementById("page");
const BY = Object.fromEntries(TOPICS.map(t => [t.id, t]));
const SECTIONS = ["home", ...TOPICS.map(t => t.id), "finished", "boards", "exam", "glossary"];
const go = id => { if (location.hash === "#" + id) route(); else location.hash = id; };
const doneT = t => !!S.checked[t.id];
const badge = b => `<span class="bd ${b.toLowerCase()}">${b}</span>`;

function boardNotes(t){
  return `<div class="boards2"><div class="bn"><h3>${badge("OCR")} H446</h3>${t.ocr}</div><div class="bn"><h3>${badge("AQA")} 7517</h3>${t.aqa}</div></div>`;
}

function renderHome(){
  const n = TOPICS.filter(doneT).length, next = TOPICS.find(t => !doneT(t));
  page.innerHTML = `<section class="hero oophero"><div><h1>The Monster Workshop</h1>
      <p>Object-oriented programming from scratch, one word at a time. You need to know functions, lists and loops. You don't need to know anything about classes.</p>
      <button class="btn amber" data-go="${next ? next.id : "exam"}">${n === 0 ? "Start with topic 1" : next ? `Carry on: ${next.title}` : "All ten done. Try the exam questions"} &rarr;</button></div>${heroArt()}</section>
  <section class="card"><h2 class="sec">Ten words, one program</h2>
    <p>You'll start with an empty <code>Monster</code> class and add one idea at a time. By topic 10 you'll have built a room full of monsters. Each topic has a plain explanation, code to run and change, a prediction, and a task that checks itself.</p>
    <p class="tcount">${IC.check} Tasks passed: ${n} of ${TOPICS.length}</p></section>
  <div class="grid">${TOPICS.map((t, i) => `<button class="topic card c-${t.colour}" data-go="${t.id}"><span class="tnum">${i + 1}</span>
      <span class="tbody"><span class="ttitle">${esc(t.title)}</span><span class="ttag">${esc(t.tag)}</span>
      <span class="pips"><span class="pip ${S.predict[t.id] !== undefined ? "on" : ""}">${S.predict[t.id] !== undefined ? IC.tick : ""}<b>Predict</b></span><span class="pip ${doneT(t) ? "on" : ""}">${doneT(t) ? IC.tick : ""}<b>Task</b></span></span></span></button>`).join("")}</div>
  <div class="grid">
    ${[["finished", "The finished program", "All ten ideas in one place, and a matching challenge."], ["boards", "OCR and AQA", "How the two exam boards word and test OOP, and what only AQA needs."], ["exam", "Exam questions", `${QUESTIONS.length} questions, 50 marks. The coding ones check themselves.`], ["glossary", "Glossary", "Every term on one page, ready to print."]]
      .map(x => `<button class="topic card" data-go="${x[0]}"><span class="tbody"><span class="ttitle">${x[1]}</span><span class="ttag">${x[2]}</span></span></button>`).join("")}</div>`;
}

function dots(id){
  return `<nav class="dots" aria-label="Topics">${TOPICS.map((t, i) => `<button class="dot ${t.id === id ? "current" : ""} ${doneT(t) ? "done-B" : ""}" data-go="${t.id}" title="${esc(t.title)}${doneT(t) ? " (task passed)" : ""}" aria-label="Topic ${i + 1}: ${esc(t.title)}"${t.id === id ? ' aria-current="page"' : ""}>${i + 1}</button>`).join("")}</nav>`;
}

function renderTopic(t){
  const i = TOPICS.indexOf(t), prev = TOPICS[i - 1], next = TOPICS[i + 1];
  page.innerHTML = `${dots(t.id)}
  <section class="thead card c-${t.colour}"><span class="tnum big">${i + 1}</span><div><h1>${esc(t.title)}</h1><p class="ttag">${esc(t.tag)}</p></div></section>
  <section class="card step"><h2><span class="sn">1</span>What it means</h2>
    <div class="means"><div class="learn">${t.plain}<p class="also"><b>Other words for it.</b> ${t.also}</p></div>${diagram(t.diagram)}</div></section>
  <section class="card step"><h2><span class="sn">2</span>See it, then change it</h2>
    <p class="note">${IC.bulb} <span>${esc(t.note)}</span></p><div class="slot" id="exslot"></div>
    <h3 class="sub">Try these changes</h3><ul class="changes">${t.change.map(c => `<li>${c}</li>`).join("")}</ul></section>
  <section class="card step"><h2><span class="sn">3</span>Predict first</h2><div id="pred"></div></section>
  <section class="card step"><h2><span class="sn">4</span>Your task <span id="tdone">${doneT(t) ? `<span class="passed">${IC.tick} Passed</span>` : ""}</span></h2>
    ${t.task.html}<div class="slot" id="taskslot"></div><div class="hints" id="hints"></div></section>
  <section class="card step"><h2><span class="sn">5</span>In the exam</h2>
    <p class="define"><b>A definition to learn</b>${esc(t.define)}</p>${boardNotes(t)}</section>
  <div class="endnav"><button class="btn ghost" data-go="${prev ? prev.id : "home"}">&larr; ${prev ? esc(prev.title) : "All topics"}</button><button class="btn primary" data-go="${next ? next.id : "finished"}">Next: ${next ? esc(next.title) : "the finished program"} &rarr;</button></div>`;
  page.querySelector("#exslot").appendChild(makeRunner(t.id + "_ex", t.example, "Example"));
  page.querySelector("#taskslot").appendChild(makeRunner(t.id, t.task.starter, "Your task", false, {check: t.task.check, onPass: () => {
    page.querySelector("#tdone").innerHTML = `<span class="passed">${IC.tick} Passed</span>`;
    page.querySelector(".dots").outerHTML = dots(t.id);
  }}));
  buildPredict(t, page.querySelector("#pred"));
  buildHints(t, page.querySelector("#hints"));
}

function buildPredict(t, box){
  const p = t.predict;
  function draw(){
    const a = S.predict[t.id];
    box.innerHTML = `<p class="qtext"><b>${esc(p.q)}</b></p>${codeBlock(p.code, "small")}
      <div class="opts">${p.o.map((o, i) => `<button class="opt ${a === undefined ? "" : i === p.a ? "right" : i === a ? "wrong" : ""}" data-o="${i}" ${a !== undefined ? "disabled" : ""}>${esc(o)}</button>`).join("")}</div>
      ${a !== undefined ? `<div class="msg ${a === p.a ? "pass" : "warn"}"><strong>${a === p.a ? IC.tick + " Yes!" : "Not quite."}</strong>${esc(p.e)}</div><p><button class="linkbtn again">Try again</button></p><details class="runit"><summary>Run it and see</summary><div class="slot"></div></details>` : ""}`;
    box.querySelectorAll(".opt").forEach(b => b.addEventListener("click", () => { S.predict[t.id] = +b.dataset.o; save(); draw(); }));
    const ag = box.querySelector(".again"); if (ag) ag.addEventListener("click", () => { delete S.predict[t.id]; save(); draw(); });
    const d = box.querySelector(".runit");
    if (d) d.addEventListener("toggle", () => { const s = d.querySelector(".slot"); if (d.open && !s.firstChild) s.appendChild(makeRunner(t.id + "_pr", p.code, "Predict code")); });
  }
  draw();
}

function buildHints(t, box){
  let n = 0;
  const all = [...t.task.hints.map((h, i) => `<b>Hint ${i + 1}.</b> ${h}`), `<b>A worked answer.</b> Read it through, then close it and write your own. ${codeBlock(t.task.answer, "small")}`];
  function draw(){
    box.innerHTML = (n < all.length ? `<button class="hintbtn">${IC.bulb} ${n < t.task.hints.length ? "Show hint " + (n + 1) : "Show a worked answer"}</button>` : `<button class="linkbtn hidehints">Hide the hints and answer</button>`) + all.slice(0, n).map(h => `<div class="hint">${h}</div>`).join("");
    const b = box.querySelector(".hintbtn"); if (b) b.addEventListener("click", () => { n++; draw(); });
    const h = box.querySelector(".hidehints"); if (h) h.addEventListener("click", () => { n = 0; draw(); });
  }
  draw();
}

function renderFinished(){
  page.innerHTML = `${dots("")}<section class="thead card c-blue"><div><h1>The finished program</h1><p class="ttag">Everything you built, in one place. Run it, read it, then break it and fix it.</p></div></section>
  <section class="card"><div class="slot" id="full"></div>
    <h3 class="sub">Take it further</h3><p>There's no auto-check for these. Test them yourself.</p><ul class="changes">
    <li>Add a <code>Slime</code> whose <code>attack</code> returns 1, and put it in the lair. You shouldn't need to touch <code>Room</code>.</li>
    <li>Give <code>Monster</code> an <code>is_defeated()</code> method that returns True when health is 0. Then make <code>total_attack</code> skip any defeated monsters.</li>
    <li>Write a <code>Hero</code> class. Does a hero belong under <code>Monster</code>, or would it be better to make a new parent class, <code>Character</code>, for both of them?</li></ul></section>
  <section class="card step"><h2>Spot the term</h2><p>Each of these is an example of one of the ten ideas, and each idea is used once. Match them up, then check.</p>
    <div class="ttable"><table class="spot"><thead><tr><th>In the program</th><th>It's an example of...</th></tr></thead><tbody>${SPOT.map((s, i) => `<tr data-i="${i}"><td><code>${esc(s[0])}</code> <small>${esc(s[1])}</small><div class="why" hidden></div></td><td><select id="spot-${i}" aria-label="Term for ${esc(s[0])}"><option value="">Choose</option>${TERMS.map(t => `<option ${S.spot[i] === t ? "selected" : ""}>${t}</option>`).join("")}</select></td></tr>`).join("")}</tbody></table></div>
    <p class="pact"><button class="btn primary" id="spotcheck">${IC.check} Check</button><span id="spotmsg" aria-live="polite"></span></p></section>
  <div class="endnav"><button class="btn ghost" data-go="poly">&larr; Polymorphism</button><button class="btn primary" data-go="boards">Next: OCR and AQA &rarr;</button></div>`;
  page.querySelector("#full").appendChild(makeRunner("full", FULL, "The whole program"));
  page.querySelectorAll(".spot select").forEach((s, i) => s.addEventListener("change", () => { S.spot[i] = s.value; save(); const tr = s.closest("tr"); tr.className = ""; tr.querySelector(".why").hidden = true; }));
  page.querySelector("#spotcheck").addEventListener("click", () => {
    let right = 0, blank = 0;
    page.querySelectorAll(".spot tbody tr").forEach((tr, i) => {
      const v = tr.querySelector("select").value, ok = v === SPOT[i][2], why = tr.querySelector(".why");
      right += ok; blank += !v; tr.className = !v ? "" : ok ? "yes" : "no"; why.hidden = !ok; why.textContent = ok ? SPOT[i][3] : "";
    });
    page.querySelector("#spotmsg").innerHTML = right === SPOT.length ? `<b>${IC.tick} All ten. You can speak OOP.</b>` : `<b>${right} of ${SPOT.length} right.</b> ${blank ? "Some are still blank. " : ""}Fix the red ones and check again.`;
  });
}

function renderBoards(){
  page.innerHTML = `${dots("")}<section class="thead card c-purple"><div><h1>OCR and AQA</h1><p class="ttag">The ideas are the same. The words, and what you're asked to do with them, are not.</p>
    <p class="aims">Checked against the OCR H446 specification (version 3.0) and the AQA 7517 specification (version 1.6).</p></div></section>
  <section class="card"><h2 class="sec">Side by side</h2><div class="ttable"><table class="cmp"><thead><tr><th></th><th>OCR H446</th><th>AQA 7517</th></tr></thead><tbody>${COMPARE.map(r => `<tr><th scope="row">${r[0]}</th><td data-l="OCR">${r[1]}</td><td data-l="AQA">${r[2]}</td></tr>`).join("")}</tbody></table></div></section>
  <section class="card"><h2 class="sec">${badge("AQA")} Extra ideas AQA needs</h2><p>If you're taking OCR you can skip these, though they won't hurt.</p><dl class="extra">${AQA_ONLY.map(r => `<div><dt>${r[0]}</dt><dd>${r[1]}</dd></div>`).join("")}</dl>
    <h3 class="sub">Abstract, virtual and static in Python</h3><p>Run this, then remove the <code>#</code> from the last line. An abstract class can't be instantiated.</p><div class="slot" id="exslot"></div></section>
  <section class="card"><h2 class="sec">Where marks get lost</h2><p>These come up in the exam boards' own reports and mark schemes.</p><div class="ttable"><table class="cmp"><thead><tr><th>Topic</th><th>The slip</th><th>Seen in</th></tr></thead><tbody>${SLIPS.map(r => `<tr><th scope="row">${r[0]}</th><td data-l="Slip">${r[1]}</td><td data-l="Seen in">${r[2]}</td></tr>`).join("")}</tbody></table></div></section>
  <div class="endnav"><button class="btn ghost" data-go="finished">&larr; The finished program</button><button class="btn primary" data-go="exam">Next: exam questions &rarr;</button></div>`;
  page.querySelector("#exslot").appendChild(makeRunner("aqa_ex", EXTRA_CODE, "AQA extras"));
}

function qScore(q){
  const e = S.exam[q.id] || {};
  return q.levels ? (e.mark || 0) : Math.min(q.marks, (e.ticks || []).length);
}
function renderExam(){
  const f = S.exam.filter || "All", list = QUESTIONS.filter(q => f === "All" || q.boards.includes(f));
  page.innerHTML = `${dots("")}<section class="thead card c-amber"><div><h1>Exam-style questions</h1><p class="ttag">Answer first, then open the mark scheme and mark yourself honestly.</p>
    <p class="aims">These are original questions in the style of the papers, about a boat hire company. OCR students: write the coded answers in Python here, then compare them with the pseudocode.</p>
    <p class="filter" role="group" aria-label="Exam board">${["All", "OCR", "AQA"].map(b => `<button data-f="${b}" aria-pressed="${b === f}">${b === "All" ? "All questions" : b}</button>`).join("")}<b id="total"></b></p></div></section>
    ${list.map(q => `<section class="card examq" id="card-${q.id}" data-q="${q.id}"><h2>Question ${QUESTIONS.indexOf(q) + 1} ${q.boards.map(badge).join(" ")}<small>[${q.marks} mark${q.marks > 1 ? "s" : ""}]</small></h2><div class="learn">${q.q}${q.figure ? umlFigure() : ""}${q.code ? codeBlock(q.code, "small") : ""}${q.after || ""}</div>
      ${q.check ? `<div class="slot"></div>` : `<label class="ans" for="ans-${q.id}">Your answer</label><textarea class="ansbox" id="ans-${q.id}" rows="${Math.min(12, q.marks + 3)}" spellcheck="true"></textarea>`}
      <div class="msbox"></div></section>`).join("")}
  <div class="endnav"><button class="btn ghost" data-go="boards">&larr; OCR and AQA</button><button class="btn primary" data-go="glossary">Glossary &rarr;</button></div>`;
  const total = () => { page.querySelector("#total").textContent = `Your marks: ${list.reduce((a, q) => a + qScore(q), 0)} of ${list.reduce((a, q) => a + q.marks, 0)}`; };
  page.querySelectorAll("[data-f]").forEach(b => b.addEventListener("click", () => { S.exam.filter = b.dataset.f; save(); renderExam(); }));
  list.forEach(q => {
    const card = page.querySelector("#card-" + q.id), ms = card.querySelector(".msbox");
    const st = () => S.exam[q.id] = S.exam[q.id] || {};
    if (q.check) card.querySelector(".slot").appendChild(makeRunner(q.id, q.starter, "Your answer", false, {check: q.check}));
    else { const ta = card.querySelector("textarea"); ta.value = (S.exam[q.id] || {}).ans || ""; ta.addEventListener("input", () => { st().ans = ta.value; save(); }); }
    function draw(){
      const e = S.exam[q.id] || {};
      if (!e.open) { ms.innerHTML = `<button class="btn ghost show">Show the mark scheme</button>`; ms.firstChild.addEventListener("click", () => { st().open = true; save(); draw(); }); return; }
      ms.innerHTML = `<div class="ms"><h3>Mark scheme</h3>${q.levels ? `<ul>${q.ms.map(m => `<li>${m}</li>`).join("")}</ul><ul class="bands">${q.bands.map(m => `<li>${m}</li>`).join("")}</ul><label for="lv-${q.id}">My mark <select id="lv-${q.id}">${[...Array(q.marks + 1).keys()].map(n => `<option ${n === (e.mark || 0) ? "selected" : ""}>${n}</option>`).join("")}</select></label>`
        : `<p>Tick each point you made${q.ms.length > q.marks ? ` (up to ${q.marks})` : ""}.</p><ul class="steps">${q.ms.map((m, i) => `<li><label><input type="checkbox" id="mk-${q.id}-${i}" data-m="${i}" ${(e.ticks || []).includes(i) ? "checked" : ""}><span>${esc(m)}</span></label></li>`).join("")}</ul>`}
        ${q.model ? `<h4>In OCR pseudocode</h4>${codeBlock(q.model, "small")}` : ""}${q.py ? `<h4>In Python</h4>${codeBlock(q.py, "small")}` : ""}<p class="note">${IC.bulb} <span>${q.tip}</span></p><p><b class="sc">${qScore(q)} of ${q.marks}</b> <button class="linkbtn hide">Hide the mark scheme</button></p></div>`;
      ms.querySelectorAll("[data-m]").forEach(c => c.addEventListener("change", () => { st().ticks = [...ms.querySelectorAll("[data-m]:checked")].map(x => +x.dataset.m); save(); ms.querySelector(".sc").textContent = `${qScore(q)} of ${q.marks}`; total(); }));
      const lv = ms.querySelector("select"); if (lv) lv.addEventListener("change", () => { st().mark = +lv.value; save(); ms.querySelector(".sc").textContent = `${qScore(q)} of ${q.marks}`; total(); });
      ms.querySelector(".hide").addEventListener("click", () => { st().open = false; save(); draw(); });
    }
    draw();
  });
  total();
}

function renderGlossary(){
  let framed = false; try { framed = window.self !== window.top; } catch (e) { framed = true; }
  page.innerHTML = `<section class="card gloss"><div class="ghead"><h1>OOP glossary</h1>${framed ? "" : `<button class="btn primary" id="print">Print this page</button>`}</div>
    <div class="ttable"><table class="glos"><thead><tr><th>Term</th><th>What it means</th><th>Python</th><th>OCR pseudocode</th></tr></thead><tbody>${GLOSSARY.map(r => `<tr><th scope="row">${esc(r[0])}</th><td>${esc(r[1])}</td><td data-l="Python"><code>${esc(r[2])}</code></td><td data-l="OCR"><code>${esc(r[3])}</code></td></tr>`).join("")}</tbody></table></div>
    <h2>${badge("AQA")} AQA only</h2><dl class="gaqa">${GLOSSARY_AQA.map(r => `<div><dt>${esc(r[0])}</dt><dd>${esc(r[1])}</dd></div>`).join("")}</dl></section>
  <div class="endnav"><button class="btn ghost" data-go="exam">&larr; Exam questions</button><button class="btn primary" data-go="home">All topics</button></div>`;
  const p = page.querySelector("#print"); if (p) p.addEventListener("click", () => window.print());
}

document.addEventListener("click", e => { const b = e.target.closest("[data-go]"); if (b) go(b.dataset.go); });
function route(){
  if (active) active.stop();
  let id = location.hash.slice(1); if (!SECTIONS.includes(id)) id = "home";
  document.querySelectorAll(".nav [data-go]").forEach(b => b.classList.toggle("on", b.dataset.go === id));
  if (BY[id]) renderTopic(BY[id]);
  else ({home: renderHome, finished: renderFinished, boards: renderBoards, exam: renderExam, glossary: renderGlossary})[id]();
  document.title = (id === "home" ? "" : (BY[id] ? BY[id].title : {finished: "The finished program", boards: "OCR and AQA", exam: "Exam questions", glossary: "Glossary"}[id]) + ": ") + "The Monster Workshop";
  window.scrollTo(0, 0);
}
window.addEventListener("hashchange", route);
const rs = document.getElementById("resetall");
rs.addEventListener("click", () => {
  if (rs.dataset.c) { S = fresh(); save(); delete rs.dataset.c; rs.textContent = "Start again"; go("home"); if (location.hash === "#home" || !location.hash) route(); }
  else { rs.dataset.c = 1; rs.textContent = "Sure? Click again"; setTimeout(() => { delete rs.dataset.c; rs.textContent = "Start again"; }, 4000); }
});
route();
