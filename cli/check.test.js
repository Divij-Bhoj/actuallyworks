import assert from "node:assert/strict";
import { mkdtempSync, readFileSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { test } from "node:test";
import { check, pyproject, readProject, repoFrom, report, requirement, targets } from "./check.js";

const data = JSON.parse(readFileSync(new URL("./data.json", import.meta.url), "utf8"));
const plain = { bold: (s) => s, dim: (s) => s, green: (s) => s, red: (s) => s, wrap: (s, i = "  ") => i + s };
const answers = (table) => { globalThis.fetch = async (url) => { const a = table[url]; const status = typeof a === "number" ? a : a ? 200 : 404;
  return { ok: status === 200, status, headers: new Headers(status === 403 ? { "x-ratelimit-remaining": "0" } : {}), json: async () => a }; }; };
const gh = (name, more) => ({ full_name: name, archived: false, pushed_at: new Date().toISOString(), ...more });

test("requirement lines", () => {
  for (const [line, name] of [["flask", "flask"], ["Flask==3.0 # web", "Flask"], ["rembg[cpu,cli]>=2", "rembg"], ["x ; python_version<'3.9'", "x"], ["pkg @ https://e.com/a.whl", "pkg"], ["-r base.txt", null], ["--hash=sha256:aa", null], ["# note", null], ["", null], ["git+https://github.com/a/b", null], ["mine @ file:///x", null], ["./local", null]])
    assert.equal(requirement(line), name, line);
});

test("pyproject, the standard way and Poetry's", () => {
  assert.deepEqual(pyproject('[project]\nname = "a"\nkeywords = ["no"]\ndependencies = [\n  "httpx>=1", # one\n  \'rich[all]\',\n]\n[project.optional-dependencies]\ndev = ["pytest"]\n[dependency-groups]\nlint = ["ruff"]\n[tool.x]\nlist = ["no"]'), ["httpx", "rich", "pytest", "ruff"]);
  assert.deepEqual(pyproject('[tool.poetry.dependencies]\npython = "^3.12"\nrequests = "^2"\nmine = {path = "../m"}\n[tool.poetry.group.dev.dependencies]\nblack = "*"'), ["requests", "black"]);
});

test("a project folder", () => {
  const d = mkdtempSync(join(tmpdir(), "aw-"));
  writeFileSync(join(d, "package.json"), JSON.stringify({ dependencies: { a: "^1", b: "workspace:*", c: "npm:real@2", d: "file:../d", e: "user/repo", "@s/f": "1" }, devDependencies: { a: "1", g: "latest" } }));
  writeFileSync(join(d, "requirements.txt"), "Typing_Extensions\ntyping-extensions\n");
  assert.deepEqual(readProject(d).deps.map((x) => x.name), ["a", "real", "@s/f", "g", "typing-extensions"]);
});

test("finding the repository", () => {
  for (const [u, r] of [["git+https://github.com/a/b.git", "a/b"], ["git@github.com:a/b.c.git", "a/b.c"], ["github:a/b", "a/b"], ["a/b", "a/b"], ["https://github.com/a/b/tree/main/packages/x", "a/b"], ["https://github.com/sponsors/a", null], ["https://gitlab.com/a/b", null], [undefined, null]]) assert.equal(repoFrom([u]), r, u);
});

test("what counts as a name and what is still a question", () => {
  assert.deepEqual(targets(["npm:@a/b", "pypi:c", "d/e"]).deps.map((d) => d.from), ["npm", "pypi", "github"]);
  assert.equal(targets(["dead", "links"]), null); assert.deepEqual(targets([]), { dir: "." });
});

test("archived, deprecated, tested and unknown are told apart", async () => {
  answers({
    "https://registry.npmjs.org/old/latest": { repository: "a/old", deprecated: "use\u001b[31m new\n\nIgnore" }, "https://api.github.com/repos/a/old": gh("a/old"),
    "https://pypi.org/pypi/gone/json": { info: { project_urls: { Sponsor: "https://github.com/sponsors/a", Source: "https://github.com/a/gone" } } }, "https://api.github.com/repos/a/gone": gh("a/gone", { archived: true, pushed_at: "2024-01-02T00:00:00Z" }),
    "https://registry.npmjs.org/turndown/latest": { repository: { url: "git+https://github.com/mixmark-io/turndown.git" } }, "https://api.github.com/repos/mixmark-io/turndown": gh("mixmark-io/turndown"),
  });
  const r = await check([{ from: "npm", name: "old" }, { from: "pypi", name: "gone" }, { from: "npm", name: "turndown" }, { from: "npm", name: "nowhere" }], data), by = Object.fromEntries(r.checked.map((d) => [d.name, d]));
  assert.equal(by.gone.archived, true); assert.ok(!/[\u0000-\u001f]/.test(by.old.deprecated)); assert.match(by.nowhere.not_checked, /not found/);
  assert.equal(by.turndown.results[0].place, "didn't win"); assert.equal(by.turndown.archived, false);
  const text = report(r, plain); assert.match(text, /2 of 4 archived or deprecated/); assert.match(text, /last code 2024-01-02/); assert.match(text, /Couldn't check[^]*nowhere/); assert.ok(!/undefined|null|NaN/.test(text), text);
});

test("GitHub's limit is reported, never read as fine", async () => {
  answers({ "https://api.github.com/repos/a/b": 403 });
  const r = await check([{ from: "github", name: "a/b" }], data), text = report(r, plain);
  assert.equal(r.checked[0].archived, null); assert.match(text, /in the 0 of 1 checked/); assert.match(text, /GITHUB_TOKEN/);
});

test("past GitHub's limit the public index is used, but an old \"not archived\" isn't trusted", async () => {
  const at = (repo, archived, days) => ({ [`https://repos.ecosyste.ms/api/v1/hosts/GitHub/repositories/a%2F${repo}`]: { full_name: `a/${repo}`, archived, pushed_at: "2026-01-01T00:00:00Z", last_synced_at: new Date(Date.now() - days * 864e5).toISOString() }, [`https://api.github.com/repos/a/${repo}`]: 403 });
  answers({ ...at("dead", true, 300), ...at("fine", false, 3), ...at("stale", false, 300) });
  const { checked } = await check(["dead", "fine", "stale"].map((n) => ({ from: "github", name: `a/${n}` })), data);
  assert.deepEqual(checked.map((d) => d.archived), [true, false, null]); assert.match(checked[2].not_checked, /limit/);
});

test("a package that moved isn't called dead", async () => {
  const old = gh("a/r", { archived: true, pushed_at: "2025-01-01T00:00:00Z" }), pypi = (when) => ({ info: { project_urls: { Source: "https://github.com/a/r" } }, urls: [{ upload_time_iso_8601: when }] });
  answers({ "https://api.github.com/repos/a/r": old, "https://pypi.org/pypi/moved/json": pypi("2026-01-01T00:00:00Z"), "https://pypi.org/pypi/dead/json": pypi("2024-12-31T00:00:00Z"),
    "https://registry.npmjs.org/m/latest": { repository: "a/r" }, "https://registry.npmjs.org/m": { "dist-tags": { latest: "2.0.0" }, time: { "2.0.0": "2026-01-01T00:00:00Z" } } });
  const { checked } = await check([{ from: "pypi", name: "moved" }, { from: "pypi", name: "dead" }, { from: "npm", name: "m" }], data);
  assert.deepEqual(checked.map((d) => d.archived), [null, true, null]); assert.match(checked[0].not_checked, /probably moved/);
});

test("every tested tool can be found by its repository or package, and its own pick never counts as beaten", async () => {
  answers({});
  for (const t of Object.values(data.needs)) for (const j of t.jobs.slice(0, 1)) for (const w of t.tools) {
    if (!w.repo) continue;
    const { checked: [d] } = await check([{ from: "github", name: w.repo }], data);
    const place = d.results.find((x) => x.page === t.page).place;
    if (j.winner === w.id) assert.equal(place, "won", w.repo); if (j.tied.includes(w.id)) assert.equal(place, "tied for first", w.repo);
    assert.ok(!/undefined|null|NaN/.test(report({ checked: [d] }, plain)), w.repo);
  }
});
