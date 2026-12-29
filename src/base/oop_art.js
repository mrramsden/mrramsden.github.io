/* ---- pictures: the monsters and the blueprint they are built from */
function monsterSVG(kind, w){
  const c = {plan: ["none", "#8CCBF5"], grub: ["#4FA98C", "#1d5b48"], fang: ["#E39A3B", "#7a4708"], dragon: ["#CB5548", "#6b1f18"], ghost: ["#DCE9F7", "#5B8DBE"]}[kind];
  const plan = kind === "plan", fill = c[0], st = c[1];
  const line = `stroke="${st}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"${plan ? ' stroke-dasharray="6 5"' : ""}`;
  const body = kind === "ghost" ? "M22 92V48a28 28 0 0 1 56 0v44l-9-8-9 8-10-8-10 8-9-8z" : "M20 90c-4-30 0-62 30-62s34 32 30 62z";
  const extra = kind === "dragon" ? `<path d="M21 62C4 52 2 38 6 28c6 6 14 8 20 14zM79 62c17-10 19-24 15-34-6 6-14 8-20 14z" fill="#A53E33" ${line}/>` : "";
  const horns = kind === "ghost" ? "" : `<path d="M30 36l-6-18 16 11zM70 36l6-18-16 11z" fill="${plan ? "none" : "#F3E3C3"}" ${line}/>`;
  const feet = kind === "ghost" ? "" : `<path d="M30 90v6h12v-6M58 90v6h12v-6" fill="${fill}" ${line}/>`;
  const eye = plan ? `<circle cx="40" cy="52" r="6" fill="none" ${line}/><circle cx="60" cy="52" r="6" fill="none" ${line}/>`
    : `<circle cx="40" cy="52" r="7" fill="#fff"/><circle cx="60" cy="52" r="7" fill="#fff"/><circle cx="41" cy="53" r="3.2" fill="#0B1F3A"/><circle cx="59" cy="53" r="3.2" fill="#0B1F3A"/>`;
  const mouth = kind === "ghost" ? `<ellipse cx="50" cy="69" rx="5" ry="7" fill="#5B8DBE"/>` : `<path d="M37 68q13 11 26 0" fill="none" ${line}/>` + (plan ? "" : `<path d="M42 70l3 6 3-4.6zM52 72l3 5 3-6z" fill="#fff"/>`);
  return `<svg viewBox="0 0 100 100" width="${w}" height="${w}" aria-hidden="true">${extra}${horns}${feet}<path d="${body}" fill="${fill}" ${line}/>${eye}${mouth}</svg>`;
}
function heroArt(){
  const lab = (kind, t, s) => `<figure>${monsterSVG(kind, 92)}<figcaption>${t}<small>${s}</small></figcaption></figure>`;
  return `<div class="heroart"><div class="plan">${monsterSVG("plan", 150)}<span>class Monster</span></div>
    <svg class="harrow" viewBox="0 0 60 40" aria-hidden="true"><path d="M4 20h46M38 8l14 12-14 12" fill="none" stroke="#F2A541" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>
    <div class="made">${lab("grub", "grub", "Monster")}${lab("fang", "fang", "Monster")}${lab("dragon", "ember", "Dragon")}${lab("ghost", "mist", "Ghost")}</div></div>`;
}
/* class and object boxes for "what exists now" */
function clsBox(c){
  return `<div class="cls"><b>${esc(c.name)}</b>${c.attrs.length || c.methods.length ? `<ul>${c.attrs.map(a => `<li>${esc(a)}</li>`).join("")}</ul><ul>${c.methods.map(a => `<li>${esc(a)}</li>`).join("")}</ul>` : `<i>empty</i>`}</div>`;
}
function diagram(d){
  const top = d.classes.filter(c => !c.parent), kids = d.classes.filter(c => c.parent);
  return `<figure class="dia"><div class="diarow"><div class="fam"><span class="dlab">${kids.length ? "Classes" : "Class"}</span>${top.map(clsBox).join("")}
      ${kids.length ? `<svg class="up" viewBox="0 0 24 34" aria-hidden="true"><path d="M12 33V14" stroke="#13315C" stroke-width="2.4"/><path d="M12 2l8 12H4z" fill="#fff" stroke="#13315C" stroke-width="2.2" stroke-linejoin="round"/></svg><div class="kids">${kids.map(clsBox).join("")}</div>` : ""}</div>
    ${d.objs.length ? `<div class="objs"><span class="dlab">Objects</span>${d.objs.map(o => `<div class="objb"><b>${esc(o[0])} <small>${esc(o[1])}</small></b>${Object.keys(o[2]).map(k => `<div><span>${esc(k)}</span><code>${esc(o[2][k])}</code></div>`).join("")}</div>`).join("")}</div>` : ""}</div>
    <figcaption>${esc(d.cap)}</figcaption></figure>`;
}
/* the diagram for exam question 8 */
function umlFigure(){
  const box = (x, y, w, name, at, me) => { const h1 = 28, l = 21, h = h1 + 10 + at.length * l + 10 + me.length * l; let s = `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="#fff" stroke="#13315C" stroke-width="2"/><path d="M${x} ${y + h1}h${w}M${x} ${y + h1 + 10 + at.length * l}h${w}" stroke="#13315C" stroke-width="1.5"/><text x="${x + w / 2}" y="${y + 20}" text-anchor="middle" font-weight="700">${name}</text>`;
    at.forEach((t, i) => s += `<text x="${x + 10}" y="${y + h1 + 21 + i * l}">${t}</text>`); me.forEach((t, i) => s += `<text x="${x + 10}" y="${y + h1 + 31 + (at.length + i) * l}">${t}</text>`); return s; };
  return `<div class="umlwrap"><svg class="uml" viewBox="0 0 620 262" role="img" aria-label="Class diagram. Marina is joined to Boat by a line with a white diamond at the Marina end. An arrow points from MotorBoat to Boat. Marina has private attribute Boats and public method AddBoat. Boat has private attribute Name, protected attribute Seats and public method CalculateCost. MotorBoat has private attribute Power and public method CalculateCost.">
    ${box(10, 20, 190, "Marina", ["- Boats"], ["+ AddBoat()"])}${box(390, 10, 220, "Boat", ["- Name", "# Seats"], ["+ CalculateCost()"])}${box(390, 164, 220, "MotorBoat", ["- Power"], ["+ CalculateCost()"])}
    <path d="M200 60l13-8 13 8-13 8z" fill="#fff" stroke="#13315C" stroke-width="2"/><path d="M226 60H390" stroke="#13315C" stroke-width="2"/>
    <path d="M500 164V135" stroke="#13315C" stroke-width="2"/><path d="M500 121l9 14h-18z" fill="#fff" stroke="#13315C" stroke-width="2"/></svg></div>`;
}
