To: https://github.com/Yelp/detect-secrets

Subject: detect-secrets in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. detect-secrets is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Find leaked secrets in a repo** (version 1.5.0): planted keys found 20/24, look-alikes left alone 18/24.

How we ran it: `cd "$IN" && detect-secrets scan > "$OUT"`

Note: Scans the current files by design, not the history.

To repeat it: `python3 run.py leaked-secrets detect-secrets`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/leaked-secrets

If this isn't how detect-secrets should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making detect-secrets.
