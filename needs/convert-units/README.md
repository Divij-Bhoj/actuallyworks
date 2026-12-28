[All tests](../../README.md) / [Maths and science](../../README.md#maths-and-science)

# Convert units

Turn one unit into another, from miles and pounds to temperatures, speeds and gibibytes.

- **For any conversion: no clear winner** between Pint, Qalculate! (qalc), GNU Units. 3 tools were too close to separate.
- **For simple conversions: no clear winner** between math.js, Pint, JS-quantities, convert, GNU Units. 5 tools were too close to separate. 2 others did as well but took at least ten times as long.

Tested 28 December 2026. Every tool's [raw output](outputs) is here, with its log.
[Compare any two tools side by side](https://divij-bhoj.github.io/actuallyworks/convert-units/) on the website.

## Scores

| Tool | Version (log) | Stars | Everyday units | Temperatures | Combined units | Lookalike units | Seconds |
|---|---|--:|--:|--:|--:|--:|--:|
| GNU Units | [2.24](outputs/gnu-units/_log.txt) | – | 14/14 | 8/8 | 12/12 | 12/12 | 0.16 |
| [Pint](https://github.com/hgrecco/pint) | [0.26.2](outputs/pint/_log.txt) | 2.9k | 14/14 | 8/8 | 12/12 | 12/12 | 0.37 |
| [Qalculate! (qalc)](https://github.com/Qalculate/libqalculate) | [5.5.2](outputs/qalculate/_log.txt) | 2.8k | 14/14 | 8/8 | 12/12 | 12/12 | 0.88 |
| [Numbat](https://github.com/sharkdp/numbat) | [1.24.0](outputs/numbat/_log.txt) | 2.9k | 14/14 | 8/8 | 12/12 | 11/12 | 0.57 |
| [JS-quantities](https://github.com/gentooboontoo/js-quantities) | [1.9.0](outputs/js-quantities/_log.txt) | 398 | 14/14 | 8/8 | 12/12 | 10/12 | 0.04 |
| [math.js](https://github.com/josdejong/mathjs) | [15.3.0](outputs/mathjs/_log.txt) | 15k | 14/14 | 8/8 | 12/12 | 6/12 | 0.39 |
| [convert](https://github.com/jonahsnider/convert) | [8.3.0](outputs/convert/_log.txt) | 203 | 14/14 | 8/8 | – | 11/12 | 0.04 |

– means the tool doesn't offer this. It is not a failure.

- **Everyday units:** Length, weight, volume, area, time and pressure.
- **Temperatures:** Celsius, Fahrenheit and kelvin, including below zero.
- **Combined units:** Sums such as 5 feet 10 inches, and units such as miles per hour.
- **Lookalike units:** Imperial against US gallons, troy ounces, short tons, megabytes against mebibytes.

## Compare the outputs

The same file, `lookalikes`, from every tool. [What went in](inputs/lookalikes.json).

- [GNU Units](outputs/gnu-units/lookalikes.json)
- [Pint](outputs/pint/lookalikes.json)
- [Qalculate! (qalc)](outputs/qalculate/lookalikes.json)
- [Numbat](outputs/numbat/lookalikes.json)
- [JS-quantities](outputs/js-quantities/lookalikes.json)
- [math.js](outputs/mathjs/lookalikes.json)
- [convert](outputs/convert/lookalikes.json)

## How some tools were run

- **GNU Units:** The version Debian ships. The project isn't on GitHub, so it has no stars to show.
- **Qalculate! (qalc):** The version Debian ships. The project publishes no Linux programs of its own.
- **convert:** It converts one simple unit at a time and doesn't offer speeds or sums.

## What went in

46 conversions: 14 everyday ones, 8 temperatures, 12 with more than one unit such as feet and inches or miles per hour, and 12 where a lookalike unit gives a wrong answer, such as US and imperial gallons.

## Limits

- Units whose size depends on who you ask, such as cups, spoons, calories and horsepower, are left out.
- Each tool was given its own names for the units. A unit it doesn't know counts as a missing answer.
- Five significant digits are enough, because some tools round what they print.
- Seconds include starting the program. Command-line tools start once for every conversion.

## Changes made after seeing results

- 28 December 2026: the first run asked about cups and tablespoons, which differ between countries, and misread how Qalculate! and Numbat print or take some values. Those questions were replaced, both readers were fixed, and everyone was run again.

## Repeat it

With Docker and Python 3 installed:

```bash
python3 run.py convert-units
```

Add a tool's name to run only that one, such as `python3 run.py convert-units gnu-units`. The exact commands are in [need.yml](need.yml) and the scoring is in [check.py](check.py).

<sub>This page is generated from [results.json](results.json). Edits here are overwritten.</sub>
