[All tests](../../README.md) / [Images](../../README.md#images)

# Remove an image background

Cut the main object out of a photo and leave the background transparent, offline.

- **For clean cut-outs: no clear winner** between rembg, withoutbg, transparent-background. 3 tools were too close to separate.

Tested 28 December 2026. Every tool's [raw output](outputs) is here, with its log.
[Compare any two tools side by side](https://divij-bhoj.github.io/actuallyworks/background-removal/) on the website.

## Scores

| Tool | Version (log) | Stars | Overlap with the true outline | Overlap on its worst picture | Pictures at least 95% right | Seconds |
|---|---|--:|--:|--:|--:|--:|
| [withoutbg](https://github.com/withoutbg/withoutbg-python) | [1.6.0](outputs/withoutbg/_log.txt) | 1.3k | 99.2% | 97.3% | 10/10 | 34.4 |
| [transparent-background](https://github.com/plemeri/transparent-background) | [1.3.4](outputs/transparent-background/_log.txt) | 1.3k | 98.8% | 96.5% | 10/10 | 17.1 |
| [rembg](https://github.com/danielgatis/rembg) | [2.0.98](outputs/rembg/_log.txt) | 26k | 98.6% | 96% | 10/10 | 59.6 |
| [CarveKit](https://github.com/OPHoperHPO/image-background-remove-tool) | [4.1.2](outputs/carvekit/_log.txt) | 1.5k | 92% | 28.6% | 9/10 | 11.9 |
| [IMG.LY background-removal](https://github.com/imgly/background-removal-js) | [1.4.5](outputs/background-removal-js/_log.txt) | 7.4k | 89.3% | 5.5% | 9/10 | 7.3 |
| [backgroundremover](https://github.com/nadermx/backgroundremover) | [0.4.5](outputs/backgroundremover/_log.txt) | 8.2k | 88.5% | 6.3% | 9/10 | 4.1 |

– means the tool doesn't offer this. It is not a failure.

- **Overlap with the true outline:** Shared area divided by combined area, averaged over ten pictures.
- **Overlap on its worst picture:** The picture it did least well on.
- **Pictures at least 95% right:** Good enough to use without touching up.

## Compare the outputs

| | | | |
|---|---|---|---|
| **The photo**<br><img src="inputs/scissors.jpg" width="200" alt="The photo: scissors"> | **withoutbg**<br><img src="outputs/withoutbg/scissors.png" width="200" alt="withoutbg: scissors"> | **transparent-background**<br><img src="outputs/transparent-background/scissors.png" width="200" alt="transparent-background: scissors"> | **rembg**<br><img src="outputs/rembg/scissors.png" width="200" alt="rembg: scissors"> |
| **CarveKit**<br><img src="outputs/carvekit/scissors.png" width="200" alt="CarveKit: scissors"> | **IMG.LY background-removal**<br><img src="outputs/background-removal-js/scissors.png" width="200" alt="IMG.LY background-removal: scissors"> | **backgroundremover**<br><img src="outputs/backgroundremover/scissors.png" width="200" alt="backgroundremover: scissors"> |  |

## What broke

**IMG.LY background-removal**: Keeps an armchair and almost none of the scissors. Its other nine pictures are clean. ([the file](outputs/background-removal-js/scissors.png))

**backgroundremover**: Fades the scissors out and keeps the armchairs. Its other nine pictures are at least 95% right. ([the file](outputs/backgroundremover/scissors.png))

**CarveKit**: Keeps the armchair behind the scissors along with the scissors. Its other nine pictures are clean. ([the file](outputs/carvekit/scissors.png))


## How some tools were run

- **IMG.LY background-removal:** The Node version. The browser version is newer. It is told where its model files are with publicPath, as its README shows.
- **backgroundremover:** Run with PyTorch 2.15. Version 2.16, released this month, no longer opens its default model file (backgroundremover pull request 192).

## What went in

Ten pictures of scanned real objects (a horse figure, a lamp, scissors, a teapot and so on) placed in photos of real places, so the exact outline is known.

## Limits

- The pictures are composed, not taken. There are no people, animals with fur or hair, which are the hardest cases.
- Each tool ran the model it picks by default. Most of them offer others.
- Seconds include loading the model for every picture.

## Changes made after seeing results

- 28 December 2026: Speed settles a draw only when a tool is at least ten times as fast. The first rule said 1.25 times, then 1.5, then 2. Each time the winner here depended on which machine a tool got: transparent-background took 17, 26 and 39 seconds in three runs.

## Not tested

- **[BiRefNet](https://github.com/ZhengPeng7/BiRefNet):** No package of its own. Its documented use needs trust_remote_code, which lets a download run any code. rembg offers the same model as an option.

## Repeat it

With Docker and Python 3 installed:

```bash
python3 run.py background-removal
```

Add a tool's name to run only that one, such as `python3 run.py background-removal withoutbg`. The exact commands are in [need.yml](need.yml) and the scoring is in [check.py](check.py).

<sub>This page is generated from [results.json](results.json). Edits here are overwritten.</sub>
