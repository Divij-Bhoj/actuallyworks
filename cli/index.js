#!/usr/bin/env node
import { readFileSync } from "node:fs";
import { check, readProject, report, targets } from "./check.js";

const LIVE = process.env.ACTUALLYWORKS_URL ?? "https://raw.githubusercontent.com/Divij-Bhoj/actuallyworks/main/cli/data.json";
const HELP = `Which open-source tool actually works?  npx github:Divij-Bhoj/actuallyworks ...

  pdf to markdown       the pick for a job, and why
  (nothing)             every test
  check                 dependencies in this folder that are archived, deprecated or beaten in a test
  check npm:turndown pypi:llm-guard owner/repo

  --json       print the data instead
  --offline    use the test results that came with this package`;
const STOP = new Set("a an the to for from of in into and or my with best find get tool tools library convert turn".split(" "));
const args = process.argv.slice(2), has = (f) => args.includes(f);
const color = process.stdout.isTTY && !process.env.NO_COLOR;
const paint = (n) => (s) => (color ? `\x1b[${n}m${s}\x1b[0m` : s);
const bold = paint(1), dim = paint(2), green = paint("1;32"), red = paint("1;31");
const cap = (s) => s[0].toUpperCase() + s.slice(1);
const stars = (n) => (n == null ? "" : n >= 9950 ? `${Math.round(n / 1000)}k stars` : n >= 1000 ? `${(n / 1000).toFixed(1)}k stars` : `${n} stars`);

function wrap(text, indent = "  ") {
  const width = Math.min(process.stdout.columns || 90, 100) - indent.length, lines = [""];
  for (const w of text.split(" ")) (lines.at(-1) + " " + w).trim().length > width ? lines.push(w) : (lines[lines.length - 1] = (lines.at(-1) + " " + w).trim());
  return lines.map((l) => indent + l).join("\n");
}

// The repo has the newest results. Without a connection, the copy in this package is used and its date is shown.
const bundled = JSON.parse(readFileSync(new URL("./data.json", import.meta.url), "utf8"));
let offline = has("--offline");
async function load() {
  if (!offline) {
    try {
      const r = await fetch(LIVE, { signal: AbortSignal.timeout(3000) });
      if (r.ok) { const d = await r.json(); if (d.index?.version === bundled.index.version) return d; }
    } catch {}
    offline = true;
  }
  return bundled;
}

function listAll(index) {
  if (!index.areas) return list(index.needs);
  return index.areas.map((a) => [a, index.needs.filter((n) => n.area === a.id)]).filter(([, ns]) => ns.length).map(([a, ns]) => `  ${bold(a.title)}\n${list(ns)}`).join("\n\n");
}

// Exact words count most, then words that start the same way. "ocr receipts" finds "read the text on a receipt".
function find(index, asked) {
  const score = (n) => {
    const own = `${n.need} ${n.title} ${n.short} ${n.search.join(" ")}`.toLowerCase().split(/[^\p{L}\p{N}]+/u);
    let s = 0;
    for (const w of asked) s += own.includes(w) ? 3 : own.some((o) => o.length > 3 && w.length > 3 && (o.startsWith(w) || w.startsWith(o))) ? 2 : 0;
    return s / (3 * asked.length);
  };
  const all = index.needs.map((n) => [score(n), n]).filter(([s]) => s >= 0.34).sort((a, b) => b[0] - a[0]);
  return all.length && (all.length === 1 || all[0][0] > all[1][0]) ? [all[0][1]] : all.filter(([s]) => s === all[0][0]).map(([, n]) => n);
}

function list(needs) {
  const w = Math.max(...needs.map((n) => n.short.length));
  return needs.map((n) => `  ${n.short.padEnd(w)}  ${n.use ? green(n.use.name) : dim("no clear winner")}`).join("\n");
}

function show(t) {
  const by = (id) => t.tools.find((x) => x.id === id), out = ["", bold(t.title), wrap(t.sentence), ""];
  const seen = new Set();
  for (const j of t.jobs) {
    const w = j.winner && by(j.winner);
    out.push(`  For ${j.job}: ${w ? green(w.name) + dim(`  ${stars(w.stars)}`) : j.tied.length ? bold("no clear winner") + ` (${j.tied.map((i) => by(i).name).join(", ")})` : bold("no pick")}`);
    out.push(wrap(cap(j.because) + ".", "    "));
    if (w && !seen.has(w.id)) {
      seen.add(w.id); out.push("", "    " + bold(w.install), "");
      if (w.falls_short.length) out.push("    Where it fell short:", ...w.falls_short.map((f) => wrap("- " + f, "      ")));
      if (w.does_not_offer.length) out.push(wrap("Doesn't offer: " + w.does_not_offer.map((x) => x.toLowerCase()).join(", "), "    "));
      if (w.note && !w.falls_short.some((f) => f.includes("plain install"))) out.push(wrap("Note: " + w.note, "    "));
    }
    out.push("");
  }
  const m = t.most_starred, top = by(m.tool);
  if (!m.won) out.push(wrap(`The most-starred tool, ${top.name} (${stars(m.stars)}): ${m.how.startsWith("No.") ? m.how : m.how[0].toLowerCase() + m.how.slice(1)}.`), "");
  out.push(dim(`  Tested ${t.tested}${offline ? ", from the copy in this package" : ""}. ${t.page}`), "");
  return out.join("\n");
}

const words = args.filter((a) => !a.startsWith("-")), wanted = words[0] === "check" ? targets(words.slice(1)) : null;

async function runCheck() {
  let deps = wanted.deps, files = [];
  if (!deps) {
    try { ({ deps, files } = readProject(wanted.dir)); } catch (e) { console.error(`Couldn't read the project: ${e.message}`); return 2; }
    if (!deps.length) { console.error(files.length ? `No dependencies in ${files.join(", ")}.` : "No package.json, requirements.txt or pyproject.toml here."); return 2; }
  }
  const r = await check(deps, await load());
  console.log(has("--json") ? JSON.stringify(r, null, 1) : (files.length ? dim(`\n  From ${files.join(", ")}`) : "") + report(r, { bold, dim, green, red, wrap }));
  return r.checked.some((d) => d.archived || d.deprecated) ? 1 : 0;
}

if (has("--help") || has("-h")) console.log(HELP);
else if (wanted) process.exitCode = await runCheck();
else {
  const data = await load(), index = data.index, typed = args.filter((a) => !a.startsWith("-")).join(" ");
  const all = typed.toLowerCase().split(/[^\p{L}\p{N}]+/u).filter(Boolean), asked = all.filter((w) => !STOP.has(w));
  if (!all.length) console.log(has("--json") ? JSON.stringify(index, null, 1) : `\n${bold(index.headline.text)}\n\n${listAll(index)}\n\n${dim("  npx github:Divij-Bhoj/actuallyworks <what you need to do>")}\n`);
  else {
    const exact = index.needs.find((n) => n.need === typed), hits = exact ? [exact] : find(index, asked.length ? asked : all);
    if (hits.length === 1) {
      const t = data.needs[hits[0].need];
      console.log(has("--json") ? JSON.stringify(t, null, 1) : show(t));
    } else {
      console.error(hits.length ? `\nThat fits more than one test:\n\n${list(hits)}\n` : `\nNothing tested for "${typed}" yet. These are:\n\n${list(index.needs)}\n\nAsk for it: https://github.com/Divij-Bhoj/actuallyworks/issues/new?template=request-a-test.yml\n`);
      process.exitCode = 1;
    }
  }
}
