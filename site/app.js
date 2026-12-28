// Search on the front page.
const q = document.querySelector("#q");
if (q) {
  const rows = [...document.querySelectorAll("tr[data-find]")], none = document.querySelector("#none");
  const go = () => {
    const words = q.value.toLowerCase().split(/\s+/).filter(Boolean); let shown = 0;
    for (const r of rows) { const hit = words.every((w) => r.dataset.find.includes(w)); r.hidden = !hit; shown += hit; }
    none.hidden = shown > 0;
  };
  q.addEventListener("input", go); go();
}

// The side-by-side viewer on each test page. The choice lives in the address, so a comparison can be linked to.
const data = document.querySelector("#data");
if (data) {
  const d = JSON.parse(data.textContent), $ = (id) => document.getElementById(id), sel = { file: $("file"), a: $("a"), b: $("b") };
  const el = (tag, props) => Object.assign(document.createElement(tag), props);
  const cache = {};
  async function show(pane, item, title) {
    pane.replaceChildren(); pane.scrollTop = 0;
    if (!item) return pane.append(el("p", { textContent: "No output for this file." }));
    if (item.note) return pane.append(el("p", { textContent: item.note }));
    if (item.kind === "images") return pane.append(...item.src.map((s, i) => el("img", { src: s, loading: "lazy", alt: `${title}, page ${i + 1}`, className: item.cut ? "cut" : "" })));
    if (item.kind === "page") return pane.append(el("iframe", { src: item.src, title, sandbox: "" }));
    const token = (pane.token = {}), pre = el("pre", { textContent: "Loading…" }); pre.tabIndex = 0; pane.append(pre);
    try { cache[item.src] ??= await (await fetch(item.src)).text(); if (pane.token === token) pre.textContent = cache[item.src] || "(The tool wrote an empty file.)"; }
    catch { pre.textContent = "Couldn't load this file. Try the raw link."; }
  }
  function draw(save) {
    const c = d.cases[sel.file.value];
    show($("in"), c.input, "Input");
    for (const s of ["a", "b"]) {
      const t = d.tools[sel[s].value], f = t.files[c.id];
      show($("out-" + s), f, t.name); $("raw-" + s).href = f?.raw ?? "#"; $("raw-" + s).hidden = !f?.raw;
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
