// Looks for dependencies that are archived or deprecated, and for ones we have tested against other tools.
import { existsSync, readFileSync, readdirSync, statSync } from "node:fs";
import { join } from "node:path";

const TWO_YEARS = 2 * 365 * 864e5, SIXTY_DAYS = 60 * 864e5;
const token = process.env.GITHUB_TOKEN || process.env.GH_TOKEN;
// Registry text is written by strangers and ends up in terminals and in front of coding agents.
const clean = (s) => String(s).replace(/[\p{Cc}\p{Cf}]+/gu, " ").replace(/\s+/g, " ").trim().slice(0, 200);
const pyName = (s) => s.toLowerCase().replace(/[-_.]+/g, "-");
const key = (d) => `${d.from}:${d.from === "pypi" ? pyName(d.name) : d.name}`;

export function requirement(line) {
  const m = line.replace(/(^|\s)#.*/, "").trim().match(/^([A-Za-z0-9][\w.-]*)\s*(\[[^\]]*\])?\s*($|[<>=!~;,(]|@\s)/);
  return m && !/@\s*(file:|git\+)/.test(line) ? m[1] : null;
}

export function pyproject(text) {
  const names = []; let table = "", inList = false;
  for (const raw of text.split(/\r?\n/)) {
    const line = raw.trim();
    if (!inList && /^\[.*\]\s*(#.*)?$/.test(line)) { table = line.replace(/\s*#.*/, "").replace(/^\[+|\]+$/g, "").trim(); continue; }
    const poetry = /^tool\.poetry\.(.+\.)?(dev-)?dependencies$/.test(table);
    if (poetry) { const m = line.match(/^"?([A-Za-z0-9][\w.-]*)"?\s*=/); if (m && m[1] !== "python" && !/\b(path|git)\s*=/.test(line)) names.push(m[1]); continue; }
    const starts = (table === "project" && /^dependencies\s*=\s*\[/.test(line)) || (["project.optional-dependencies", "dependency-groups"].includes(table) && /=\s*\[/.test(line));
    if (!starts && !inList) continue;
    const part = starts ? line.slice(line.indexOf("[") + 1) : line;
    const strings = [...part.matchAll(/"([^"]*)"|'([^']*)'/g)].map((m) => m[1] ?? m[2]);
    for (const s of strings) { const n = requirement(s); if (n) names.push(n); }
    inList = !part.replace(/"[^"]*"|'[^']*'/g, "").replace(/#.*/, "").includes("]");
  }
  return names;
}

export function readProject(dir) {
  const found = new Map(), files = [], add = (from, name) => found.set(key({ from, name }), { from, name });
  const read = (f) => { files.push(f); return readFileSync(join(dir, f), "utf8"); };
  if (existsSync(join(dir, "package.json"))) {
    const p = JSON.parse(read("package.json"));
    for (const group of ["dependencies", "devDependencies", "optionalDependencies"])
      for (const [name, v] of Object.entries(p[group] ?? {})) {
        const alias = String(v).match(/^npm:(@?[^@]+)/);
        if (alias) add("npm", alias[1]); else if (!/^(file|link|workspace|portal|git|https?|github)[:+]|^[^@\s]+\/[^\s]+$/.test(v)) add("npm", name);
      }
  }
  for (const f of readdirSync(dir).filter((f) => /^requirements.*\.txt$/.test(f)).sort()) for (const l of read(f).split(/\r?\n/)) { const n = requirement(l); if (n) add("pypi", n); }
  if (existsSync(join(dir, "pyproject.toml"))) for (const n of pyproject(read("pyproject.toml"))) add("pypi", n);
  return { files, deps: [...found.values()] };
}

export function repoFrom(urls) {
  for (const u of urls) {
    const m = String(u ?? "").match(/(?:github\.com[/:]|^github:|^)([\w.-]+)\/([\w.-]+)/i);
    if (m && (/github/i.test(u) || !/[:]/.test(u)) && !/^(sponsors|orgs|users|apps|marketplace)$/i.test(m[1])) return `${m[1]}/${m[2].replace(/\.git$/, "")}`;
  }
  return null;
}

async function json(url, headers = {}) {
  const r = await fetch(url, { headers: { "user-agent": "actuallyworks", ...headers }, signal: AbortSignal.timeout(15000) });
  if (r.ok) return r.json();
  throw Object.assign(new Error(`HTTP ${r.status}`), { status: r.status, limited: r.status === 429 || (r.status === 403 && r.headers.get("x-ratelimit-remaining") === "0") });
}

async function registry(d) {
  if (d.from === "github") return { repo: d.name };
  if (d.from === "npm") {
    const p = await json(`https://registry.npmjs.org/${d.name.replace("/", "%2f")}/latest`), r = p.repository;
    return { deprecated: p.deprecated ? clean(p.deprecated) : null, repo: repoFrom([typeof r === "string" ? r : r?.url, p.homepage]) };
  }
  const { info, urls } = await json(`https://pypi.org/pypi/${encodeURIComponent(d.name)}/json`), links = Object.entries(info.project_urls ?? {});
  const source = links.filter(([k]) => /source|repo|code|github/i.test(k)), home = links.filter(([k]) => /home/i.test(k));
  return { released: urls?.[0]?.upload_time_iso_8601 ?? null, deprecated: info.classifiers?.includes("Development Status :: 7 - Inactive") ? "Its author marks it as inactive on PyPI" : null, repo: repoFrom([...source, ...home, ...links].map(([, u]) => u).concat(info.home_page).filter((u) => /github\.com/i.test(u ?? ""))) };
}

// GitHub allows 60 lookups an hour without a token, so the rest go to ecosyste.ms, a public index of the same facts.
async function repository(r, limited) {
  let why = "GitHub didn't answer";
  if (!limited) {
    try { return [await json(`https://api.github.com/repos/${r}`, { accept: "application/vnd.github+json", ...(token && { authorization: `Bearer ${token}` }) }), false]; }
    catch (e) { if (e.status === 404) return [{ why: "its GitHub link doesn't work" }, false]; limited = !!e.limited; }
  }
  if (limited) why = "GitHub's hourly limit was reached";
  try {
    const g = await json(`https://repos.ecosyste.ms/api/v1/hosts/GitHub/repositories/${encodeURIComponent(r)}`), fresh = Date.now() - Date.parse(g.last_synced_at) < SIXTY_DAYS;
    // An old "archived" is still true. An old "not archived" may not be.
    if (g.archived === true || (g.archived === false && fresh)) return [{ full_name: g.full_name, archived: g.archived, pushed_at: g.pushed_at }, limited];
  } catch {}
  return [{ why }, limited];
}

// A package that kept releasing after its repository was archived has most likely moved to another one.
async function moved(d) {
  if (d.from === "github") return false;
  const at = d.released ?? (await json(`https://registry.npmjs.org/${d.name.replace("/", "%2f")}`).then((p) => p.time[p["dist-tags"].latest]).catch(() => null));
  return !!at && Date.parse(at) - Date.parse(d.last_push) > 7 * 864e5;
}

async function each(items, work, at = 8) {
  const left = [...items]; await Promise.all(Array.from({ length: at }, async () => { while (left.length) await work(left.shift()); }));
}

// Which test a package was in, from the install command each test page shows.
export function tested(data) {
  const by = new Map();
  for (const t of Object.values(data.needs)) for (const tool of t.tools) {
    const m = tool.install.match(/^(npm|pip) install "?(@?[^\s"[]+)/), ks = m ? [key({ from: m[1] === "pip" ? "pypi" : "npm", name: m[2] })] : [];
    if (tool.repo) ks.push(`github:${tool.repo.toLowerCase()}`);
    for (const k of ks) { const l = by.get(k) ?? by.set(k, []).get(k); if (!l.some((x) => x.t === t)) l.push({ t, tool }); }
  }
  return by;
}

function result({ t, tool }) {
  const j = t.jobs[0], name = (id) => t.tools.find((x) => x.id === id), same = (id) => id === tool.id || (!!id && !!tool.repo && name(id)?.repo === tool.repo), pick = j.winner && name(j.winner);
  const place = same(j.winner) ? "won" : j.tied.some(same) ? "tied for first" : "didn't win";
  return { job: t.sentence, place, pick: pick ? pick.name : null, pick_install: pick ? pick.install : null, tied: j.tied.map((i) => name(i).name), falls_short: place === "didn't win" ? tool.falls_short.slice(0, 3) : [], page: t.page, tested: t.tested };
}

export async function check(deps, data) {
  const by = tested(data), repos = new Map(), out = deps.map((d) => ({ ...d, repo: null, archived: null, deprecated: null, last_push: null, not_checked: null, released: null, results: [] }));
  await each(out, async (d) => { try { Object.assign(d, await registry(d)); } catch (e) { d.not_checked = e.status === 404 ? `not found on ${d.from}` : `${d.from} didn't answer`; } });
  for (const d of out) if (d.repo) repos.set(d.repo.toLowerCase(), null); else d.not_checked ??= "its page doesn't link to GitHub";
  let limited = false;
  await each(repos.keys(), async (r) => { const [g, hit] = await repository(r, limited); limited ||= hit; repos.set(r, g); });
  for (const d of out) {
    const g = d.repo && repos.get(d.repo.toLowerCase());
    if (g?.why) d.not_checked = g.why; else if (g) Object.assign(d, { repo: g.full_name, archived: g.archived, last_push: g.pushed_at });
    d.results = (by.get(d.from === "github" ? `github:${(d.repo ?? d.name).toLowerCase()}` : key(d)) ?? []).map(result);
  }
  await each(out.filter((d) => d.archived), async (d) => { if (await moved(d)) { d.archived = null; d.not_checked = "its old repository is archived, but it has had releases since, so it has probably moved"; } });
  return { checked: out };
}

export function targets(words) {
  if (!words.length) return { dir: "." };
  if (words.length === 1 && existsSync(words[0]) && statSync(words[0]).isDirectory()) return { dir: words[0] };
  const deps = words.map((w) => { const m = w.match(/^(npm|pypi):(.+)$/); return m ? { from: m[1], name: m[2] } : /^[\w.-]+\/[\w.-]+$/.test(w) ? { from: "github", name: w } : null; });
  return deps.every(Boolean) ? { deps } : null;
}

export function report({ checked }, { bold, dim, green, red, wrap }) {
  const out = [""], dead = checked.filter((d) => d.archived || d.deprecated), beaten = checked.filter((d) => d.results.some((r) => r.place === "didn't win"));
  const good = checked.filter((d) => d.results.length && !beaten.includes(d)), missed = checked.filter((d) => d.not_checked);
  const quiet = checked.filter((d) => !dead.includes(d) && d.last_push && Date.now() - Date.parse(d.last_push) > TWO_YEARS);
  out.push(bold(dead.length ? `${dead.length} of ${checked.length} archived or deprecated` : missed.length ? `Nothing archived or deprecated in the ${checked.length - missed.length} of ${checked.length} checked` : `Nothing archived or deprecated in ${checked.length} checked`), "");
  for (const d of dead) {
    out.push(`  ${red(d.name)}  ${[d.archived && `archived by its owner, last code ${d.last_push?.slice(0, 10) ?? "unknown"}`, d.deprecated && "deprecated"].filter(Boolean).join("; ")}`);
    if (d.deprecated) out.push(wrap(`"${d.deprecated}"`, "    "));
    if (d.repo) out.push(dim(`    https://github.com/${d.repo}`));
    out.push("");
  }
  if (beaten.length) out.push(bold("Another tool did better on the same files"), "");
  for (const d of beaten) for (const r of d.results.filter((r) => r.place === "didn't win")) {
    out.push(`  ${bold(d.name)}  ${r.job}`, `    ${r.pick ? `Did best: ${green(r.pick)}  ${dim(r.pick_install)}` : `Tied for first: ${r.tied.join(", ")}`}`);
    if (r.falls_short.length) out.push(wrap(`${d.name} fell short on: ${r.falls_short.join("; ")}`, "    "));
    out.push(dim(`    ${r.page}`), "");
  }
  if (good.length) out.push(wrap(`Won or tied for first in our tests: ${good.map((d) => d.name).join(", ")}`), "");
  if (quiet.length) out.push(wrap(`No new code for two years, which can just mean finished: ${quiet.map((d) => d.name).join(", ")}`), "");
  if (missed.length) {
    const why = missed.reduce((m, d) => m.set(d.not_checked, [...(m.get(d.not_checked) ?? []), d]), new Map());
    out.push("  Couldn't check whether these are archived:", ...[...why].map(([w, ds]) => wrap(`${ds.map((d) => d.name).join(", ")} (${w})`, "    ")), "");
  }
  if (missed.some((d) => /limit/.test(d.not_checked))) out.push(wrap("GitHub allows 60 lookups an hour without a token. Set GITHUB_TOKEN to check the rest."), "");
  return out.join("\n");
}
