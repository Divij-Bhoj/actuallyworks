To: https://github.com/betterleaks/betterleaks

Subject: Betterleaks in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. Betterleaks is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Find leaked secrets in a repo** (version 2.0.3): planted keys found 22/24, deleted keys found 6/6, look-alikes left alone 20/24.

How we ran it: `betterleaks git "$IN" --silent --output /tmp/r.json --exit-code 0 && cp /tmp/r.json "$OUT"`

To repeat it: `python3 run.py leaked-secrets betterleaks`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/leaked-secrets

If this isn't how Betterleaks should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making Betterleaks.
