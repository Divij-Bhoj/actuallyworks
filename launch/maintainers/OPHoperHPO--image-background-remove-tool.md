To: https://github.com/OPHoperHPO/image-background-remove-tool

Subject: CarveKit in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. CarveKit is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Remove an image background** (version 4.1.2): overlap with the true outline 92%, overlap on its worst picture 28.6%, pictures at least 95% right 9/10.

How we ran it: [need.yml](https://github.com/Divij-Bhoj/actuallyworks/blob/main/needs/background-removal/need.yml)

To repeat it: `python3 run.py background-removal carvekit`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/background-removal

If this isn't how CarveKit should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making CarveKit.
