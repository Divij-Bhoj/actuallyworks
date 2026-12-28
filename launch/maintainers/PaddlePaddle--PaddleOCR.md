To: https://github.com/PaddlePaddle/PaddleOCR

Subject: PaddleOCR in a comparison we're about to publish

Hello,

actuallyworks runs open-source tools on the same files and publishes the results. PaddleOCR is in it. We plan to make it public in a few days, and wanted you to see your result first in case we got something wrong.

**Read a photographed receipt** (version 3.8.0): items read from clean prints 62/62, items read from photos 61/62, totals 16/16.

How we ran it: [need.yml](https://github.com/Divij-Bhoj/actuallyworks/blob/main/needs/receipt-ocr/need.yml)

Note: Run with PaddlePaddle 3.2.2, as its maintainers advise. The current 3.3.1 crashes on ordinary processors (PaddleOCR issue 18162).

To repeat it: `python3 run.py receipt-ocr paddleocr`

Outputs: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/receipt-ocr

If this isn't how PaddleOCR should be run, tell us the better command and we'll run it again. Default and tuned results are shown side by side. If the check itself is unfair, we'd like to know that even more.

Thank you for making PaddleOCR.
