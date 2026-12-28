To: https://github.com/JaidedAI/EasyOCR

Subject: EasyOCR in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. EasyOCR is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Read a photographed receipt** (version 1.7.2): items read from clean prints 49/62, items read from photos 42/62, totals 13/16.

How we ran it: [need.yml](https://github.com/Divij-Bhoj/actuallyworks/blob/main/needs/receipt-ocr/need.yml)

To repeat it: `python3 run.py receipt-ocr easyocr`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/receipt-ocr

If this isn't how EasyOCR should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making EasyOCR.
