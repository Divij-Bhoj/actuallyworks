To: https://github.com/rsmbl/Resemble.js

Subject: Resemble.js in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. Resemble.js is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Compare two screenshots** (version 5.0.0): real changes found 16/20, same page passed 13/16. It is the pick for catching changes without false alarms.

How we ran it: [need.yml](https://github.com/Divij-Bhoj/actuallyworks/blob/main/needs/compare-screenshots/need.yml)

Note: Run with its antialiasing setting, which ignores smoothed edges. The canvas package it asks for didn't install on Node 24, so a newer one is used.

To repeat it: `python3 run.py compare-screenshots resemble.js`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/compare-screenshots

If this isn't how Resemble.js should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

If you'd like a badge, this one links to the test page and changes if the pick does:

`[![actuallyworks](https://raw.githubusercontent.com/Divij-Bhoj/actuallyworks/main/images/badges/compare-screenshots--all.svg)](https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/compare-screenshots)`

Thank you for making Resemble.js.
