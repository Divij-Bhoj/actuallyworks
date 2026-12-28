To: https://github.com/dmtrKovalenko/odiff

Subject: odiff in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. odiff is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Compare two screenshots** (version 4.5.1): real changes found 18/20, same page passed 11/16.

How we ran it: [need.yml](https://github.com/Divij-Bhoj/actuallyworks/blob/main/needs/compare-screenshots/need.yml)

Note: Run with its antialiasing option on.

To repeat it: `python3 run.py compare-screenshots odiff`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/compare-screenshots

If this isn't how odiff should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making odiff.
