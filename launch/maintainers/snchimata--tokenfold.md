To: https://github.com/snchimata/tokenfold

Subject: Tokenfold in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. Tokenfold is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Shorter command output for coding agents** (version 0.7.0): planted facts kept 38/40, tokens saved 9.8%.

How we ran it: `($CMD > /tmp/raw.log 2>&1 || true); tokenfold compress /tmp/raw.log > "$OUT"`

To repeat it: `python3 run.py command-output tokenfold`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/command-output

If this isn't how Tokenfold should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making Tokenfold.
