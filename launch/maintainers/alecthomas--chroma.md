To: https://github.com/alecthomas/chroma

Subject: Chroma in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. Chroma is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Colour source code** (version 3.1.1): comments 22/22, text in quotes 33/33, keywords and numbers 92/94, names left alone 36/36.

How we ran it: `chroma --lexer="$CASE" --html --html-only "$IN" > "$OUT"`

To repeat it: `python3 run.py highlight-code chroma`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/highlight-code

If this isn't how Chroma should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making Chroma.
