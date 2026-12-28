To: https://github.com/Qarj/fix-busted-json

Subject: fix-busted-json in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. fix-busted-json is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Fix broken JSON** (version 0.0.19): typing mistakes 9/14, cut short 0/10, wrapped in text 5/7, awkward text 5/10, good JSON kept 6/8.

How we ran it: [need.yml](https://github.com/Divij-Bhoj/actuallyworks/blob/main/needs/repair-json/need.yml)

Note: Uses repair_json, and for JSON inside other text first_json, as its README shows.

To repeat it: `python3 run.py repair-json fix-busted-json`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/repair-json

If this isn't how fix-busted-json should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making fix-busted-json.
