To: https://github.com/nadermx/backgroundremover

Subject: backgroundremover in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. backgroundremover is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Remove an image background** (version 0.4.5): overlap with the true outline 88.5%, overlap on its worst picture 6.3%, pictures at least 95% right 9/10.

How we ran it: `backgroundremover -i "$IN" -o "$OUT"`

Note: Run with PyTorch 2.15. Version 2.16, released this month, no longer opens its default model file (backgroundremover pull request 192).

To repeat it: `python3 run.py background-removal backgroundremover`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/background-removal

If this isn't how backgroundremover should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making backgroundremover.
