To: https://github.com/danielgatis/rembg

Subject: rembg in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. rembg is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Remove an image background** (version 2.0.98): overlap with the true outline 98.6%, overlap on its worst picture 96%, pictures at least 95% right 10/10.

How we ran it: `rembg i "$IN" "$OUT"`

To repeat it: `python3 run.py background-removal rembg`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/background-removal

If this isn't how rembg should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making rembg.
