/* ---------------- state ---------------- */
const KEY = "nekoChristmasY9.v1";
const fresh = () => ({code: {}, checked: {}, cover: {}, predict: {}, hints: {}, self: {}, name: ""});
let S = fresh();
try { const raw = localStorage.getItem(KEY); if (raw) S = Object.assign(fresh(), JSON.parse(raw)); } catch (e) {}
function save(){ try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} }

function esc(s){ return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;"); }
function fmt(msg){ return esc(msg).replace(/`([^`]+)`/g, "<code>$1</code>"); }
function el(html){ const t = document.createElement("template"); t.innerHTML = html.trim(); return t.content.firstElementChild; }
function refLink(){ return ""; }

const done = id => !!S.checked[id];
const extDone = c => !!(S.checked[c.id + "+ext"] || S.self[c.id]);
const pad = n => String(n).padStart(2, "0");

/* ---------------- toast ---------------- */
let toastTimer;
function toast(msg, bad){
  const t = document.getElementById("toast");
  t.textContent = msg; t.className = "toast" + (bad ? " bad" : ""); t.hidden = false;
  clearTimeout(toastTimer); toastTimer = setTimeout(() => t.hidden = true, 2600);
}
const PRAISE = ["Order up!", "The cats approve.", "Lovely work!", "That hit the spot.", "One for the board!", "Festive and correct."];

/* ---------------- routing ---------------- */
const page = document.getElementById("page");
function stopRunners(){ page.querySelectorAll(".runner").forEach(r => r._stop && r._stop()); }
function route(){
  stopRunners();
  const id = decodeURIComponent(location.hash.slice(1));
  const c = CARDS.find(x => x.id === id);
  if (c) renderCard(c); else renderBoard(id === "certificate");
}
window.addEventListener("hashchange", route);
function go(id){ if (location.hash.slice(1) === id) route(); else location.hash = id; }

/* ---------------- board ---------------- */
function chips(c){ return `<span class="chips">${c.skills.map(s => `<span class="chip">${esc(s)}</span>`).join("")}</span>`; }

function renderBoard(toCert){
  const nDone = CARDS.filter(c => done(c.id)).length, nExt = CARDS.filter(extDone).length;
  page.innerHTML = "";
  page.appendChild(el(`<section class="hero">
    <div class="herocat">${ART.cat}</div>
    <div><p class="eyebrow">Year 9 Python</p><h1>Neko Neko Café <span>Christmas Rush</span></h1>
    <p>It's the busiest week of the year and the cats have their tinsel on. You're the new kitchen crew. Twelve coding jobs across four shifts: Lesson 1 is the morning, Lesson 2 is the afternoon.</p></div>
  </section>`));
  page.appendChild(el(`<div class="howto">
    <div><b>${IC.play} Write and run</b>Type your Python in the box and press Run. Test it with different answers, not just one.</div>
    <div><b>${IC.check} Check my code</b>When you think it works, press Check my code. I'll test it with my own customers, some of them awkward.</div>
    <div><b>${IC.star} Festive extras</b>Pass a job to unlock its festive extra. Stuck? Each job has two hints. Try the first one before the second.</div>
  </div>`));
  page.appendChild(el(`<div class="prog">
    <div><span>Jobs done</span><b>${nDone} <small>of ${CARDS.length}</small></b><span class="bar"><i style="width:${nDone / CARDS.length * 100}%"></i></span></div>
    <div><span>Festive extras</span><b>${nExt} <small>of ${CARDS.length}</small></b><span class="bar gold"><i style="width:${nExt / CARDS.length * 100}%"></i></span></div>
    <p>${progressMessage(nDone)}</p>
  </div>`));
  let n = 0;
  SHIFTS.forEach((sh, si) => {
    const cards = CARDS.filter(c => c.shift === si);
    const sec = el(`<section class="shift s${si}"><div class="shift-head"><span class="lesson">Lesson ${sh.lesson}</span><h2>${esc(sh.name)}</h2><span class="when">${esc(sh.when)}</span>${cards.every(c => done(c.id)) ? `<span class="shiftdone">${IC.tick} Shift complete</span>` : ""}</div><p class="shift-intro">${esc(sh.intro)}</p><div class="jobs"></div></section>`);
    const grid = sec.querySelector(".jobs");
    cards.forEach(c => {
      n++;
      const b = el(`<button class="job${done(c.id) ? " done" : ""}" data-id="${c.id}">
        <span class="jno">#${pad(n)}</span>
        ${done(c.id) ? `<span class="badge tick" title="Job done">${IC.tick}</span>` : ""}${extDone(c) ? `<span class="badge starb" title="Festive extra done">${IC.star}</span>` : ""}
        <span class="jicon">${ART[c.icon]}</span>
        <span class="jtitle">${esc(c.title)}</span>
        <span class="jsum">${esc(c.summary)}</span>${chips(c)}</button>`);
      b.addEventListener("click", () => go(c.id));
      grid.appendChild(b);
    });
    page.appendChild(sec);
  });
  page.appendChild(certificate(nDone, nExt));
  if (toCert) { const cert = page.querySelector(".certwrap"); if (cert) cert.scrollIntoView(); } else window.scrollTo(0, 0);
}

function progressMessage(n){
  if (n === 0) return "Welcome to the kitchen! Start with job 1.";
  if (n < 3) return "Nice start. The kettle approves.";
  if (n < 6) return "The morning rush is in safe hands.";
  if (n < 9) return "Lunch is flying out of the kitchen.";
  if (n < 12) return "Nearly closing time on Christmas Eve. So close!";
  return "Every job done. The cats are very proud of you.";
}

function certificate(nDone, nExt){
  if (nDone < CARDS.length) {
    return el(`<section class="certwrap locked"><div class="lockcert">${IC.lock}<div><b>Staff of the Season certificate</b>Finish all ${CARDS.length} jobs to earn your certificate. ${CARDS.length - nDone} to go.</div></div></section>`);
  }
  const today = new Date().toLocaleDateString("en-GB", {day: "numeric", month: "long", year: "numeric"});
  const w = el(`<section class="certwrap">
    <div class="certctl"><label>Your name for the certificate <input type="text" maxlength="40" value="${esc(S.name)}" placeholder="Type your name"></label>
      <button class="printbtn">${IC.save} Print or save as PDF</button></div>
    <div class="cert">
      <div class="certcat">${ART.cat}</div>
      <p class="certtop">Neko Neko Café</p>
      <h2>Staff of the Season</h2>
      <p>This certifies that</p>
      <p class="certname">${esc(S.name) || "&nbsp;"}</p>
      <p>survived the Christmas Rush, completing all ${CARDS.length} Python jobs<br>and ${nExt} festive extra${nExt === 1 ? "" : "s"}.</p>
      <p class="certskills">print · input · if, elif and else · for and while loops · lists · subroutines</p>
      <p class="certdate">${today}</p>
    </div></section>`);
  const inp = w.querySelector("input");
  inp.addEventListener("input", () => { S.name = inp.value; save(); w.querySelector(".certname").innerHTML = esc(S.name) || "&nbsp;"; });
  w.querySelector(".printbtn").addEventListener("click", () => window.print());
  return w;
}

/* ---------------- one job ---------------- */
function renderCard(c){
  const i = CARDS.indexOf(c), sh = SHIFTS[c.shift];
  page.innerHTML = "";
  page.appendChild(el(`<div class="crumbs"><button class="back">&larr; All jobs</button><span>Job ${i + 1} of ${CARDS.length} · ${esc(sh.name)} · Lesson ${sh.lesson}</span></div>`));
  page.querySelector(".back").addEventListener("click", () => go("board"));
  page.appendChild(el(`<header class="jobhead"><span class="jicon big">${ART[c.icon]}</span><div>
    <p class="eyebrow">Job ${pad(i + 1)}</p><h1>${esc(c.title)}</h1><p>${esc(c.summary)}</p>${chips(c)}</div></header>`));

  if (c.predict) page.appendChild(predictBox(c));

  const job = el(`<section class="panel"><h2>${IC.code} The job</h2>${c.brief}
    <p class="lab">${esc(c.example_label || "Example")}</p><pre class="outbox">${esc(c.example)}</pre>
    <div class="slot"></div><div class="hintbox"></div></section>`);
  job.querySelector(".slot").appendChild(makeRunner(c.id, c.starter, "Your code", false, {
    check: c.check,
    onPass(){ toast(PRAISE[Math.floor(Math.random() * PRAISE.length)]); const old = page.querySelector(".extpanel"); old.replaceWith(extPanel(c)); }
  }));
  hints(c, job.querySelector(".hintbox"));
  page.appendChild(job);
  page.appendChild(extPanel(c));

  const prev = CARDS[i - 1], next = CARDS[i + 1];
  const nav = el(`<div class="endnav">
    ${prev ? `<button class="prev">&larr; ${esc(prev.title)}</button>` : `<span></span>`}
    ${next ? `<button class="next">${esc(next.title)} &rarr;</button>` : `<button class="next">Back to all jobs &rarr;</button>`}</div>`);
  if (prev) nav.querySelector(".prev").addEventListener("click", () => go(prev.id));
  nav.querySelector(".next").addEventListener("click", () => go(next ? next.id : (CARDS.every(x => done(x.id)) ? "certificate" : "board")));
  page.appendChild(nav);
  window.scrollTo(0, 0);
}

function predictBox(c){
  const p = c.predict;
  const box = el(`<section class="panel predict"><h2>${IC.bulb} Predict first</h2><p>${esc(p.q)} Decide before you run it.</p>${codeBlock(p.code)}<div class="opts"></div><div class="pfeed"></div><div class="tryslot"></div></section>`);
  const opts = box.querySelector(".opts"), feed = box.querySelector(".pfeed");
  function show(){
    const pick = S.predict[c.id];
    opts.innerHTML = "";
    p.o.forEach((o, k) => {
      const b = el(`<button class="opt">${esc(o)}</button>`);
      if (pick !== undefined) { b.disabled = true; if (k === p.a) b.classList.add("right"); else if (k === pick) b.classList.add("wrong"); }
      b.addEventListener("click", () => { S.predict[c.id] = k; save(); show(); });
      opts.appendChild(b);
    });
    if (pick === undefined) { feed.innerHTML = ""; return; }
    feed.innerHTML = `<div class="msg ${pick === p.a ? "pass" : "warn"}"><strong>${pick === p.a ? "Spot on." : "Not quite."}</strong>${esc(p.e)} <button class="linkbtn again">Try again</button></div>`;
    feed.querySelector(".again").addEventListener("click", () => { delete S.predict[c.id]; save(); show(); });
    const slot = box.querySelector(".tryslot");
    if (!slot.firstChild) slot.appendChild(makeRunner(c.id + "+p", p.code, "Run it and see", false, {}));
  }
  show();
  return box;
}

function hints(c, box){
  function show(){
    const n = S.hints[c.id] || 0;
    box.innerHTML = `<div class="hinthead">${IC.bulb} <b>Stuck?</b> Try the first hint before the second.</div><div class="hbtns">
      <button class="hb" data-n="1" ${n >= 1 ? "disabled" : ""}>${n >= 1 ? IC.tick + " Hint 1" : "Hint 1: a nudge"}</button>
      <button class="hb" data-n="2" ${n >= 2 || n < 1 ? "disabled" : ""}>${n >= 2 ? IC.tick + " Hint 2" : "Hint 2: show me how"}</button></div>` +
      c.hints.slice(0, n).map((h, k) => `<div class="hint"><span class="htag">Hint ${k + 1}</span><p>${h.p}</p>${h.code ? codeBlock(h.code) : ""}</div>`).join("");
    box.querySelectorAll(".hb").forEach(b => b.addEventListener("click", () => { S.hints[c.id] = +b.dataset.n; save(); show(); }));
  }
  show();
}

function extPanel(c){
  const x = c.ext;
  if (!done(c.id)) {
    return el(`<section class="panel extpanel locked">${IC.lock}<div><b>Festive extra: ${esc(x.title)}</b>Pass Check my code on the job above to unlock it.</div></section>`);
  }
  const p = el(`<section class="panel extpanel"><h2>${IC.star} Festive extra: ${esc(x.title)}</h2>${x.brief}
    ${x.example ? `<p class="lab">Example</p><pre class="outbox">${esc(x.example)}</pre>` : ""}<div class="slot"></div></section>`);
  const slot = p.querySelector(".slot");
  if (x.self) {
    const b = el(`<button class="selftick${S.self[c.id] ? " on" : ""}">${S.self[c.id] ? IC.tick + " Done and tested" : "I've done it and tested it"}</button>`);
    b.addEventListener("click", () => { S.self[c.id] = !S.self[c.id]; save(); p.replaceWith(extPanel(c)); });
    slot.appendChild(makeRunner(c.id + "+ext", S.code[c.id] || c.starter, "Your festive offer", true, {}));
    slot.appendChild(b);
  } else {
    slot.appendChild(makeRunner(c.id + "+ext", S.code[c.id] || c.starter, "Festive extra", false, {
      check: x.check,
      onPass(){ toast("Festive extra done!"); }
    }));
  }
  return p;
}

/* ---------------- save and load progress files ---------------- */
document.getElementById("saveprog").addEventListener("click", () => {
  const a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob([JSON.stringify({app: "neko-christmas", v: 1, saved: new Date().toISOString(), state: S}, null, 1)], {type: "application/json"}));
  a.download = "neko-christmas-progress.json"; document.body.appendChild(a); a.click();
  setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 1000);
  toast("Progress saved to your Downloads. Keep it somewhere safe for next lesson.");
});
const loader = document.getElementById("loadfile");
document.getElementById("loadprog").addEventListener("click", () => loader.click());
loader.addEventListener("change", () => {
  const f = loader.files[0]; if (!f) return;
  f.text().then(t => {
    const d = JSON.parse(t);
    if (d.app !== "neko-christmas" || !d.state) throw new Error("wrong file");
    S = Object.assign(fresh(), d.state); save(); route();
    toast("Progress loaded. Welcome back to the kitchen!");
  }).catch(() => toast("That doesn't look like a Neko Neko Café progress file.", true)).finally(() => loader.value = "");
});

// route() runs at the end of the page, once makeRunner is defined
