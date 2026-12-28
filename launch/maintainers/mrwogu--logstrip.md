To: https://github.com/mrwogu/logstrip

Subject: LogStrip in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. LogStrip is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Shorter command output for coding agents** (version 2.0.0): planted facts kept 28/40, tokens saved 58.6%.

How we ran it: `($CMD 2>&1 || true) | logstrip > "$OUT"`

Note: Made for logs only, as its README says. The git diff in this test isn't its job, and it returned nothing for it.

To repeat it: `python3 run.py command-output logstrip`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/command-output

If this isn't how LogStrip should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making LogStrip.
