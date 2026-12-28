To: https://github.com/gitleaks/gitleaks

Subject: Gitleaks in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. Gitleaks is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Find leaked secrets in a repo** (version 8.30.1): planted keys found 21/24, deleted keys found 6/6, look-alikes left alone 23/24. It is the pick for scanning a repo and its history and scanning current files only.

How we ran it: `cd "$IN" && gitleaks git --no-banner --report-format json --report-path "$OUT" --exit-code 0 .`

To repeat it: `python3 run.py leaked-secrets gitleaks`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/leaked-secrets

If this isn't how Gitleaks should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

If you'd like a badge, this one links to the test page and changes if the pick does:

`[![actuallyworks](https://raw.githubusercontent.com/Divij-Bhoj/actuallyworks/main/images/badges/leaked-secrets--repo.svg)](https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/leaked-secrets)`

Thank you for making Gitleaks.
