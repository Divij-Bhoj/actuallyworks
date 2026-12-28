import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { readFileSync } from "node:fs";
import { test } from "node:test";

const data = JSON.parse(readFileSync(new URL("./data.json", import.meta.url), "utf8"));
const run = (...a) => spawnSync(process.execPath, [new URL("./index.js", import.meta.url).pathname, ...a], { encoding: "utf8" });
const pick = (q) => JSON.parse(run("--offline", "--json", ...q.split(" ")).stdout).need;
const HAVE = new Set(data.index.needs.map((n) => n.need));

test("ordinary questions find the right test", () => {
  const asks = { "pdf to markdown": "pdf-to-markdown", "html to markdown": "html-to-markdown", "docx to pdf": "word-to-pdf", "convert word to pdf": "word-to-pdf", "ocr receipt": "receipt-ocr", "receipts": "receipt-ocr",
    "speech to text": "speech-to-text", "transcribe audio": "speech-to-text", "remove background": "background-removal", "find leaked secrets": "leaked-secrets", "api keys in git": "leaked-secrets", "unused code": "unused-code", "dead exports typescript": "unused-code",
    "article from web page": "article-text", "shrink command output": "command-output", "reduce tokens": "command-output" };
  for (const [q, need] of Object.entries(asks)) if (HAVE.has(need)) assert.equal(pick(q), need, q);
});

test("every test prints its picks, install command and date", () => {
  for (const [need, t] of Object.entries(data.needs)) {
    const r = run("--offline", need); assert.equal(r.status, 0, r.stderr);
    for (const j of t.jobs) if (j.winner) assert.ok(r.stdout.includes(t.tools.find((x) => x.id === j.winner).install), need);
    assert.ok(r.stdout.includes(t.tested)); assert.ok(!/undefined|null|NaN/.test(r.stdout), r.stdout);
  }
});

test("something untested says so and fails", () => {
  const r = run("--offline", "fold", "laundry"); assert.equal(r.status, 1); assert.match(r.stderr, /Nothing tested/);
});

test("no connection falls back to the bundled copy", () => {
  const r = spawnSync(process.execPath, [new URL("./index.js", import.meta.url).pathname, "pdf", "markdown"], { encoding: "utf8", env: { ...process.env, ACTUALLYWORKS_URL: "http://127.0.0.1:9" } });
  assert.equal(r.status, 0); assert.match(r.stdout, /copy in this package/);
});
