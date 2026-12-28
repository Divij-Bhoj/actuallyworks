To: https://github.com/rtk-ai/rtk

Subject: rtk in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. rtk is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Shorter command output for coding agents** (version 1.4.0): planted facts kept 35/40, tokens saved 32.1%.

How we ran it: `(rtk $CMD 2>&1 || true) | cat > "$OUT"`

To repeat it: `python3 run.py command-output rtk`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/command-output

If this isn't how rtk should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making rtk.
