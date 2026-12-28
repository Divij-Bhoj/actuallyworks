To: https://github.com/trufflesecurity/trufflehog

Subject: TruffleHog in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. TruffleHog is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Find leaked secrets in a repo** (version 3.101.0): planted keys found 16/24, deleted keys found 5/6, look-alikes left alone 23/24.

How we ran it: `trufflehog git "file://$IN" --json --no-update > "$OUT"`

Note: Its strength is checking whether a key still works. That needs the network, so every finding here is "unverified".

To repeat it: `python3 run.py leaked-secrets trufflehog`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/leaked-secrets

If this isn't how TruffleHog should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making TruffleHog.
