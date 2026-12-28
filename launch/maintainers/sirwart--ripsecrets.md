To: https://github.com/sirwart/ripsecrets

Subject: ripsecrets in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. ripsecrets is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Find leaked secrets in a repo** (version 0.1.11): planted keys found 17/24, look-alikes left alone 22/24.

How we ran it: `ripsecrets "$IN" > "$OUT" || [ $? -eq 1 ]`

Note: Scans the current files by design, not the history.

To repeat it: `python3 run.py leaked-secrets ripsecrets`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/leaked-secrets

If this isn't how ripsecrets should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making ripsecrets.
