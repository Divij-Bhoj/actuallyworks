[All tests](../../README.md) / [Testing and servers](../../README.md#testing-and-servers)

# Compare two screenshots

Spot what changed between two screenshots of a page, without raising the alarm when only the font smoothing differs.

- **For catching changes without false alarms: [Resemble.js](https://github.com/rsmbl/Resemble.js).** Nothing below 80% (its weakest: real changes found). The next best, pixelmatch, got 68.8% on same page passed, against 81.2%.

Tested 28 December 2026. Every tool's [raw output](outputs) is here, with its log.
[Compare any two tools side by side](https://divij-bhoj.github.io/actuallyworks/compare-screenshots/) on the website.

## Scores

| Tool | Version (log) | Stars | Real changes found | Same page passed | Seconds |
|---|---|--:|--:|--:|--:|
| [Resemble.js](https://github.com/rsmbl/Resemble.js) | [5.0.0](outputs/resemble.js/_log.txt) | 4.6k | 16/20 | 13/16 | 0.64 |
| [pixelmatch](https://github.com/mapbox/pixelmatch) | [8.0.0](outputs/pixelmatch/_log.txt) | 7.1k | 19/20 | 11/16 | 0.46 |
| [odiff](https://github.com/dmtrKovalenko/odiff) | [4.5.1](outputs/odiff/_log.txt) | 3.3k | 18/20 | 11/16 | 0.29 |
| [BlazeDiff](https://github.com/teimurjan/blazediff) | [2.0.3](outputs/blazediff/_log.txt) | 361 | 18/20 | 11/16 | 0.36 |
| [imgdiff](https://github.com/n7olkachev/imgdiff) | [1.0.2](outputs/imgdiff/_log.txt) | 1.7k | 18/20 | 10/16 | 0.46 |
| [looks-same](https://github.com/gemini-testing/looks-same) | [10.0.1](outputs/looks-same/_log.txt) | 826 | 20/20 | 5/16 | 0.58 |

– means the tool doesn't offer this. It is not a failure.

- **Real changes found:** Reports a difference when something on the page changed.
- **Same page passed:** Reports no difference when only smoothing, rounding or slight noise differs.

## Compare the outputs

The same file, `pairs`, from every tool. [What went in](inputs/pairs).

- [Resemble.js](outputs/resemble.js/pairs.json)
- [pixelmatch](outputs/pixelmatch/pairs.json)
- [odiff](outputs/odiff/pairs.json)
- [BlazeDiff](outputs/blazediff/pairs.json)
- [imgdiff](outputs/imgdiff/pairs.json)
- [looks-same](outputs/looks-same/pairs.json)

## How some tools were run

- **Resemble.js:** Run with its antialiasing setting, which ignores smoothed edges. The canvas package it asks for didn't install on Node 24, so a newer one is used.
- **odiff:** Run with its antialiasing option on.
- **imgdiff:** It has no setting for smoothed edges. It says in words whether two images match, and that is what is read here.

## What went in

36 pairs of screenshots of a made-up shop. In 20 of them something changed, such as one digit of a price or a thin line. In 16 the page is the same and only the drawing differs, as it does between two computers.

## Limits

- The pages are drawn by a script, not a browser, so the font smoothing is a stand-in for the real thing.
- Every tool runs with its default settings, plus its own switch for ignoring smoothed edges when that is off. Real projects tune the limits to their pages.
- A tool passes a pair when it reports no difference at all.
- Seconds are for all 36 pairs and include starting the program. Command-line tools start once for every pair.

## Changes made after seeing results

- 28 December 2026: the first run had 20 pairs, and a single one of them decided the pick. We drew 16 more in the same ways and ran everyone again. The first run also couldn't start Resemble.js.

## Not tested

- **[dssim](https://github.com/kornelski/dssim):** It gives a number for how alike two pictures look and leaves the limit to you. It doesn't say yes or no.

## Repeat it

With Docker and Python 3 installed:

```bash
python3 run.py compare-screenshots
```

Add a tool's name to run only that one, such as `python3 run.py compare-screenshots resemble.js`. The exact commands are in [need.yml](need.yml) and the scoring is in [check.py](check.py).

<sub>This page is generated from [results.json](results.json). Edits here are overwritten.</sub>
