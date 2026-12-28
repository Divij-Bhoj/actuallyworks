To: https://github.com/fallow-rs/fallow

Subject: Fallow in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. Fallow is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Unused code and packages in TypeScript** (version 4.1.0): dead files found 6/6, dead exports found 8/8, unused packages found 6/6, live code left alone 18/18. It is the pick for files, exports and packages together and unused exports and unused packages.

How we ran it: [need.yml](https://github.com/Divij-Bhoj/actuallyworks/blob/main/needs/unused-code/need.yml)

To repeat it: `python3 run.py unused-code fallow`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/unused-code

If this isn't how Fallow should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

If you'd like a badge, this one links to the test page and changes if the pick does:

`[![actuallyworks](https://raw.githubusercontent.com/Divij-Bhoj/actuallyworks/main/images/badges/unused-code--all.svg)](https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/unused-code)`

Thank you for making Fallow.
