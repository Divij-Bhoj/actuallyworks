"""Fails if a link or picture in one of this repo's own pages leads to a file that isn't here."""
import html, pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
HOME = "https://github.com/Divij-Bhoj/actuallyworks/"
files = subprocess.run(["git", "ls-files", "*.md"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split("\n")
pages = [f for f in files if f and not re.match(r"needs/[^/]+/(inputs|outputs)/", f)]
dead = seen = 0
for p in pages:
    text = re.sub(r"```.*?```", "", (ROOT / p).read_text(encoding="utf-8"), flags=re.S)
    for link in re.findall(r"\]\(([^)\s]+)\)", text) + re.findall(r'(?:src|href)="([^"]+)"', text):
        link = html.unescape(link).split("#")[0]
        m = re.match(re.escape(HOME) + r"(?:tree|blob)/main/(.+)", link)
        if not link or (not m and re.match(r"[a-z]+:", link)):
            continue
        seen += 1
        if not (ROOT / m[1] if m else (ROOT / p).parent / link).exists():
            dead += 1; print(f"{p}: {link}")
print(f"{seen} links inside the repo, {dead} dead")
sys.exit(1 if dead else 0)
