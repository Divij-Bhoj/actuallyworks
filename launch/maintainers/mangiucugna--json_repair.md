To: https://github.com/mangiucugna/json_repair

Subject: json_repair in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. json_repair is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Fix broken JSON** (version 0.64.10): typing mistakes 14/14, cut short 9/10, wrapped in text 7/7, awkward text 10/10, good JSON kept 8/8. It is the pick for anything that might be wrong.

How we ran it: [need.yml](https://github.com/Divij-Bhoj/actuallyworks/blob/main/needs/repair-json/need.yml)

To repeat it: `python3 run.py repair-json json-repair`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/repair-json

If this isn't how json_repair should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

If you'd like a badge, this one links to the test page and changes if the pick does:

`[![actuallyworks](https://raw.githubusercontent.com/Divij-Bhoj/actuallyworks/main/images/badges/repair-json--all.svg)](https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/repair-json)`

Thank you for making json_repair.
