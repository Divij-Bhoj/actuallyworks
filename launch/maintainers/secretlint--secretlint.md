To: https://github.com/secretlint/secretlint

Subject: secretlint in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. secretlint is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Find leaked secrets in a repo** (version 15.4.0): planted keys found 15/24, look-alikes left alone 24/24.

How we ran it: [need.yml](https://github.com/Divij-Bhoj/actuallyworks/blob/main/needs/leaked-secrets/need.yml)

Note: Scans the current files by design, not the history.

To repeat it: `python3 run.py leaked-secrets secretlint`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/leaked-secrets

If this isn't how secretlint should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making secretlint.
