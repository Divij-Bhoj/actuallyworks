To: https://github.com/mongodb/kingfisher

Subject: Kingfisher in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. Kingfisher is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Find leaked secrets in a repo** (version 2.25.0): planted keys found 18/24, deleted keys found 5/6, look-alikes left alone 24/24.

How we ran it: `kingfisher scan "$IN" --format json --no-validate > "$OUT" || [ $? -ge 200 ]`

To repeat it: `python3 run.py leaked-secrets kingfisher`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/leaked-secrets

If this isn't how Kingfisher should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making Kingfisher.
