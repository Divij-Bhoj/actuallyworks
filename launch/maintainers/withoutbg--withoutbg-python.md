To: https://github.com/withoutbg/withoutbg-python

Subject: withoutbg in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. withoutbg is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Remove an image background** (version 1.6.0): overlap with the true outline 99.2%, overlap on its worst picture 97.3%, pictures at least 95% right 10/10.

How we ran it: `withoutbg "$IN" --output "$OUT"`

To repeat it: `python3 run.py background-removal withoutbg`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/background-removal

If this isn't how withoutbg should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making withoutbg.
