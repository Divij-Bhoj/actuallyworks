[All tests](../../README.md) / [Text and language](../../README.md#text-and-language)

# Tell which language a text is in

Name the language of a text, from two full sentences down to three words.

- **For any kind of text: [ELD](https://github.com/nitotm/efficient-language-detector-js).** Full marks on every check. The next best, Lingua, got 94.4% on short questions, against 100%.
- **For very short texts: [ELD](https://github.com/nitotm/efficient-language-detector-js).** 100% short questions. The next best, Lingua, got 94.4%.

Tested 28 December 2026. Every tool's [raw output](outputs) is here, with its log.
[Compare any two tools side by side](https://divij-bhoj.github.io/actuallyworks/detect-language/) on the website.

## Scores

| Tool | Version (log) | Stars | Two sentences | Short questions | Messy posts | Close relatives | Seconds |
|---|---|--:|--:|--:|--:|--:|--:|
| [ELD](https://github.com/nitotm/efficient-language-detector-js) | [2.1.1](outputs/eld/_log.txt) | 133 | 36/36 | 36/36 | 36/36 | 28/28 | 0.77 |
| [Lingua](https://github.com/pemistahl/lingua-py) | [2.2.0](outputs/lingua/_log.txt) | 1.8k | 36/36 | 34/36 | 35/36 | 28/28 | 0.08 |
| [TinyLD](https://github.com/komodojp/tinyld) | [1.3.4](outputs/tinyld/_log.txt) | 483 | 36/36 | 33/36 | 36/36 | 28/28 | 0.11 |
| [fast-langdetect](https://github.com/LlmKira/fast-langdetect) | [1.2.0](outputs/fast-langdetect/_log.txt) | 327 | 35/36 | 33/36 | 31/36 | 27/28 | 0.49 |
| [CLD2 (pycld2)](https://github.com/aboSamoor/pycld2) | [0.42](outputs/pycld2/_log.txt) | 179 | 36/36 | 25/36 | 33/36 | 28/28 | 0.02 |
| [py3langid](https://github.com/adbar/py3langid) | [0.4.0](outputs/py3langid/_log.txt) | 71 | 36/36 | 33/36 | 23/36 | 28/28 | 0.46 |
| [franc](https://github.com/wooorm/franc) | [6.2.0](outputs/franc/_log.txt) | 4.4k | 33/36 | 21/36 | 23/36 | 21/28 | 0.05 |
| [langdetect](https://github.com/Mimino666/langdetect) | [1.0.9](outputs/langdetect/_log.txt) | 1.9k | 36/36 | 33/36 | 18/36 | 28/28 | 0.48 |

– means the tool doesn't offer this. It is not a failure.

- **Two sentences:** Right language for two full sentences, in 36 languages.
- **Short questions:** Right language for a question of about three words, in 36 languages.
- **Messy posts:** Right language for a sentence in capitals with a link, a name and an emoji around it.
- **Close relatives:** Right language among lookalikes such as Danish and Norwegian, Czech and Slovak, or Russian and Bulgarian.

## Compare the outputs

The same file, `short`, from every tool. [What went in](inputs/short.json).

- [ELD](outputs/eld/short.json)
- [Lingua](outputs/lingua/short.json)
- [TinyLD](outputs/tinyld/short.json)
- [fast-langdetect](outputs/fast-langdetect/short.json)
- [CLD2 (pycld2)](outputs/pycld2/short.json)
- [py3langid](outputs/py3langid/short.json)
- [franc](outputs/franc/short.json)
- [langdetect](outputs/langdetect/short.json)

## How some tools were run

- **ELD:** Uses its large database, the first one its README imports.
- **fast-langdetect:** Uses Facebook's fastText language model, the full one, fetched before the network is cut.
- **CLD2 (pycld2):** The detector from Google's Chrome browser, through its Python wrapper.
- **franc:** It answers "undetermined" for texts under ten characters unless told otherwise. Its README warns that short texts are unreliable.
- **langdetect:** Its answers can change from run to run, so the seed is fixed the way its README says.

## What went in

136 texts in 36 languages, in four lists. Every language has two everyday sentences, one very short question, and the first sentence again in capitals with a link, a name and an emoji around it. Fourteen languages that are easy to take for one another, such as Danish and Norwegian, have two more sentences each.

## Limits

- We wrote the sentences ourselves, about everyday things, and native speakers haven't checked all 36 languages. If one reads wrong to you, please open an issue.
- Only languages that every tool lists are used, so tools get no credit here for covering more. franc and py3langid cover far more than 36.
- No text mixes two languages.
- Seconds include starting the program and loading its data.

## Changes made after seeing results

- 28 December 2026: the first run wrote Turkish and Greek capitals the English way. That is fixed, and everyone was run again.

## Not tested

- **[Google CLD3](https://github.com/google/cld3):** Its own Python package has had no build for current Python versions since 2020.

## Repeat it

With Docker and Python 3 installed:

```bash
python3 run.py detect-language
```

Add a tool's name to run only that one, such as `python3 run.py detect-language eld`. The exact commands are in [need.yml](need.yml) and the scoring is in [check.py](check.py).

<sub>This page is generated from [results.json](results.json). Edits here are overwritten.</sub>
