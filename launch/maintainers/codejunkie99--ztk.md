To: https://github.com/codejunkie99/ztk

Subject: ztk in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. ztk is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Shorter command output for coding agents** (version 0.3.1): planted facts kept 24/40, tokens saved 39.2%.

How we ran it: `(ztk run $CMD 2>&1 || true) | cat > "$OUT"`

To repeat it: `python3 run.py command-output ztk`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/command-output

If this isn't how ztk should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making ztk.
