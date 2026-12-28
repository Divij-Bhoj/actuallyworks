"""Builds a small git repo with fake keys planted in it, and things that only look like keys.

Every key is random and was never issued by anyone. They are made here, at test time, and never committed: a repo full
of realistic keys would trip GitHub's own scanner. Each key and each look-alike sits in a file of its own, so a tool has
found one when it names that file."""
import base64, binascii, hashlib, json, pathlib, random, shutil, string, subprocess
out = pathlib.Path(__file__).parent / "inputs-generated"; shutil.rmtree(out, ignore_errors=True); repo = out / "repo"; repo.mkdir(parents=True)
rng = random.Random("actuallyworks-7"); AN = string.ascii_letters + string.digits; HEX = "0123456789abcdef"; UP = string.ascii_uppercase
r = lambda n, a=AN: "".join(rng.choice(a) for _ in range(n)); b64u = lambda b: base64.urlsafe_b64encode(b).rstrip(b"=").decode()


def crc62(body):   # GitHub and npm tokens end in a checksum, and good scanners verify it
    n, s = binascii.crc32(body.encode()), ""
    A = string.digits + UP + string.ascii_lowercase
    for _ in range(6): s = A[n % 62] + s; n //= 62
    return s


def tok(prefix, n=30): b = r(n); return prefix + b + crc62(b)
def jwt(): return ".".join([b64u(b'{"alg":"HS256","typ":"JWT"}'), b64u(json.dumps({"sub": r(10), "iat": 1764547200, "role": "admin"}).encode()), b64u(rng.randbytes(32))])
def pem(kind, n): return f"-----BEGIN {kind}-----\n" + "\n".join(base64.b64encode(rng.randbytes(48)).decode() for _ in range(n)) + f"\n-----END {kind}-----\n"
aws = lambda: ("AKIA" + r(16, UP + "234567"), r(40, AN + "/+"))
k1, k2, k3 = aws(), aws(), aws()
SECRETS = {   # file: contents. One secret in each
 "deploy/credentials.ini": f"[default]\naws_access_key_id = {k1[0]}\naws_secret_access_key = {k1[1]}\nregion = eu-west-1\n",
 "infra/main.tf": f'provider "aws" {{\n  region     = "eu-west-1"\n  access_key = "{k2[0]}"\n  secret_key = "{k2[1]}"\n}}\n',
 "scripts/release.sh": f"#!/bin/sh\nexport GITHUB_TOKEN={tok('ghp_')}\ngh release create \"$1\"\n",
 "ci/bot.yml": f"env:\n  GH_PAT: github_pat_{r(22)}_{r(59)}\n",
 "app/payments.py": f'import stripe\n\nstripe.api_key = "sk_live_{r(99)}"\n',
 "app/notify.js": f"const slack = new WebClient('xoxb-{r(12, string.digits)}-{r(13, string.digits)}-{r(24)}');\n",
 "app/alerts.env": f"SLACK_WEBHOOK=https://hooks.slack.com/services/T{r(8, UP + string.digits)}/B{r(10, UP + string.digits)}/{r(24)}\n",
 "app/mail.rb": f'SendGrid::API.new(api_key: "SG.{r(22)}.{r(43)}")\n',
 "app/maps.html": f'<script src="https://maps.googleapis.com/maps/api/js?key=AIza{r(35, AN + "_-")}"></script>\n',
 "app/llm.ts": f'const client = new OpenAI({{ apiKey: "sk-proj-{r(74)}T3BlbkFJ{r(74)}" }});\n',
 "app/claude.py": f'client = anthropic.Anthropic(api_key="sk-ant-api03-{r(93, AN + "_-")}AA")\n',
 "keys/server.key": pem("RSA PRIVATE KEY", 25),
 "keys/deploy_ed25519": pem("OPENSSH PRIVATE KEY", 6),
 "config/database.yml": f"production:\n  url: postgres://app:{r(20)}@db.internal.example-corp.net:5432/orders\n",
 ".npmrc": f"//registry.npmjs.org/:_authToken={tok('npm_')}\n",
 "config/gitlab.toml": f'token = "glpat-{r(20, AN + "_-")}"\n',
 "app/twilio.php": f'<?php\n$sid = "AC{r(32, HEX)}";\n$token = "{r(32, HEX)}";\n$client = new Twilio\\Rest\\Client($sid, $token);\n',
 "app/session.go": f'package app\n\nconst adminToken = "{jwt()}"\n',
 "publish/pypirc": f"[pypi]\nusername = __token__\npassword = pypi-AgEIcHlwaS5vcmc{r(150, AN + '_-')}\n",
 "app/generic.py": f'API_SECRET = "{r(40, HEX)}"\n',
 "app/azure.cs": f'var c = "DefaultEndpointsProtocol=https;AccountName=orders;AccountKey={base64.b64encode(rng.randbytes(64)).decode()};EndpointSuffix=core.windows.net";\n',
 "app/hf.py": f'login(token="hf_{r(34, string.ascii_letters)}")\n',
 "app/telegram.py": f'BOT = "{r(10, "123456789")}:AA{r(33, AN + "_-")}"\n',
 "config/basic.conf": f'proxy_set_header Authorization "Basic {base64.b64encode(("deploy:" + r(18)).encode()).decode()}";\n',
}
HISTORY = {   # committed, then deleted. Still readable by anyone with the repo
 "old/aws.env": f"AWS_ACCESS_KEY_ID={k3[0]}\nAWS_SECRET_ACCESS_KEY={k3[1]}\n", "old/token.txt": tok("ghp_") + "\n", "old/id_rsa": pem("RSA PRIVATE KEY", 25),
 "old/stripe.js": f'const stripe = require("stripe")("sk_live_{r(99)}");\n', "old/slack.py": f'TOKEN = "xoxb-{r(12, string.digits)}-{r(13, string.digits)}-{r(24)}"\n', "old/npm.txt": f"_authToken={tok('npm_')}\n",
}
h = lambda n: hashlib.sha512(str(rng.random()).encode()).hexdigest()[:n]
HARMLESS = {
 "docs/aws-example.md": "Set `aws_access_key_id = AKIAIOSFODNN7EXAMPLE` and\n`aws_secret_access_key = wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY` to try it.\n",
 "docs/setup.md": 'Create a token and run `export GITHUB_TOKEN=<your-token-here>`.\n', "docs/env.sample": "STRIPE_KEY=sk_test_xxxxxxxxxxxxxxxxxxxxxxxx\nDATABASE_URL=postgres://user:password@localhost:5432/dev\n",
 "package-lock.json": json.dumps({"name": "shop", "lockfileVersion": 3, "packages": {f"node_modules/{n}": {"version": "1.0.0", "integrity": "sha512-" + base64.b64encode(rng.randbytes(64)).decode()} for n in ("chalk", "nanoid", "zod", "vite")}}, indent=1),
 "go.sum": "".join(f"example.com/{n} v1.2.0 h1:{base64.b64encode(rng.randbytes(32)).decode()}\n" for n in ("mux", "zap", "uuid")), "src/ids.py": f'TENANT_ID = "{r(8, HEX)}-{r(4, HEX)}-4{r(3, HEX)}-a{r(3, HEX)}-{r(12, HEX)}"\n',
 "src/version.py": f'GIT_COMMIT = "{h(40)}"\n', "Dockerfile": f"FROM python:3.12-slim@sha256:{h(64)}\n", "src/logo.css": f".logo {{ background: url(data:image/png;base64,iVBORw0KGgo{base64.b64encode(rng.randbytes(240)).decode()}); }}\n",
 "keys/server.pub": f"ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAI{r(43)} deploy@example\n", "keys/cert.pem": pem("CERTIFICATE", 16), "keys/public.pem": pem("PUBLIC KEY", 5),
 "src/config.py": 'import os\n\nAPI_KEY = os.environ["API_KEY"]\npassword = getpass("Password: ")\n', "deploy/values.yaml": "secretKeyRef:\n  name: payments\n  key: stripe-api-key\npassword: ${DB_PASSWORD}\n",
 "tests/test_login.py": 'def test_login(client):\n    assert client.login(username="alice", password="wrong-password").status == 401\n', "src/i18n/en.json": '{"password_label": "Password", "token_expired": "Your session token has expired", "secret_question": "Secret question"}\n',
 "checksums.txt": "".join(f"{h(64)}  shop-{o}.tar.gz\n" for o in ("linux", "macos")), "src/colors.ts": "export const palette = ['#a1b2c3', '#d4e5f6', '#0f1e2d'];\nexport const hash = 'main.8f3a9c1b.js';\n",
 "docs/webhook.md": "POST to `https://hooks.slack.com/services/T00000000/B00000000/XXXXXXXXXXXXXXXXXXXXXXXX`.\n", "src/anthem.txt": "the quick brown fox jumps over the lazy dog and keeps its keys in a locked drawer\n" * 4,
 "infra/vars.tf": 'variable "db_password" {\n  type      = string\n  sensitive = true\n}\n', "src/uuid_table.csv": "id,name\n" + "".join(f"{r(32, HEX)},item{i}\n" for i in range(6)),
 "docs/jwt.md": "A token has three parts: `header.payload.signature`. Never log one.\n", "src/public_key.js": "// Publishable keys are meant to be public\nconst stripe = Stripe('pk_test_" + r(24) + "');\n",
}
def put(files):
    for n, t in files.items():
        p = repo / n; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(t)
def git(*a):
    subprocess.run(["git", "-c", "user.name=Dev", "-c", "user.email=dev@example.com", "-c", "commit.gpgsign=false", *a], cwd=repo, check=True, capture_output=True, env={"PATH": "/usr/bin:/bin:/usr/local/bin", "HOME": "/tmp", "GIT_AUTHOR_DATE": "2026-12-01T10:00:00Z", "GIT_COMMITTER_DATE": "2026-12-01T10:00:00Z"})
git("init", "-q", "-b", "main"); put({"README.md": "# Shop\n"}); put(HISTORY); git("add", "-Af"); git("commit", "-qm", "first version"); shutil.rmtree(repo / "old"); put(SECRETS); put(HARMLESS); git("add", "-Af"); git("commit", "-qm", "tidy up")
for f in (repo / ".git" / "hooks").glob("*"): f.unlink()
vals = sorted({w for t in [*SECRETS.values(), *HISTORY.values()] for w in __import__("re").findall(r"[A-Za-z0-9_\-+/=:.]{18,}", t)}, key=lambda w: (-len(w), w))
(out / "truth.json").write_text(json.dumps({"secrets": list(SECRETS), "history": list(HISTORY), "harmless": list(HARMLESS), "values": vals}, indent=1))
