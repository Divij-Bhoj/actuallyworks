To: https://github.com/robertknight/ocrs

Subject: ocrs in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. ocrs is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Read a photographed receipt** (version 0.14.0): items read from clean prints 51/62, items read from photos 59/62, totals 14/16.

How we ran it: `ocrs "$IN" -o "$OUT"`

To repeat it: `python3 run.py receipt-ocr ocrs`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/receipt-ocr

If this isn't how ocrs should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making ocrs.
