[All tests](../../README.md) / [Data](../../README.md#data)

# Fix broken JSON

Get the data back from JSON that was cut short, typed by hand or wrapped in chat by an AI model.

- **For anything that might be wrong: [json_repair](https://github.com/mangiucugna/json_repair).** Nothing below 90% (its weakest: cut short). The next best, jsonrepair, got 57.1% on wrapped in text, against 100%.
- **For text that was cut short: no clear winner** between jsonrepair, half-json. 2 tools were too close to separate.

Tested 28 December 2026. Every tool's [raw output](outputs) is here, with its log.
[Compare any two tools side by side](https://divij-bhoj.github.io/actuallyworks/repair-json/) on the website.

## Scores

| Tool | Version (log) | Stars | Typing mistakes | Cut short | Wrapped in text | Awkward text | Good JSON kept | Seconds |
|---|---|--:|--:|--:|--:|--:|--:|--:|
| [json_repair](https://github.com/mangiucugna/json_repair) | [0.64.10](outputs/json-repair/_log.txt) | 5.2k | 14/14 | 9/10 | 7/7 | 10/10 | 8/8 | 0.05 |
| [jsonrepair](https://github.com/josdejong/jsonrepair) | [3.15.0](outputs/jsonrepair/_log.txt) | 2.4k | 13/14 | 10/10 | 4/7 | 8/10 | 8/8 | 0.04 |
| [best-effort-json-parser](https://github.com/beenotung/best-effort-json-parser) | [1.5.1](outputs/best-effort-json-parser/_log.txt) | 282 | 9/14 | 10/10 | 4/7 | 5/10 | 7/8 | 0.03 |
| [fix-busted-json](https://github.com/Qarj/fix-busted-json) | [0.0.19](outputs/fix-busted-json/_log.txt) | 25 | 9/14 | 0/10 | 5/7 | 5/10 | 6/8 | 0.02 |
| [dirty-json](https://github.com/RyanMarcus/dirty-json) | [0.9.2](outputs/dirty-json/_log.txt) | 331 | 6/14 | 5/10 | 0/7 | 9/10 | 7/8 | 0.03 |
| [half-json](https://github.com/half-pie/half-json) | [0.2.2](outputs/half-json/_log.txt) | 64 | 6/14 | 10/10 | 0/7 | 3/10 | 8/8 | 0.03 |

– means the tool doesn't offer this. It is not a failure.

- **Typing mistakes:** Missing or extra commas, single or curly quotes, bare names, comments and Python's True and None.
- **Cut short:** Text that stops in the middle keeps everything that was complete.
- **Wrapped in text:** The JSON is found inside chat, a code fence or a line of code.
- **Awkward text:** Stray quotes, line breaks and backslashes inside values, with every character kept.
- **Good JSON kept:** Correct JSON comes back with the same data.

## Compare the outputs

The same file, `strings`, from every tool. [What went in](inputs/strings.json).

- [json_repair](outputs/json-repair/strings.json)
- [jsonrepair](outputs/jsonrepair/strings.json)
- [best-effort-json-parser](outputs/best-effort-json-parser/strings.json)
- [fix-busted-json](outputs/fix-busted-json/strings.json)
- [dirty-json](outputs/dirty-json/strings.json)
- [half-json](outputs/half-json/strings.json)

## What broke

**jsonrepair**: The folder C:\Users\ana loses its backslashes. The JSON is valid, but the path is wrong. ([whole file](outputs/jsonrepair/strings.json))

```text
 "{\"path\": \"C:Usersana\", \"ok\": true}",
```

**dirty-json**: Words around the JSON become part of the data, and the object itself is lost. ([whole file](outputs/dirty-json/wrapped.json))

```text
 "{\"Sure!\":\"[object Object]\\\"Hope this helps\\\"NaN\"}",
```


## How some tools were run

- **fix-busted-json:** Uses repair_json, and for JSON inside other text first_json, as its README shows.

## What went in

49 short pieces of text: 41 pieces of JSON we broke in known ways, and 8 good ones that must come back unchanged.

## Limits

- We chose the ways to break it from what people type and what AI models return. It isn't a count of what goes wrong most often.
- When a text is cut in the middle of a word, keeping the half word and dropping it both count. So does leaving a missing value empty.
- Seconds include starting the program.

## Changes made after seeing results

- 28 December 2026: reading the first answers showed two cases where the check was stricter than its own rule about half words, and that fix-busted-json was run with the wrong one of its functions. Both are fixed, and everyone was run again.

## Not tested

- **[JSON5](https://github.com/json5/json5):** It reads a looser kind of JSON with its own rules. It doesn't repair.
- **[partial-json](https://github.com/promplate/partial-json-parser-js):** It only finishes JSON that was cut short, and the test asks for more than that.

## Repeat it

With Docker and Python 3 installed:

```bash
python3 run.py repair-json
```

Add a tool's name to run only that one, such as `python3 run.py repair-json json-repair`. The exact commands are in [need.yml](need.yml) and the scoring is in [check.py](check.py).

<sub>This page is generated from [results.json](results.json). Edits here are overwritten.</sub>
