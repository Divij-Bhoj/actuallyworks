[All tests](../../README.md) / [Documents](../../README.md#documents)

# Read a photographed receipt

Read every item, price and total from a picture of a receipt, on an ordinary computer, offline.

- **For photographed receipts: no clear winner** between PaddleOCR, RapidOCR, docTR. 3 tools were too close to separate.
- **For clean prints: no clear winner** between PaddleOCR, RapidOCR, docTR. 3 tools were too close to separate.

Tested 28 December 2026. Every tool's [raw output](outputs) is here, with its log.
[Compare any two tools side by side](https://divij-bhoj.github.io/actuallyworks/receipt-ocr/) on the website.

## Scores

| Tool | Version (log) | Stars | Items read from clean prints | Items read from photos | Totals | Seconds |
|---|---|--:|--:|--:|--:|--:|
| [docTR](https://github.com/mindee/doctr) | [1.2.0](outputs/doctr/_log.txt) | 6.5k | 61/62 | 62/62 | 16/16 | 6.5 |
| [RapidOCR](https://github.com/RapidAI/RapidOCR) | [3.10.1](outputs/rapidocr/_log.txt) | 8.9k | 62/62 | 61/62 | 16/16 | 2.1 |
| [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) | [3.8.0](outputs/paddleocr/_log.txt) | 95k | 62/62 | 61/62 | 16/16 | 11.2 |
| [Tesseract, one block](https://github.com/tesseract-ocr/tesseract) *(tuned)* | [5.5.0](outputs/tesseract-psm6/_log.txt) | 78k | 57/62 | 56/62 | 15/16 | 0.29 |
| [ocrs](https://github.com/robertknight/ocrs) | [0.14.0](outputs/ocrs/_log.txt) | 1.9k | 51/62 | 59/62 | 14/16 | 0.60 |
| [Tesseract.js](https://github.com/naptha/tesseract.js) | [7.0.0](outputs/tesseract.js/_log.txt) | 39k | 52/62 | 47/62 | 14/16 | 0.60 |
| [EasyOCR](https://github.com/JaidedAI/EasyOCR) | [1.7.2](outputs/easyocr/_log.txt) | 30k | 49/62 | 42/62 | 13/16 | 5.9 |
| [Tesseract](https://github.com/tesseract-ocr/tesseract) | [5.5.0](outputs/tesseract/_log.txt) | 78k | 58/62 | 0/62 | 9/16 | 0.30 |

– means the tool doesn't offer this. It is not a failure.

- **Items read from clean prints:** Name and price both exactly right.
- **Items read from photos:** The same receipts after bending, tilt, blur and noise.
- **Totals:** Total and card payment both right, prints and photos.

## Compare the outputs

The same file, `receipt2-photo`, from every tool. [What went in](inputs/receipt2-photo.jpg).

- [docTR](outputs/doctr/receipt2-photo.txt)
- [RapidOCR](outputs/rapidocr/receipt2-photo.txt)
- [PaddleOCR](outputs/paddleocr/receipt2-photo.txt)
- [Tesseract, one block](outputs/tesseract-psm6/receipt2-photo.txt)
- [ocrs](outputs/ocrs/receipt2-photo.txt)
- [Tesseract.js](outputs/tesseract.js/receipt2-photo.txt)
- [EasyOCR](outputs/easyocr/receipt2-photo.txt)
- [Tesseract](outputs/tesseract/receipt2-photo.txt)

## What broke

**Tesseract**: On a bent receipt, its default layout step drops the whole column of prices. ([whole file](outputs/tesseract/receipt2-photo.txt))

```text
Dark Chocolate
Oat Biscuits
Orange Juice

Vitamin C

Travel Guide
```

**EasyOCR**: Finds every line, but misreads letters and digits in small print. ([whole file](outputs/easyocr/receipt5-photo.txt))

```text
16 Suation Rodd
2026M.KK4
Diesel 34AL
36.42
```


## How some tools were run

- **PaddleOCR:** Run with PaddlePaddle 3.2.2, as its maintainers advise. The current 3.3.1 crashes on ordinary processors (PaddleOCR issue 18162).
- **Tesseract, one block:** The same tool told that the picture is one block of text (--psm 6), which is what Tesseract.js assumes. Shown for comparison; tuned runs can't win.
- **Tesseract:** The version Debian ships. The project publishes no Linux binaries of its own.

## What went in

Eight made-up shop receipts in eight typefaces, each once as a clean print and once "photographed" - bent, tilted, unevenly lit, blurred and noisy.

## Limits

- The photographs are simulated. Real ones add creases, faded ink, fingers and shadows.
- All receipts are in English with Latin letters.
- The check asks whether each name and price was read, not whether they were kept on the same line.
- Seconds include loading the models. A long-running program would be faster per receipt.

## Changes made after seeing results

- 28 December 2026: RapidOCR was first the pick, on speed alone. Speed now settles a draw only at ten times as fast, because the same tool can take 2.6 times longer on another of GitHub's machines.
- 28 December 2026: a second Tesseract run with --psm 6 was added after seeing that its default drops the price column of a bent receipt. It is marked as tuned and can't win.
- 28 December 2026: PaddleOCR crashed on every picture with the newest PaddlePaddle, so it was run again with 3.2.2, the version its maintainers advise.

## Not tested

- **[Surya](https://github.com/datalab-to/surya):** Needs a separate model server (llama.cpp or vLLM) and a 1.4 GB vision model, too slow to compare fairly on two CPU cores.

## Repeat it

With Docker and Python 3 installed:

```bash
python3 run.py receipt-ocr
```

Add a tool's name to run only that one, such as `python3 run.py receipt-ocr doctr`. The exact commands are in [need.yml](need.yml) and the scoring is in [check.py](check.py).

<sub>This page is generated from [results.json](results.json). Edits here are overwritten.</sub>
