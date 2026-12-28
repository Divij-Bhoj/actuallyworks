To: https://github.com/mpecan/tokf

Subject: tokf in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. tokf is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Shorter command output for coding agents** (version 0.2.55): planted facts kept 29/40, tokens saved 45.7%.

How we ran it: `(tokf run $CMD 2>&1 || true) | cat > "$OUT"`

To repeat it: `python3 run.py command-output tokf`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/command-output

If this isn't how tokf should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making tokf.
