#!/bin/bash
# Used by the workflows that may write to the repo. Copies scores and outputs into place, rebuilds what's made from them, commits.
set -euo pipefail
for n in $NEEDS; do [ -d "/tmp/results/$n" ] || continue; rm -rf "needs/$n/outputs"; cp -r "/tmp/results/$n/." "needs/$n/"; done
pip install -q --break-system-packages pyyaml==6.0.5 pillow==13.0.0
[ ! -f /tmp/results/held.json ] || python3 scripts/new_versions.py --put-back /tmp/results/held.json
[ -z "${BEFORE:-}" ] || python3 scripts/news.py
python3 scripts/build.py
command -v pdftoppm >/dev/null || { sudo apt-get update -qq; sudo apt-get install -y -qq poppler-utils >/dev/null; }
python3 scripts/images.py
git config user.name "github-actions[bot]"; git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
git add -A
git diff --cached --quiet && exit 0
git commit -qm "results: $NEEDS" -m "https://github.com/$GITHUB_REPOSITORY/actions/runs/$GITHUB_RUN_ID"
for _ in 1 2 3 4 5; do
  git pull -q --rebase -X theirs && { python3 scripts/build.py; git add -A; git diff --cached --quiet || git commit -q --amend --no-edit; } && git push -q && exit 0
  git rebase --abort 2>/dev/null || true; sleep 5
done
exit 1
