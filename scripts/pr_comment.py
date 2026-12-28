"""Turns results from a pull request into a comment. The files come from strangers, so every value is checked and cleaned before it is shown.

    python scripts/pr_comment.py <results folder> <link to the run>"""
import json, pathlib, re, sys


def clean(s, n=80):
    """Plain words only: no links, mentions, HTML or table breaks."""
    return re.sub(r"[^\w .,:+/%()'–-]", "", str(s)).replace("://", " ")[:n]


def table(r):
    ms = r["measures"][:12]; out = [f"### {clean(r['title'])}", "", "| Tool | Version | " + " | ".join(clean(m["label"], 40) for m in ms) + " | Seconds |", "|---|---|" + "--:|" * (len(ms) + 1)]
    for t in r["tools"][:40]:
        name = clean(t["name"]) + (" (tuned)" if t["tuned"] else "")
        if t["scores"]:
            cells = [f"{float(s['value']):g}/{int(s['of'])}" if (s := t["scores"].get(m["id"])) else "–" for m in ms]; out.append(f"| {name} | {clean(t['version'], 30)} | {' | '.join(cells)} | {float(t['seconds']):g} |")
        else:
            out.append(f"| {name} | {clean(t['version'], 30)} | {clean(t['status'])} |" + " |" * len(ms))
    names = {t["id"]: clean(t["name"]) for t in r["tools"]}
    return "\n".join(out + [""] + [f"- {clean(j['label'])}: **{names.get(j['winner'], 'no clear winner')}**. {clean(j['because'], 300)}" for j in r["jobs"][:8]])


def why(folder, r):
    """For each tool that didn't run at all, the last error in its log, so nobody has to dig for a small mistake."""
    out, top = [], pathlib.Path(folder).resolve()
    for t in r["tools"][:40]:
        log = (top / "outputs" / str(t["id"]) / "_log.txt").resolve()
        if t["scores"] or not log.is_relative_to(top) or not log.is_file():
            continue
        lines = [l.strip() for l in log.read_text(encoding="utf-8", errors="replace")[-20000:].splitlines() if l.strip()]
        bad = [l for l in lines if re.search(r"error|not found|no such|denied", l, re.I)] or lines
        if bad:
            out.append(f"- {clean(t['name'])} stopped with: `{clean(bad[-1], 200)}`")
    return "\n".join(["", "**Why it didn't run**", ""] + out[:8]) if out else ""


def main(folder, run):
    run = run if re.fullmatch(r"https://github\.com/[\w./-]+", run) else ""
    parts, scored = [], pathlib.Path(folder) / "scored.txt"
    ran = scored.read_text(encoding="utf-8").split() if scored.is_file() else []
    for p in sorted(pathlib.Path(folder).glob("*/results.json")):
        if p.parent.name not in ran:
            continue
        try:
            r = json.loads(p.read_text(encoding="utf-8")); parts.append(table(r) + "\n" + why(p.parent, r))
        except (KeyError, TypeError, ValueError):
            parts.append(f"Couldn't read the results for {clean(p.parent.name)}.")
    print("\n\n".join(parts) if parts else "The run finished without any scores. The log says why.")
    print(f"\nEvery tool ran on the same files. [Logs and raw outputs]({run})")


if __name__ == "__main__":
    main(*sys.argv[1:3])
