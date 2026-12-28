To: https://github.com/plemeri/transparent-background

Subject: transparent-background in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. transparent-background is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Remove an image background** (version 1.3.4): overlap with the true outline 98.8%, overlap on its worst picture 96.5%, pictures at least 95% right 10/10.

How we ran it: `transparent-background --source "$IN" --dest "$FRESH" --type rgba && cp "$FRESH"/*.png "$OUT"`

To repeat it: `python3 run.py background-removal transparent-background`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/background-removal

If this isn't how transparent-background should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making transparent-background.
