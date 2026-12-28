// Search. On the front page it also finds jobs that are wanted but not tested yet.
const q = document.querySelector("#q");
if (q) {
  const rows = [...document.querySelectorAll("li[data-find]")], $ = (s) => document.querySelector(s);
  const go = () => {
    const words = q.value.toLowerCase().split(/\s+/).filter(Boolean); let picks = 0, todo = 0;
    for (const r of rows) {
      const wanted = r.closest("#todo"), hit = words.every((w) => r.dataset.find.includes(w)) && !(wanted && !words.length);
      r.hidden = !hit; if (hit) wanted ? todo++ : picks++;
    }
    for (const a of document.querySelectorAll(".area")) a.hidden = !a.querySelector("li:not([hidden])");
    if ($("#todo")) { $("#todo").hidden = !todo; $("#rest").hidden = words.length > 0; }
    $("#none").hidden = picks + todo > 0;
  };
  q.value = new URLSearchParams(location.search).get("q") ?? q.value;
  q.addEventListener("input", go); go();
}

// The side-by-side viewer on each test page. The choice lives in the address, so a comparison can be linked to.
const data = document.querySelector("#viewer");
if (data) {
  const d = JSON.parse(data.textContent), $ = (id) => document.getElementById(id), sel = { file: $("file"), a: $("a"), b: $("b") };
  const el = (tag, props) => Object.assign(document.createElement(tag), props);
  const cache = {};
  async function show(pane, item, title) {
    pane.replaceChildren(); pane.scrollTop = 0;
    if (!item) return pane.append(el("p", { textContent: "No output for this file." }));
    if (item.note) return pane.append(el("p", { textContent: item.note }));
    if (item.kind === "images") return pane.append(...item.src.map((s, i) => el("img", { src: s, loading: "lazy", alt: item.src.length > 1 ? `${title}, ${s.split("/").pop()}` : title, className: item.cut ? "cut" : "" })));
    if (item.kind === "page") {   // test pages come from anyone, so they are shown with scripts off and cut off from this site
      const frame = el("iframe", { title, sandbox: "" }); pane.append(frame);
      try { frame.srcdoc = await (await fetch(item.src)).text(); } catch { frame.remove(); pane.append(el("p", { textContent: "Couldn't load this file. Try the raw link." })); }
      return;
    }
    const token = (pane.token = {}), pre = el("pre", { textContent: "Loading…" }); pre.tabIndex = 0; pane.append(pre);
    try { cache[item.src] ??= await (await fetch(item.src)).text(); if (pane.token !== token) return;
      const text = cache[item.src]; pre.textContent = text || "(The tool wrote an empty file.)";
      pre.classList.toggle("wide", Math.max(...text.split("\n").map((l) => l.length)) <= 160);   // tables scroll sideways, long prose wraps
    }
    catch { pre.textContent = "Couldn't load this file. Try the raw link."; }
  }
  // Tests that ask questions get one table: the question, the right answer, and what each of the two tools said.
  function table(c) {
    const two = [d.tools[sel.a.value], d.tools[sel.b.value]], names = ["Question", "Right answer", ...two.map((x) => x.name)], t = el("table", { className: "asked" }), row = (tag, cells) => { const tr = el("tr", {}); tr.append(...cells.map((x, i) => { const td = el(tag, {}), box = el("div", {}); td.dataset.name = names[i]; box.append(...[x].flat()); td.append(box); return td; })); return tr; };
    const said = (tool, i) => { const [text, ok] = tool.files[c.id]?.answers?.[i] ?? ["no answer", false]; return [el("b", { className: ok ? "yes" : "no", textContent: ok ? "✓ " : "✗ ", ariaLabel: ok ? "Right: " : "Wrong: " }), text]; };
    const head = el("thead", {}), body = el("tbody", {});
    head.append(row("th", names));
    body.append(...c.rows.map(([q, a, pics], i) => row("td", [pics ? [q, el("br", {}), ...pics.map((s, n) => { const link = el("a", { href: s }); link.append(el("img", { src: s, loading: "lazy", alt: n ? "after" : "before" })); return link; })] : q, a, said(two[0], i), said(two[1], i)])));
    t.append(head, body); $("asked").replaceChildren(t);
  }
  function draw(save) {
    const c = d.cases[sel.file.value];
    $("asked").hidden = !c.rows; $("asked").previousElementSibling.classList.toggle("short", !!c.rows); if (c.rows) table(c);
    if (!c.rows) show($("in"), c.input, "Input");
    for (const s of ["a", "b"]) {
      const t = d.tools[sel[s].value], f = t.files[c.id];
      if (!c.rows) show($("out-" + s), f, t.name); $("raw-" + s).href = f?.raw ?? "#"; $("raw-" + s).hidden = !f?.raw;
    }
    $("raw-in").hidden = !c.input.raw; if (c.input.raw) $("raw-in").href = c.input.raw;
    if (save) history.replaceState(null, "", "#" + new URLSearchParams({ file: c.id, a: d.tools[sel.a.value].id, b: d.tools[sel.b.value].id }));
  }
  function fromHash() {
    const h = new URLSearchParams(location.hash.slice(1)), pick = (list, id) => { const i = list.findIndex((x) => x.id === id); return i < 0 ? null : i; };
    sel.file.value = pick(d.cases, h.get("file")) ?? pick(d.cases, d.start.file) ?? 0;
    sel.a.value = pick(d.tools, h.get("a")) ?? pick(d.tools, d.start.a) ?? 0;
    sel.b.value = pick(d.tools, h.get("b")) ?? pick(d.tools, d.start.b) ?? 1;
    draw(false);
  }
  for (const s of Object.values(sel)) s.addEventListener("change", () => draw(true));
  addEventListener("hashchange", fromHash); fromHash();
}
