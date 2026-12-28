To: https://github.com/nitotm/efficient-language-detector-js

Subject: ELD in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. ELD is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Tell which language a text is in** (version 2.1.1): two sentences 36/36, short questions 36/36, messy posts 36/36, close relatives 28/28. It is the pick for any kind of text and very short texts.

How we ran it: [need.yml](https://github.com/Divij-Bhoj/actuallyworks/blob/main/needs/detect-language/need.yml)

Note: Uses its large database, the first one its README imports.

To repeat it: `python3 run.py detect-language eld`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/detect-language

If this isn't how ELD should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

If you'd like a badge, this one links to the test page and changes if the pick does:

`[![actuallyworks](https://raw.githubusercontent.com/Divij-Bhoj/actuallyworks/main/images/badges/detect-language--all.svg)](https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/detect-language)`

Thank you for making ELD.
