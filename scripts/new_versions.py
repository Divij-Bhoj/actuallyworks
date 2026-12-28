"""Looks up the newest release of every tested tool and writes it into need.yml.

    python scripts/new_versions.py                       bump versions
    python scripts/new_versions.py --put-back held.json  undo a bump that didn't run, and open an issue about it

A release has to be three days old first. Most bad or hijacked releases are pulled within that time."""
import datetime, json, os, re, subprocess, sys, urllib.error, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
from data import NEEDS, load_need
from common import need_ids

DAYS = 3
NOW = datetime.datetime.now(datetime.timezone.utc)


def get(url):
    h = {"User-Agent": "actuallyworks", "Accept": "application/json"}
    if url.startswith("https://api.github.com/") and os.environ.get("GITHUB_TOKEN"):
        h["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    with urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=30) as r:
        return json.load(r)


def when(s):
    d = datetime.datetime.fromisoformat(s.replace("Z", "+00:00")); return d if d.tzinfo else d.replace(tzinfo=datetime.timezone.utc)


def newest(tool):
    """(version, published) or None when there is no registry to ask."""
    kind, _, pkg = tool["from"].partition(":")
    if kind == "pypi":
        pkg = pkg.split("[")[0]; j = get(f"https://pypi.org/pypi/{pkg}/json"); v = j["info"]["version"]
        return v, when(min(f["upload_time_iso_8601"] for f in j["urls"]))
    if kind == "npm":
        j = get(f"https://registry.npmjs.org/{urllib.parse.quote(pkg, safe='@')}"); v = j["dist-tags"]["latest"]; return v, when(j["time"][v])
    if kind == "crates":
        j = get(f"https://crates.io/api/v1/crates/{pkg}"); v = j["crate"]["max_stable_version"]
        return v, when(next(x["created_at"] for x in j["versions"] if x["num"] == v))
    if kind in ("github", "source") and tool.get("repo"):
        j = get(f"https://api.github.com/repos/{tool['repo']}/releases/latest"); m = re.search(r"\d+(\.\d+)+", j["tag_name"])
        return (m[0], when(j["published_at"])) if m else None
    if kind == "maven":
        g, a = pkg.split(":")[:2]; base = f"https://repo1.maven.org/maven2/{g.replace('.', '/')}/{a}"
        x = urllib.request.urlopen(urllib.request.Request(f"{base}/maven-metadata.xml", headers={"User-Agent": "actuallyworks"}), timeout=30).read().decode()
        v = re.search(r"<release>([^<]+)</release>", x)[1]; t = re.search(r"<lastUpdated>(\d{14})", x)[1]
        return v, datetime.datetime.strptime(t, "%Y%m%d%H%M%S").replace(tzinfo=datetime.timezone.utc)
    return None


def write(need, tool_id, old, new):
    p = NEEDS / need / "need.yml"; s = p.read_text(encoding="utf-8")
    at = re.search(rf"^  - id: {re.escape(tool_id)}\n", s, re.M).end(); end = re.search(r"^(  - |\S)", s[at:], re.M); end = at + end.start() if end else len(s)
    block = s[at:end]; done = re.sub(rf'^(    version: ){re.escape(json.dumps(old))}$|^(    version: ){re.escape(old)}$', lambda m: (m[1] or m[2]) + json.dumps(new), block, count=1, flags=re.M)
    assert done != block, f"{need}/{tool_id}: version {old} not found"
    p.write_text(s[:at] + done + s[end:], encoding="utf-8")


def look():
    jobs = [(n, t) for n in need_ids() for t in load_need(n)["tools"]]
    def one(x):
        try:
            return x, newest(x[1]), None
        except (urllib.error.URLError, KeyError, ValueError, StopIteration, TypeError, TimeoutError) as e:
            return x, None, f"{type(e).__name__}: {e}"
    with ThreadPoolExecutor(8) as pool:
        for (n, t), found, err in pool.map(one, jobs):
            old = str(t["version"])
            if err:
                print(f"- {n}/{t['id']}: couldn't look it up ({err})")
            elif found and found[0] != old:
                if (NOW - found[1]).days < DAYS:
                    print(f"- {n}/{t['id']}: {found[0]} is less than {DAYS} days old, waiting")
                else:
                    write(n, t["id"], old, found[0]); print(f"- {n}/{t['id']}: {old} -> {found[0]}")


def put_back(path):
    for h in json.loads(open(path).read()):
        write(h["need"], h["tool"], h["new"], h["old"])
        title = f"{h['tool']} {h['new']} didn't run in {h['need']}"; print(title)
        if os.environ.get("GH_TOKEN"):
            seen = subprocess.run(["gh", "issue", "list", "--state", "all", "--search", f'"{title}" in:title', "--json", "number", "--jq", "length"], capture_output=True, text=True).stdout.strip()
            if seen == "0":
                subprocess.run(["gh", "issue", "create", "--title", title, "--body", f"The weekly run tried version {h['new']} and got: {h['status']}. The page keeps the result for {h['old']} until someone finds out whether the fault is the tool's or ours.\n\nLog: {h['run_url']}"], check=False)


if __name__ == "__main__":
    put_back(sys.argv[2]) if "--put-back" in sys.argv else look()
