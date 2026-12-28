To: https://github.com/pygments/pygments

Subject: Pygments in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. Pygments is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Colour source code** (version 2.21.1): comments 22/22, text in quotes 33/33, keywords and numbers 94/94, names left alone 35/36.

How we ran it: `pygmentize -l "$CASE" -f html -O encoding=utf-8 -o "$OUT" "$IN"`

To repeat it: `python3 run.py highlight-code pygments`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/highlight-code

If this isn't how Pygments should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making Pygments.
