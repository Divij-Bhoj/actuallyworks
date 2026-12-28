[All tests](../../README.md) / [Search and databases](../../README.md#search-and-databases)

# Match misspelled names

Find the right person or company in a list when the name was typed wrong, cut short or turned around.

- **For names typed by people: [Fuse.js](https://github.com/krisk/Fuse).** Full marks on every check. The next best, RapidFuzz, got 94.4% on part of the name, against 100%.

Tested 28 December 2026. Every tool's [raw output](outputs) is here, with its log.
[Compare any two tools side by side](https://divij-bhoj.github.io/actuallyworks/match-names/) on the website.

## Scores

| Tool | Version (log) | Stars | Typing mistakes | Words turned around | Part of the name | Capitals and accents | Seconds |
|---|---|--:|--:|--:|--:|--:|--:|
| [Fuse.js](https://github.com/krisk/Fuse) | [7.5.0](outputs/fuse.js/_log.txt) | 21k | 32/32 | 24/24 | 36/36 | 22/22 | 0.05 |
| [RapidFuzz](https://github.com/rapidfuzz/RapidFuzz) | [4.0.1](outputs/rapidfuzz/_log.txt) | 4.3k | 32/32 | 24/24 | 34/36 | 22/22 | 0.03 |
| [TheFuzz](https://github.com/seatgeek/thefuzz) | [0.22.1](outputs/thefuzz/_log.txt) | 3.7k | 32/32 | 24/24 | 34/36 | 22/22 | 0.05 |
| [fuzzball.js](https://github.com/nol13/fuzzball.js) | [2.2.6](outputs/fuzzball/_log.txt) | 652 | 32/32 | 22/24 | 36/36 | 22/22 | 0.04 |
| [uFuzzy](https://github.com/leeoniya/uFuzzy) | [1.0.19](outputs/ufuzzy/_log.txt) | 3.0k | 29/32 | 24/24 | 23/36 | 21/22 | 0.05 |
| [fuzzysort](https://github.com/farzher/fuzzysort) | [4.1.0](outputs/fuzzysort/_log.txt) | 4.4k | 0/32 | 16/24 | 17/36 | 16/22 | 0.04 |

– means the tool doesn't offer this. It is not a failure.

- **Typing mistakes:** The right name first when letters are wrong, missing or swapped.
- **Words turned around:** The right name first for last name first, with or without a comma.
- **Part of the name:** The right name first for initials, titles, short forms and missing words.
- **Capitals and accents:** The right name first when only capitals, accents or punctuation differ.

## Compare the outputs

The same file, `typos`, from every tool. [What went in](inputs/typos.json).

- [Fuse.js](outputs/fuse.js/typos.json)
- [RapidFuzz](outputs/rapidfuzz/typos.json)
- [TheFuzz](outputs/thefuzz/typos.json)
- [fuzzball.js](outputs/fuzzball/typos.json)
- [uFuzzy](outputs/ufuzzy/typos.json)
- [fuzzysort](outputs/fuzzysort/typos.json)

## What broke

**fuzzball.js**: Asked for "Thornbury Elizabeth", it returns a bakery instead of Elizabeth Thornbury. ([whole file](outputs/fuzzball/order.json))

```text
 "Harbour Lights Bakery Ltd",
```


## How some tools were run

- **RapidFuzz:** Run with its default_process helper, which its README gives for ignoring capitals and punctuation.
- **TheFuzz:** It uses RapidFuzz underneath.
- **uFuzzy:** Run with the settings its README gives for typing mistakes (intraMode 1), accents (latinize) and words in any order.
- **fuzzysort:** It looks for the letters you typed in the order you typed them, so one wrong letter means no match.

## What went in

A list of 50 made-up people and companies, and 114 ways of getting one of them wrong. Most names have a lookalike in the list, such as Harbour Lights Bakery and Harbour View Hotel.

## Limits

- Fifty names. Speed on a list of millions is a different question.
- Every name we ask for is in the list, so this doesn't show how well a tool says "none of these".
- Each tool ranks the list the way its own README shows. Most can be tuned further.
- Seconds include starting the program.

## Changes made after seeing results

- 28 December 2026: the first run had 68 queries, and a single one of them decided the pick. We wrote 46 more in the same four ways, about names that hadn't been used yet, and ran everyone again.

## Not tested

- **[SymSpell](https://github.com/wolfgarbe/SymSpell):** It corrects single words against a dictionary. It doesn't pick a name from a list.

## Repeat it

With Docker and Python 3 installed:

```bash
python3 run.py match-names
```

Add a tool's name to run only that one, such as `python3 run.py match-names fuse.js`. The exact commands are in [need.yml](need.yml) and the scoring is in [check.py](check.py).

<sub>This page is generated from [results.json](results.json). Edits here are overwritten.</sub>
