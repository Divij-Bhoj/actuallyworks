"""Writes a small TypeScript project with dead files, exports and packages, and live ones that only look dead.
Everything has a name of its own, so a tool has reported something when its output contains that name."""
import json, pathlib, shutil
out = pathlib.Path(__file__).parent / "inputs-generated"; shutil.rmtree(out, ignore_errors=True); app = out / "app"
F = {
 # live code
 "src/index.ts": """import { startServer } from './server';
import { loadConfig } from './config';
import * as money from './money';
import type { Invoice } from './types';
import { Button } from './ui';
import './polyfill-side-effect';

const config = loadConfig();
const total: Invoice = { id: 1, cents: money.addCents(100, 250) };
startServer(config.port, async () => {
  const { drawChart } = await import('./lazy/chart-panel');
  drawChart(total.cents);
  Button('Pay');
});
""",
 "src/server.ts": "import express from 'express';\nimport { routeTable } from './routes';\n\nexport function startServer(port: number, ready: () => void) {\n  const app = express();\n  for (const r of routeTable) app.get(r.path, r.handler);\n  app.listen(port, ready);\n}\n\nexport function restartServerLegacy() {\n  return 'dead export';\n}\n",
 "src/routes.ts": "import { z } from 'zod';\nimport { formatIsoDate } from './dates';\n\nconst Query = z.object({ day: z.string() });\nexport const routeTable = [{ path: '/day', handler: (q: any, s: any) => s.send(formatIsoDate(Query.parse(q.query).day)) }];\nexport const unusedRouteNames = ['a', 'b'];\n",
 "src/dates.ts": "export const formatIsoDate = (d: string) => new Date(d).toISOString();\nexport const formatFiscalQuarter = (d: Date) => `Q${Math.ceil((d.getMonth() + 1) / 3)}`;\nexport const MS_PER_DAY = 86_400_000;\nexport const daysToMs = (n: number) => n * MS_PER_DAY;\n",
 "src/config.ts": "export interface AppConfig { port: number }\nexport interface StaleConfigShape { host: string }\nexport function loadConfig(): AppConfig {\n  return { port: Number(process.env.PORT ?? 3000) };\n}\n",
 "src/money.ts": "export function addCents(a: number, b: number) {\n  return a + b;\n}\nexport function roundHalfEven(n: number) {\n  return Math.round(n);\n}\n",
 "src/types.ts": "export type Invoice = { id: number; cents: number };\nexport type RetiredInvoiceV1 = { id: string };\n",
 "src/ui/index.ts": "export * from './button';\nexport { Tooltip as HoverTooltip } from './tooltip';\n",
 "src/ui/button.ts": "export const Button = (label: string) => `<button>${label}</button>`;\n",
 "src/ui/tooltip.ts": "export const Tooltip = (t: string) => `<i>${t}</i>`;\n",
 "src/lazy/chart-panel.ts": "import { scaleLinear } from 'd3-scale';\nexport function drawChart(n: number) {\n  return scaleLinear()(n);\n}\n",
 "src/polyfill-side-effect.ts": "(globalThis as any).__ready = true;\n",
 "src/cli-entry.ts": "#!/usr/bin/env node\nimport { loadConfig } from './config';\nconsole.log(loadConfig());\n",
 "src/worker-script.ts": "import { addCents } from './money';\npostMessage(addCents(1, 2));\n",
 "src/spawn.ts": "import { startServer } from './server';\nexport const spawnWorker = () => new Worker(new URL('./worker-script.ts', import.meta.url));\nvoid startServer;\n",
 "src/public-api.ts": "export { loadConfig } from './config';\nexport { spawnWorker } from './spawn';\nexport const PUBLIC_API_VERSION = 3;\n",
 "tests/money.test.ts": "import { expect, test } from 'vitest';\nimport { addCents } from '../src/money';\ntest('adds', () => expect(addCents(1, 2)).toBe(3));\n",
 "vitest.config.ts": "import { defineConfig } from 'vitest/config';\nexport default defineConfig({ test: { include: ['tests/**/*.test.ts'] } });\n",
 # dead files
 "src/legacy-csv-writer.ts": "export const writeCsv = (rows: string[][]) => rows.map((r) => r.join(',')).join('\\n');\n",
 "src/old-session-store.ts": "import { MS_PER_DAY } from './dates';\nexport const ttl = MS_PER_DAY * 7;\n",
 "src/helpers/debounce-copy.ts": "export function debounceCopy(f: () => void) {\n  return f;\n}\n",
 "src/orphan-pair-a.ts": "import { pairB } from './orphan-pair-b';\nexport const pairA = () => pairB;\n",
 "src/orphan-pair-b.ts": "import { pairA } from './orphan-pair-a';\nexport const pairB = () => pairA;\n",
 "src/ui/abandoned-modal.ts": "import { Button } from './button';\nexport const AbandonedModal = () => Button('Close');\n",
 "tsconfig.json": json.dumps({"compilerOptions": {"target": "ES2022", "module": "ESNext", "moduleResolution": "bundler", "strict": True, "noEmit": True, "esModuleInterop": True, "skipLibCheck": True, "lib": ["ES2022", "DOM"]}, "include": ["src", "tests", "vitest.config.ts"]}, indent=2) + "\n",
}
DEPS = {"express": "5.1.0", "zod": "4.1.0", "d3-scale": "4.0.2", "dotenv": "17.2.0", "lodash": "4.17.21", "moment": "2.30.1", "uuid": "13.0.0", "axios": "1.12.0"}
DEV = {"typescript": "5.9.3", "vitest": "4.0.0", "@types/express": "5.0.3", "tsx": "4.20.0", "chalk": "5.6.0", "rimraf": "6.0.1"}
F["package.json"] = json.dumps({"name": "ledger-app", "version": "1.0.0", "private": True, "type": "module", "main": "./src/index.ts", "exports": {".": "./src/index.ts", "./api": "./src/public-api.ts"}, "bin": {"ledger": "./src/cli-entry.ts"},
    "scripts": {"start": "tsx -r dotenv/config src/index.ts", "test": "vitest run", "typecheck": "tsc --noEmit"}, "dependencies": DEPS, "devDependencies": DEV}, indent=2) + "\n"
F[".gitignore"] = "node_modules\n"
BIN = {"typescript": {"tsc": "./bin.js"}, "vitest": {"vitest": "./bin.js"}, "tsx": {"tsx": "./bin.js"}, "rimraf": {"rimraf": "./bin.js"}}
UNTYPED = {"express", "d3-scale", "lodash", "tsx"}   # the real ones ship no types, which is why @types/express is needed
for n, v in {**DEPS, **DEV}.items():   # stand-ins for the installed packages, so nothing has to be downloaded
    F[f"node_modules/{n}/package.json"] = json.dumps({"name": n, "version": v, "main": "./index.js", **({} if n in UNTYPED else {"types": "./index.d.ts"}), **({"bin": BIN[n]} if n in BIN else {}), **({"exports": {".": "./index.js", "./config": "./index.js", "./package.json": "./package.json"}} if n in ("vitest", "dotenv") else {})})
    F[f"node_modules/{n}/index.js"] = "module.exports = {};\n"
    if n not in UNTYPED: F[f"node_modules/{n}/index.d.ts"] = "declare const x: any;\nexport = x;\n"
    if n in BIN: F[f"node_modules/{n}/bin.js"] = "#!/usr/bin/env node\n"
F["node_modules/vitest/index.js"] = "exports.defineConfig = (c) => c;\nexports.test = exports.expect = () => {};\n"   # tools may load vitest.config.ts for real
for n, t in F.items():
    p = app / n; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(t)
TRUTH = {
 "files": ["src/legacy-csv-writer.ts", "src/old-session-store.ts", "src/helpers/debounce-copy.ts", "src/orphan-pair-a.ts", "src/orphan-pair-b.ts", "src/ui/abandoned-modal.ts"],
 "exports": ["restartServerLegacy", "unusedRouteNames", "formatFiscalQuarter", "daysToMs", "roundHalfEven", "HoverTooltip", "StaleConfigShape", "RetiredInvoiceV1"],
 "packages": ["lodash", "moment", "uuid", "axios", "chalk", "rimraf"],
 "live": ["src/lazy/chart-panel.ts", "drawChart", "src/polyfill-side-effect.ts", "src/cli-entry.ts", "src/worker-script.ts", "src/public-api.ts", "PUBLIC_API_VERSION", "spawnWorker", "addCents", "Invoice", "vitest.config.ts", "tests/money.test.ts",
          "dotenv", "d3-scale", "tsx", "typescript", "vitest", "@types/express"],
 "live_kind": {"files": ["src/lazy/chart-panel.ts", "src/polyfill-side-effect.ts", "src/cli-entry.ts", "src/worker-script.ts", "src/public-api.ts", "vitest.config.ts", "tests/money.test.ts"],
               "exports": ["drawChart", "PUBLIC_API_VERSION", "spawnWorker", "addCents", "Invoice"], "packages": ["dotenv", "d3-scale", "tsx", "typescript", "vitest", "@types/express"]},
}
(out / "truth.json").write_text(json.dumps(TRUTH, indent=1))
