To: https://github.com/RyanMarcus/dirty-json

Subject: dirty-json in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. dirty-json is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Fix broken JSON** (version 0.9.2): typing mistakes 6/14, cut short 5/10, wrapped in text 0/7, awkward text 9/10, good JSON kept 7/8.

How we ran it: [need.yml](https://github.com/Divij-Bhoj/actuallyworks/blob/main/needs/repair-json/need.yml)

To repeat it: `python3 run.py repair-json dirty-json`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/repair-json

If this isn't how dirty-json should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making dirty-json.
