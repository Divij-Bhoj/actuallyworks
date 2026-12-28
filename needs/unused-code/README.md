[All tests](../../README.md) / [Code](../../README.md#code)

# Unused code and packages in TypeScript

Find the files, exports and packages a TypeScript project no longer uses, without flagging the ones it does.

- **For files, exports and packages together: no clear winner** between Knip, Fallow. 2 tools were too close to separate.
- **For unused exports: no clear winner** between Knip, Fallow. 2 tools were too close to separate.
- **For unused packages: no clear winner** between Knip, Fallow. 2 tools were too close to separate.

Tested 28 December 2026. Every tool's [raw output](outputs) is here, with its log.
[Compare any two tools side by side](https://divij-bhoj.github.io/actuallyworks/unused-code/) on the website.

## Scores

| Tool | Version (log) | Stars | Dead files found | Dead exports found | Unused packages found | Live code left alone | Seconds |
|---|---|--:|--:|--:|--:|--:|--:|
| [Fallow](https://github.com/fallow-rs/fallow) | [4.1.0](outputs/fallow/_log.txt) | 5.6k | 6/6 | 8/8 | 6/6 | 18/18 | 0.18 |
| [Knip](https://github.com/webpro-nl/knip) | [6.59.0](outputs/knip/_log.txt) | 13k | 6/6 | 8/8 | 6/6 | 18/18 | 0.36 |
| [unimported](https://github.com/smeijer/unimported) | [1.31.1](outputs/unimported/_log.txt) | 2.0k | 6/6 | – | 4/6 | 14/18 | 0.57 |
| [depcheck](https://github.com/depcheck/depcheck) | [1.4.7](outputs/depcheck/_log.txt) | 4.9k | – | – | 6/6 | 17/18 | 0.35 |
| [ts-prune](https://github.com/nadeesha/ts-prune) | [0.10.3](outputs/ts-prune/_log.txt) | 2.1k | – | 8/8 | – | 16/18 | 0.51 |
| [ts-unused-exports](https://github.com/pzavolinsky/ts-unused-exports) | [11.0.1](outputs/ts-unused-exports/_log.txt) | 796 | – | 7/8 | – | 15/18 | 0.27 |

– means the tool doesn't offer this. It is not a failure.

- **Dead files found:** Files nothing reaches, including two that only import each other.
- **Dead exports found:** Functions, constants and types exported but never imported.
- **Unused packages found:** Listed in package.json, used nowhere.
- **Live code left alone:** Things in use that were not flagged.

## How some tools were run

- **unimported:** Looks at files and packages, not exports. The project is archived.
- **depcheck:** Looks at packages only, by design. The project is archived, and still widely installed.
- **ts-prune:** Looks at exports only, by design. The last release is from 2021.
- **ts-unused-exports:** Looks at exports only in its default mode.

## What went in

One small TypeScript project with 6 dead files, 8 dead exports and 6 unused packages, plus 18 live things that look dead - code loaded with a dynamic import, a worker, a command in package.json, type-only imports, packages used only in scripts.

## Limits

- One small project with no framework. Tools that know many frameworks can't show that here.
- No configuration was written for any tool. Most of them get better with a few lines of it.
- The installed packages are empty stand-ins with the right names, so nothing had to be downloaded.

## Changes made after seeing results

- 28 December 2026: Fallow was first the pick, on speed alone. Speed now settles a draw only at ten times as fast, because the same tool can take 2.6 times longer on another of GitHub's machines.
- 28 December 2026: Knip was first marked down for calling @types/express unused. It was right: our stand-in for express wrongly said it came with its own types. The stand-ins now match the real packages, and everyone was run again.

## Not tested

- **[tsr](https://github.com/line/tsr):** Has to be told every entry point by hand, and the project is archived.

## Repeat it

With Docker and Python 3 installed:

```bash
python3 run.py unused-code
```

Add a tool's name to run only that one, such as `python3 run.py unused-code fallow`. The exact commands are in [need.yml](need.yml) and the scoring is in [check.py](check.py).

<sub>This page is generated from [results.json](results.json). Edits here are overwritten.</sub>
