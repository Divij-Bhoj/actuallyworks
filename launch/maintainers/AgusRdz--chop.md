To: https://github.com/AgusRdz/chop

Subject: chop in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. chop is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Shorter command output for coding agents** (version 1.39.6): planted facts kept 37/40, tokens saved 13.9%.

How we ran it: `(chop $CMD 2>&1 || true) | cat > "$OUT"`

To repeat it: `python3 run.py command-output chop`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/command-output

If this isn't how chop should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making chop.
