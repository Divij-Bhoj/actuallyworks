"""Records eight real command outputs, each hiding five facts a coding agent would need.

Small projects with known faults are written to a temporary folder, the real pytest, cargo, tsc, node, gcc and git run
on them, and what they print is saved. The container log is written by hand, because it stands for an app's own logging."""
import json, os, pathlib, random, re, shutil, subprocess, sys, tempfile, textwrap
out = pathlib.Path(__file__).parent / "inputs"; out.mkdir(exist_ok=True)
tmp = pathlib.Path(tempfile.mkdtemp()); rng = random.Random(11); FACTS = {}
D = textwrap.dedent


def put(base, files):
    for n, t in files.items():
        p = base / n; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(t, encoding="utf-8")


def tidy(s, d):   # the same text on every machine: no temp paths, no timings that change per run
    s = re.sub(r"\x1b\[[0-9;]*m", "", s.replace(str(d), "/home/dev/app"))
    s = re.sub(r"\b\d+\.\d+s\b", "0.42s", s); s = re.sub(r"duration_ms \d+(\.\d+)?", "duration_ms 1.7", s)
    return re.sub(r"\((\d+\.\d+)ms\)", "(1.7ms)", s)


def record(name, cmd, cwd, facts, run=None):
    r = subprocess.run(run or cmd, shell=True, cwd=cwd, capture_output=True, text=True, env={**os.environ, "NO_COLOR": "1", "CARGO_TERM_COLOR": "never", "CARGO_TERM_PROGRESS_WHEN": "never", "COLUMNS": "120"})
    save(name, cmd, tidy(r.stdout, cwd), tidy(r.stderr, cwd), r.returncode, facts)


def save(name, cmd, stdout, stderr, code, facts):
    d = out / name; d.mkdir(exist_ok=True)
    put(d, {"cmd": cmd, "stdout.txt": stdout, "stderr.txt": stderr, "exit": str(code)})
    FACTS[name] = facts


# 1. pytest: 64 tests, 3 failures
d = tmp / "py"; mods = {}
for m in ("orders", "catalog", "shipping", "users", "search"):
    mods[f"tests/test_{m}.py"] = "import pytest\n\n" + "\n".join(f"def test_{m}_{w}():\n    assert len('{w}') == {len(w)}\n" for w in
        ("create", "update", "delete", "list_empty", "list_many", "sorts_by_date", "rejects_blank", "keeps_unicode", "handles_none", "paginates", "is_idempotent", "logs_change"))
mods["tests/test_billing.py"] = "import warnings\nfrom app.billing import refund, price_of\n" + "\n" * 32 + D('''
    def test_refund_rounding():
        amount = refund(cents=2099, share=0.5)
        assert amount == 1050


    def test_price_of_unknown_item():
        assert price_of("sku-7731") is None


    def test_refund_zero():
        warnings.warn("refund() will need a currency from version 9.4", DeprecationWarning)
        assert refund(cents=0, share=0.5) == 0


    def test_refund_negative():
        assert refund(cents=-10, share=1) == 0
''')
mods["app/__init__.py"] = ""; mods["app/billing.py"] = 'PRICES = {"sku-1": 100}\n\n\ndef refund(cents, share):\n    return int(cents * share)\n\n\ndef price_of(sku):\n    return PRICES[sku]\n'
put(d, mods)
record("pytest", "pytest", d, [["test_refund_rounding"], ["1049", "1050"], ["KeyError", "sku-7731"], ["test_billing.py", "38"], ["test_refund_negative", "-10"]], run=f"{sys.executable} -m pytest -p no:cacheprovider")

# 2 and 3. cargo test and cargo build
d = tmp / "rs"; names = [f"{a}_{b}" for a in ("parse", "merge", "split", "round", "index", "queue") for b in ("empty", "single", "many", "unicode", "sorted", "reversed", "nested")]
lib = "pub mod ledger;\n\n#[cfg(test)]\nmod tests {\n" + "".join(f"    #[test]\n    fn {n}() {{\n        assert_eq!({i} + 1, {i + 1});\n    }}\n" for i, n in enumerate(names)) + "}\n"
led = "pub fn total(v: &[i64]) -> i64 {\n    v.iter().sum::<i64>() - 27\n}\n\npub fn find(id: u32) -> Option<u32> {\n    if id == 5150 { None } else { Some(id) }\n}\n" + "\n" * 60 + D('''
    #[cfg(test)]
    mod tests {
        use super::*;
        #[test]
        fn balances_after_transfer() {
            assert_eq!(total(&[7000, 741]), 7741, "ledger drifted after transfer");
        }
        #[test]
        fn finds_archived_account() {
            let id = find(5150).expect("account 5150 missing from archive");
            assert_eq!(id, 5150);
        }
    }
''')
put(d, {"Cargo.toml": '[package]\nname = "ledgerkit"\nversion = "0.3.1"\nedition = "2021"\n', "src/lib.rs": lib, "src/ledger.rs": led})
record("cargo-test", "cargo test", d, [["balances_after_transfer"], ["7714", "7741"], ["finds_archived_account"], ["account 5150 missing from archive"], ["ledger.rs", "74"]], run="cargo test --lib -- --test-threads=1")
d = tmp / "rs2"
body = "".join(f"pub fn helper_{i}(x: i32) -> i32 {{\n    let unused_{i} = x * {i};\n    x\n}}\n\n" for i in range(14))
put(d, {"Cargo.toml": '[package]\nname = "relay"\nversion = "0.8.0"\nedition = "2021"\n', "src/main.rs": "mod wire;\nmod util;\nfn main() {\n    wire::send(3);\n}\n", "src/util.rs": body,
        "src/wire.rs": "pub struct Frame { pub len: u16 }\n" + "\n" * 118 + 'pub fn send(n: u64) {\n    let f = Frame { len: n };\n    let mut q = vec![f.len];\n    let first = &q[0];\n    q.push(9);\n    println!("{}", first);\n    flush_socket(4096);\n}\n'})
record("cargo-build", "cargo build", d, [["E0308", "121"], ["u16", "u64"], ["E0425", "flush_socket"], ["wire.rs", "126"], ["unused_13"]])

# 4. tsc
d = tmp / "ts"; f = {"tsconfig.json": '{"compilerOptions":{"strict":true,"noEmit":true,"target":"ES2022","module":"ES2022","moduleResolution":"bundler","types":[]},"include":["src"]}'}
for i, n in enumerate(("cart", "profile", "invoice", "report", "theme", "router")):
    f[f"src/{n}.ts"] = f"export interface {n.title()} {{ id: number; label: string; extra?: string }}\n" + "\n" * (9 + 13 * i) + f"export const make{n.title()} = (id: number): {n.title()} => ({{ id: String(id), label: '{n}' }});\nexport const size{n.title()} = (x: {n.title()}) => x.extra.length;\n"
f["src/session.ts"] = "import { makeCart } from './cart';\nimport { missing } from './nowhere';\n" + "\n" * 211 + "export function renew(token: string, ttlSeconds: number) { return token + ttlSeconds; }\nrenew('abc', '3600');\nrenew('abc');\nconst c = makeCart(1);\nc.quantity = 4;\n"
put(d, f)
record("tsc", "tsc --noEmit", d, [["session.ts", "215"], ["TS2345"], ["TS2307", "./nowhere"], ["quantity", "TS2339"], ["router.ts", "TS18048"]], run="npx -y -p typescript@5.9.3 tsc --noEmit --pretty false")

# 5. npm test
d = tmp / "js"
t = "import test from 'node:test';\nimport assert from 'node:assert/strict';\n" + "".join(f"test('{a} {b}', () => {{ assert.ok(true); }});\n" for a in ("cart", "coupon", "tax", "address", "stock") for b in ("starts empty", "adds one", "adds many", "removes", "rejects bad input", "survives reload", "formats price", "ignores case", "sorts"))
u = t + "\n" * 40 + "test('coupon expires at midnight', () => {\n  assert.equal('2026-03-29T01:00', '2026-03-29T00:00');\n});\ntest('stock never goes below zero', () => {\n  const left = -6418;\n  if (left < 0) throw new RangeError('stock went negative: ' + left);\n});\n"
put(d, {"package.json": '{"name":"storefront","version":"2.6.0","type":"module","scripts":{"test":"node --test --test-reporter=spec"}}', "test/store.test.js": u})
record("npm-test", "npm test", d, [["coupon expires at midnight"], ["2026-03-29T01:00", "2026-03-29T00:00"], ["stock never goes below zero"], ["RangeError", "-6418"], ["store.test.js", "89"]])

# 6. docker logs, written here: an app's own log, mostly routine
L, P = [], ["/api/items", "/api/cart", "/healthz", "/api/users/me", "/static/app.js"]
for i in range(420):
    ts = f"2026-12-14T09:{i // 60:02d}:{i % 60:02d}.{rng.randrange(1000):03d}Z"
    L.append(f"{ts} INFO  http request method=GET path={rng.choice(P)} status=200 duration_ms={rng.randrange(3, 60)} request_id={rng.getrandbits(48):012x}")
    if i == 96: L.append(f"{ts} WARN  disk usage at 91 percent on /var/lib/data")
    if i == 188: L.append(f"{ts} ERROR payment upstream timed out after 5032 ms request_id=c0ffee51ab7e")
    if i == 189: L += [f"{ts} ERROR unhandled exception", "Traceback (most recent call last):", '  File "/srv/app/payments.py", line 317, in charge', "    raise GatewayError(code)", "app.errors.GatewayError: declined_by_issuer_51"]
    if i == 301: L.append(f"{ts} WARN  schema migration 0047_add_region skipped: lock held")
save("docker-logs", "docker logs api", "\n".join(L) + "\n", "", 0, [["91", "/var/lib/data"], ["5032", "c0ffee51ab7e"], ["payments.py", "317"], ["declined_by_issuer_51"], ["0047_add_region"]])

# 7. git diff: the real git runs on a real repo in the test too, so this one also saves the files
d = tmp / "git"; d.mkdir(); long = lambda k: "".join(f"{k}_{i} = {i * 7}\n" for i in range(90))
before = {"config/limits.py": long("LIMIT"), "config/regions.py": long("REGION"), "src/retry.py": "def wait(n):\n    return min(2 ** n, 30)\n\n\ndef should_retry(code):\n    return code in (502, 503)\n", "README.md": "# Relay\n\nRuns on port 8080.\n", "src/old_auth.py": "def check(token):\n    return token == 'x'\n"}
after = {**before, "config/limits.py": before["config/limits.py"].replace("LIMIT_41 = 287", "LIMIT_41 = 9000"), "config/regions.py": re.sub(r"REGION_(\d)(\d) = (\d+)", r"REGION_\1\2 = \3  # reviewed", before["config/regions.py"]),
         "src/retry.py": before["src/retry.py"].replace("(502, 503)", "(429, 502, 503)").replace("30)", "45)"), "README.md": before["README.md"].replace("8080", "8443")}
del after["src/old_auth.py"]
put(out / "git-diff" / "before", before); put(out / "git-diff" / "after", after); put(d, before)
G = "git -c user.name=t -c user.email=t@example.com -c commit.gpgsign=false"
subprocess.run(f"git init -q && git add -A && {G} commit -qm before", shell=True, cwd=d, check=True); shutil.rmtree(d / "config"); shutil.rmtree(d / "src"); put(d, after)
record("git-diff", "git diff", d, [["LIMIT_41", "9000"], ["429"], ["45"], ["8443"], ["old_auth.py"]])

# 8. make, with real gcc warnings and a link error
d = tmp / "c"; srcs = [f"mod_{n}" for n in ("audio", "video", "input", "net", "store", "ui")]
f = {f"{s}.c": "".join(f"int {s}_{i}(int a) {{ unsigned int b = 3; int spare_{i}; return a < b; }}\n" for i in range(5)) for s in srcs}
f["main.c"] = "#include <stdio.h>\nunsigned crc32_update(unsigned, char);\n" + "\n" * 140 + 'int main(void) {\n  long total = 9000000000;\n  printf("%d\\n", total);\n  return crc32_update(0, 1);\n}\n'
objs = " ".join(f"{s}.o" for s in ["main", *srcs])
f["Makefile"] = f"CC = gcc\nCFLAGS = -Wall -Wextra -O1\n\nplayer: {objs}\n\t$(CC) -o player {objs}\n\n%.o: %.c\n\t$(CC) $(CFLAGS) -c $< -o $@\n"
put(d, f)
record("make", "make", d, [["crc32_update"], ["undefined reference"], ["main.c", "145"], ["-Wformat"], ["spare_4", "mod_net"]], run="LC_ALL=C make")
(out / "facts.json").write_text(json.dumps(FACTS, indent=1)); shutil.rmtree(tmp)
