"""Saves the five most-wanted tests, by 👍, for the README."""
import json, subprocess
from data import REPO, ROOT

r = subprocess.run(["gh", "issue", "list", "-R", REPO, "--label", "test request", "--state", "open", "--limit", "200", "--json", "title,url,reactionGroups"], capture_output=True, text=True, check=True)
rows = [{"title": i["title"].removeprefix("Test:").strip()[:90].replace("[", "(").replace("]", ")"), "url": i["url"], "votes": sum(g["users"]["totalCount"] for g in i["reactionGroups"] if g["content"] == "THUMBS_UP")} for i in json.loads(r.stdout)]
(ROOT / "scripts" / "requests.json").write_text(json.dumps(sorted((r for r in rows if r["votes"]), key=lambda x: -x["votes"])[:5], indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
