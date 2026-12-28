[All tests](../../README.md) / [Files and backup](../../README.md#files-and-backup)

# Tell what kind of file this is

Name a file's type from its contents alone, when it has no name or ending to go by.

- **For any kind of file: [Magika](https://github.com/google/magika).** Nothing below 88.2% (its weakest: pictures, sound, video). The next best, libmagic (python-magic), got 78.6% on text and code, against 100%.
- **For pictures, media and documents: [libmagic (python-magic)](https://github.com/ahupp/python-magic).** Nothing below 91.7% (its weakest: misleading files). The next best, Magika, got 88.2% on pictures, sound, video, against 100%.

Tested 28 December 2026. Every tool's [raw output](outputs) is here, with its log.
[Compare any two tools side by side](https://divij-bhoj.github.io/actuallyworks/file-type/) on the website.

## Scores

| Tool | Version (log) | Stars | Pictures, sound, video | Documents and archives | Text and code | Misleading files | Seconds |
|---|---|--:|--:|--:|--:|--:|--:|
| [Magika](https://github.com/google/magika) | [1.0.3](outputs/magika/_log.txt) | 19k | 15/17 | 14/15 | 14/14 | 11/12 | 0.40 |
| [libmagic (python-magic)](https://github.com/ahupp/python-magic) | [0.4.27](outputs/python-magic/_log.txt) | 2.9k | 17/17 | 15/15 | 11/14 | 11/12 | 0.06 |
| [puremagic](https://github.com/cdgriffith/puremagic) | [2.3.1](outputs/puremagic/_log.txt) | 249 | 16/17 | 11/15 | 9/14 | 8/12 | 0.07 |
| [Siegfried](https://github.com/richardlehane/siegfried) | [1.11.9](outputs/siegfried/_log.txt) | 280 | 14/17 | 12/15 | 4/14 | 10/12 | 0.08 |
| [file-type](https://github.com/sindresorhus/file-type) | [22.4.0](outputs/file-type/_log.txt) | 4.3k | 17/17 | 15/15 | – | 9/12 | 0.06 |
| [filetype.py](https://github.com/h2non/filetype.py) | [1.2.0](outputs/filetype/_log.txt) | 780 | 17/17 | 15/15 | – | 8/12 | 0.03 |

– means the tool doesn't offer this. It is not a failure.

- **Pictures, sound, video:** Right type for 17 media files.
- **Documents and archives:** Right type for 15 files such as Word, PDF, zip and SQLite.
- **Text and code:** Right type for 14 kinds of text, such as CSV, Python and Markdown.
- **Misleading files:** Right type for text that starts like a picture, a Word file packed in another order, a cut-off picture and nine more.

## Compare the outputs

The same file, `tricky`, from every tool. [What went in](inputs/tricky).

- [Magika](outputs/magika/tricky.json)
- [libmagic (python-magic)](outputs/python-magic/tricky.json)
- [puremagic](outputs/puremagic/tricky.json)
- [Siegfried](outputs/siegfried/tricky.json)
- [file-type](outputs/file-type/tricky.json)
- [filetype.py](outputs/filetype/tricky.json)

## How some tools were run

- **Magika:** A small AI model that comes inside the package.
- **libmagic (python-magic):** The library behind the file command on Linux and macOS, through its best-known Python wrapper.
- **Siegfried:** Made for archives and libraries. It uses the UK National Archives' list of formats.
- **file-type:** Its README says it is for binary formats, not text.
- **filetype.py:** It only offers binary formats.

## What went in

58 small files with their names taken away: 17 pictures, sounds and videos, 15 documents, archives and programs, 14 kinds of text and code, and 12 made to mislead.

## Limits

- One small file of each kind, made for this test. Real files vary more, and rarer formats aren't here.
- The answer has to be the specific type. Calling a Word file a zip, or Python code plain text, counts as wrong.
- A tool that says it doesn't know a plain text file isn't marked down for it in the misleading files.
- Seconds include starting the program, for all the files in a group together.

## Changes made after seeing results

- 28 December 2026: several files in the first run were too small or bare to be fair, such as a 64-pixel picture, an OpenDocument file with no version and a hand-written program. They are now real ones, and application/mp4 counts for MP4. Everyone was run again.

## Repeat it

With Docker and Python 3 installed:

```bash
python3 run.py file-type
```

Add a tool's name to run only that one, such as `python3 run.py file-type magika`. The exact commands are in [need.yml](need.yml) and the scoring is in [check.py](check.py).

<sub>This page is generated from [results.json](results.json). Edits here are overwritten.</sub>
